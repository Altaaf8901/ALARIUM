from __future__ import annotations

import json
import os
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

import psycopg
import pytest
from sqlalchemy import create_engine, event, text
from sqlalchemy.engine import URL, Engine, make_url
from typer.testing import CliRunner, Result

from alarium.cli import app
from alarium.core.enums import DecisionAction, Domain, MarketType, RejectionCode
from alarium.core.models import Decision, Forecast, ForecastResolution, MarketSnapshot, PriceQuote
from alarium.data.postgres import PostgresLedger
from alarium.data.reporting import CalibrationReportFilters
from alarium.reporting import (
    calculate_calibration_report,
    render_calibration_report_json,
    render_calibration_report_text,
)
from alarium.reporting import cli as reporting_cli

pytestmark = pytest.mark.postgres

MIGRATIONS_PATH = Path(__file__).resolve().parents[2] / "infra" / "postgres" / "init"
TABLE_NAMES = (
    "market_snapshots",
    "price_quotes",
    "forecasts",
    "forecast_resolutions",
    "decisions",
    "orders",
    "execution_receipts",
    "settlements",
    "audit_events",
)
BASE_TIME = datetime(2095, 1, 1, 12, 0, tzinfo=UTC)
runner = CliRunner()


@pytest.fixture(scope="session")
def postgres_database_url() -> str:
    database_url = os.getenv("ALARIUM_TEST_DATABASE_URL")
    if database_url is None:
        pytest.skip("ALARIUM_TEST_DATABASE_URL is required for PostgreSQL integration tests")
    return database_url


def _render_url(url: URL) -> str:
    return url.render_as_string(hide_password=False)


@pytest.fixture(scope="session", autouse=True)
def initialized_postgres(postgres_database_url: str) -> Iterator[None]:
    psycopg_database_url = _render_url(make_url(postgres_database_url).set(drivername="postgresql"))
    with (
        psycopg.connect(
            psycopg_database_url,
            autocommit=True,
            cursor_factory=psycopg.ClientCursor,
        ) as connection,
        connection.cursor() as cursor,
    ):
        for migration_path in sorted(MIGRATIONS_PATH.glob("*.sql")):
            cursor.execute(migration_path.read_text(encoding="utf-8"))

    ledger = PostgresLedger(postgres_database_url)
    try:
        assert ledger.ping() is True
        ledger.validate_schema()
    finally:
        ledger.dispose()
    yield


def _unique_prefix(label: str) -> str:
    return f"{label}_{uuid4().hex}"


def _build_row(
    prefix: str,
    index: int,
    *,
    model_version: str,
    probability: Decimal,
    action: DecisionAction,
    outcome: int | None,
    rejection_reasons: tuple[RejectionCode, ...] = (),
    domain: Domain = Domain.SPORTS,
    market_type: MarketType = MarketType.BINARY,
) -> tuple[MarketSnapshot, Forecast, Decision, ForecastResolution | None]:
    row_prefix = f"{prefix}_{index}"
    created_at = BASE_TIME + timedelta(minutes=index - 1)
    quote = PriceQuote(
        quote_id=f"quote_{row_prefix}",
        venue_id="integration-venue",
        outcome_id="yes",
        decimal_odds=Decimal("2"),
        available_size=Decimal("100"),
        commission_rate=Decimal("0"),
        observed_at=created_at - timedelta(seconds=2),
        received_at=created_at - timedelta(seconds=1),
        currency="USD",
    )
    snapshot = MarketSnapshot(
        snapshot_id=f"snapshot_{row_prefix}",
        event_id=f"event_{row_prefix}",
        contract_id=f"contract_{row_prefix}",
        domain=domain,
        market_type=market_type,
        outcome_ids=("yes", "no"),
        event_start_at=created_at + timedelta(hours=2),
        captured_at=created_at,
        jurisdiction="integration-test",
        settlement_rules_hash="a" * 64,
        source_quality=Decimal("1"),
        quotes=(quote,),
    )
    forecast = Forecast(
        forecast_id=f"forecast_{row_prefix}",
        contract_id=snapshot.contract_id,
        outcome_id="yes",
        as_of=created_at,
        model_version=model_version,
        feature_version=f"features_{row_prefix}",
        trained_through=created_at - timedelta(days=1),
        probability_mean=probability,
        probability_lower=probability,
        probability_upper=probability,
        market_probability=Decimal("0.5"),
        uncertainty_score=Decimal("0.1"),
    )
    decision = Decision(
        decision_id=f"decision_{row_prefix}",
        snapshot_id=snapshot.snapshot_id,
        forecast_id=forecast.forecast_id,
        event_id=snapshot.event_id,
        contract_id=snapshot.contract_id,
        outcome_id="yes",
        created_at=created_at,
        action=action,
        quote_id=quote.quote_id if action is DecisionAction.BET else None,
        venue_id=quote.venue_id if action is DecisionAction.BET else None,
        approved_stake=Decimal("10") if action is DecisionAction.BET else Decimal("0"),
        proposed_stake=Decimal("10") if action is DecisionAction.BET else Decimal("0"),
        rejection_reasons=rejection_reasons,
    )
    resolution = (
        ForecastResolution(
            resolution_id=f"resolution_{row_prefix}",
            forecast_id=forecast.forecast_id,
            observed_outcome=outcome,
            resolved_at=created_at + timedelta(hours=1),
        )
        if outcome is not None
        else None
    )
    return snapshot, forecast, decision, resolution


def _seed_dataset(database_url: str, label: str) -> tuple[str, str]:
    prefix = _unique_prefix(label)
    model_version = f"model_{prefix}"
    records = (
        _build_row(
            prefix,
            1,
            model_version=model_version,
            probability=Decimal("0.9"),
            action=DecisionAction.BET,
            outcome=1,
        ),
        _build_row(
            prefix,
            2,
            model_version=model_version,
            probability=Decimal("0.2"),
            action=DecisionAction.BET,
            outcome=1,
        ),
        _build_row(
            prefix,
            3,
            model_version=model_version,
            probability=Decimal("0.4"),
            action=DecisionAction.NO_BET,
            outcome=0,
            rejection_reasons=(RejectionCode.EDGE_TOO_SMALL,),
        ),
        _build_row(
            prefix,
            4,
            model_version=model_version,
            probability=Decimal("0.6"),
            action=DecisionAction.NO_BET,
            outcome=None,
            rejection_reasons=(RejectionCode.HIGH_UNCERTAINTY,),
        ),
    )
    ledger = PostgresLedger(database_url)
    try:
        for snapshot, forecast, decision, resolution in records:
            ledger.append_snapshot(snapshot)
            ledger.append_forecast(forecast)
            if resolution is not None:
                ledger.append_resolution(resolution)
            ledger.append_decision(decision)
    finally:
        ledger.dispose()
    return prefix, model_version


def _invoke(database_url: str, model_version: str, *args: str) -> Result:
    return runner.invoke(
        app,
        ["report", "calibration", "--model-version", model_version, *args],
        env={
            "ALARIUM_DATABASE_URL": database_url,
            "ALARIUM_LIVE_ENABLED": "false",
        },
    )


def _expected_output(
    database_url: str,
    filters: CalibrationReportFilters,
    *,
    json_format: bool,
) -> str:
    ledger = PostgresLedger(database_url)
    try:
        report = calculate_calibration_report(ledger.read_calibration_rows(filters))
    finally:
        ledger.dispose()
    return (
        render_calibration_report_json(report)
        if json_format
        else render_calibration_report_text(report)
    )


def _table_counts(engine: Engine) -> dict[str, int]:
    with engine.connect() as connection:
        return {
            table_name: int(
                connection.execute(text(f"SELECT COUNT(*) FROM {table_name}")).scalar_one()
            )
            for table_name in TABLE_NAMES
        }


def test_calibration_cli_json_end_to_end(postgres_database_url: str) -> None:
    _, model_version = _seed_dataset(postgres_database_url, "cli_json")

    first = _invoke(postgres_database_url, model_version, "--format", "json")
    second = _invoke(postgres_database_url, model_version, "--format", "json")

    assert first.exit_code == 0
    assert first.exception is None
    assert first.stdout == second.stdout
    assert first.stdout.endswith("\n") and not first.stdout.endswith("\n\n")
    payload = json.loads(first.stdout)
    assert {
        key: payload[key]
        for key in (
            "total_rows",
            "total_decisions",
            "bet_count",
            "no_bet_count",
            "settled_count",
            "unresolved_count",
            "correct_count",
            "incorrect_count",
        )
    } == {
        "total_rows": 4,
        "total_decisions": 4,
        "bet_count": 2,
        "no_bet_count": 2,
        "settled_count": 3,
        "unresolved_count": 1,
        "correct_count": 2,
        "incorrect_count": 1,
    }
    assert payload["decision_coverage"] == "0.5"
    assert sum(bucket["count"] for bucket in payload["calibration_buckets"]) == 3
    assert {item["reason"]: item["count"] for item in payload["rejection_reason_frequencies"]} == {
        "EDGE_TOO_SMALL": 1,
        "HIGH_UNCERTAINTY": 1,
    }
    assert [point["sample_count"] for point in payload["accuracy_coverage_curve"]] == [1, 2, 3]
    assert payload["accuracy_coverage_curve"][-1]["coverage"] == "1"
    assert first.stdout == _expected_output(
        postgres_database_url,
        CalibrationReportFilters(model_version=model_version),
        json_format=True,
    )


def test_calibration_cli_text_end_to_end(postgres_database_url: str) -> None:
    _, model_version = _seed_dataset(postgres_database_url, "cli_text")

    result = _invoke(postgres_database_url, model_version)

    assert result.exit_code == 0
    assert result.exception is None
    assert result.stdout.startswith("ALARIUM Calibration Report\n")
    assert result.stdout.endswith("\n") and not result.stdout.endswith("\n\n")
    for expected_line in (
        "Total rows: 4",
        "Settled count: 3",
        "Unresolved count: 1",
        "Correct count: 2",
        "Incorrect count: 1",
        "EDGE_TOO_SMALL | 1",
        "HIGH_UNCERTAINTY | 1",
    ):
        assert expected_line in result.stdout
    assert len([line for line in result.stdout.splitlines() if " | [" in line]) == 10
    assert result.stdout == _expected_output(
        postgres_database_url,
        CalibrationReportFilters(model_version=model_version),
        json_format=False,
    )


def test_calibration_cli_combined_filters_reach_postgres(postgres_database_url: str) -> None:
    _, model_version = _seed_dataset(postgres_database_url, "cli_filters")
    lower = BASE_TIME
    upper = BASE_TIME + timedelta(minutes=2)
    args = (
        "--created-at-from",
        lower.isoformat().replace("+00:00", "Z"),
        "--created-at-before",
        upper.isoformat(),
        "--domain",
        Domain.SPORTS.value,
        "--market-type",
        MarketType.BINARY.value,
        "--action",
        DecisionAction.BET.value,
        "--format",
        "json",
    )

    result = _invoke(postgres_database_url, model_version, *args)

    assert result.exit_code == 0
    payload = json.loads(result.stdout)
    assert payload["total_rows"] == 2
    assert payload["bet_count"] == 2
    assert payload["no_bet_count"] == 0
    assert payload["settled_count"] == 2
    filters = CalibrationReportFilters(
        created_at_from=lower,
        created_at_before=upper,
        model_version=model_version,
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        action=DecisionAction.BET,
    )
    assert result.stdout == _expected_output(postgres_database_url, filters, json_format=True)


def test_calibration_cli_is_read_only(postgres_database_url: str) -> None:
    _, model_version = _seed_dataset(postgres_database_url, "cli_read_only")
    engine = create_engine(postgres_database_url)
    try:
        before = _table_counts(engine)
        result = _invoke(postgres_database_url, model_version, "--format", "json")
        after = _table_counts(engine)
    finally:
        engine.dispose()

    assert result.exit_code == 0
    assert before == after
    assert before["audit_events"] == after["audit_events"]
    for table_name in (
        "forecast_resolutions",
        "decisions",
        "orders",
        "execution_receipts",
        "settlements",
        "audit_events",
    ):
        assert before[table_name] == after[table_name]


def test_calibration_cli_reporting_sql_is_select_only(
    postgres_database_url: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _, model_version = _seed_dataset(postgres_database_url, "cli_sql")
    engine = create_engine(postgres_database_url)
    captured: list[str] = []

    def capture_statement(
        _connection: object,
        _cursor: object,
        statement: str,
        _parameters: object,
        _context: object,
        _executemany: bool,
    ) -> None:
        captured.append(statement)

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        event.listen(engine, "before_cursor_execute", capture_statement)
        monkeypatch.setattr(
            reporting_cli,
            "_create_postgres_reader",
            lambda _database_url: PostgresLedger(engine=engine),
        )
        try:
            result = _invoke(postgres_database_url, model_version, "--format", "json")
        finally:
            event.remove(engine, "before_cursor_execute", capture_statement)
    finally:
        engine.dispose()

    normalized = tuple(statement.lstrip().upper() for statement in captured)
    assert result.exit_code == 0
    assert captured
    assert all(statement.startswith("SELECT") for statement in normalized)
    assert not any(
        statement.startswith(("INSERT", "UPDATE", "DELETE", "TRUNCATE", "ALTER", "DROP", "CREATE"))
        for statement in normalized
    )
