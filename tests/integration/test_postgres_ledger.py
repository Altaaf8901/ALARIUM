from __future__ import annotations

import os
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

import psycopg
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event, text
from sqlalchemy.engine import URL, make_url
from sqlalchemy.exc import DBAPIError, IntegrityError

from alarium.api.app import create_app
from alarium.config import AppSettings
from alarium.core.enums import (
    DecisionAction,
    Domain,
    ExecutionStatus,
    MarketType,
    SettlementResult,
)
from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
    ForecastResolution,
    MarketSnapshot,
    OrderRequest,
    PortfolioState,
    PriceQuote,
    Settlement,
)
from alarium.data.errors import (
    LedgerConflictError,
    LedgerError,
    LedgerSchemaError,
    LedgerUnavailableError,
)
from alarium.data.in_memory import InMemoryLedger
from alarium.data.postgres import PostgresLedger
from alarium.data.reporting import CalibrationReportFilters

pytestmark = pytest.mark.postgres

MIGRATIONS_PATH = Path(__file__).resolve().parents[2] / "infra" / "postgres" / "init"

type LedgerBundle = tuple[
    MarketSnapshot,
    Forecast,
    Decision,
    OrderRequest,
    ExecutionReceipt,
    Settlement,
]


@pytest.fixture(scope="session")
def postgres_database_url() -> str:
    database_url = os.getenv("ALARIUM_TEST_DATABASE_URL")
    if database_url is None:
        pytest.skip("ALARIUM_TEST_DATABASE_URL is required for PostgreSQL integration tests")
    return database_url


@pytest.fixture(scope="session", autouse=True)
def initialized_postgres(
    postgres_database_url: str,
) -> Iterator[None]:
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


def _build_bundle(prefix: str) -> LedgerBundle:
    now = datetime(2026, 7, 11, 8, 0, tzinfo=UTC)

    quote_yes = PriceQuote(
        quote_id=f"quote_{prefix}_yes",
        venue_id='paper-"venue"-a',
        outcome_id="yes",
        decimal_odds=Decimal("2.0500000000000000001"),
        available_size=Decimal("125.7500"),
        commission_rate=Decimal("0.015"),
        observed_at=now - timedelta(seconds=4),
        received_at=now - timedelta(seconds=3),
        currency="USD",
    )
    quote_no = PriceQuote(
        quote_id=f"quote_{prefix}_no",
        venue_id="paper-venue-b",
        outcome_id="no",
        decimal_odds=Decimal("1.9500000000000000002"),
        available_size=Decimal("80.125"),
        commission_rate=Decimal("0.02"),
        observed_at=now - timedelta(seconds=2),
        received_at=now - timedelta(seconds=1),
        currency="EUR",
    )
    snapshot = MarketSnapshot(
        snapshot_id=f"snapshot_{prefix}",
        event_id=f"event_{prefix}",
        contract_id=f"contract_{prefix}",
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        outcome_ids=("yes", "no"),
        event_start_at=now + timedelta(hours=2),
        captured_at=now,
        jurisdiction='research-"only"',
        settlement_rules_hash="d" * 64,
        source_quality=Decimal("0.987654321"),
        quotes=(quote_yes, quote_no),
        metadata={
            "headline": 'Team "A" vs Team B',
            "nested": {
                "labels": ["alpha", "beta"],
                "confidence": 0.875,
                "verified": True,
                "optional": None,
            },
        },
    )
    forecast = Forecast(
        forecast_id=f"forecast_{prefix}",
        contract_id=snapshot.contract_id,
        outcome_id="yes",
        as_of=now,
        model_version='model-"integration"@1',
        feature_version="features-integration@1",
        trained_through=now - timedelta(days=2),
        probability_mean=Decimal("0.6000000000000000001"),
        probability_lower=Decimal("0.5500000000000000001"),
        probability_upper=Decimal("0.6500000000000000001"),
        market_probability=Decimal("0.4878048780487804878"),
        uncertainty_score=Decimal("0.123456789"),
        explanation_codes=("FORM_EDGE", "MARKET_GAP"),
    )
    decision = Decision(
        decision_id=f"decision_{prefix}",
        snapshot_id=snapshot.snapshot_id,
        forecast_id=forecast.forecast_id,
        event_id=snapshot.event_id,
        contract_id=snapshot.contract_id,
        outcome_id="yes",
        created_at=now,
        action=DecisionAction.BET,
        quote_id=quote_yes.quote_id,
        venue_id=quote_yes.venue_id,
        offered_decimal_odds=quote_yes.decimal_odds,
        mean_net_ev=Decimal("0.0123456789"),
        conservative_net_ev=Decimal("-0.004321"),
        proposed_stake=Decimal("10.2500"),
        approved_stake=Decimal("10.2500"),
        rejection_reasons=(),
    )
    order = OrderRequest(
        order_id=f"order_{prefix}",
        decision_id=decision.decision_id,
        event_id=decision.event_id,
        contract_id=decision.contract_id,
        outcome_id=decision.outcome_id,
        quote_id=quote_yes.quote_id,
        venue_id=quote_yes.venue_id,
        requested_stake=Decimal("10.2500"),
        requested_decimal_odds=quote_yes.decimal_odds,
        submitted_at=now,
    )
    receipt = ExecutionReceipt(
        receipt_id=f"receipt_{prefix}",
        order_id=order.order_id,
        status=ExecutionStatus.FILLED,
        filled_stake=Decimal("10.2500"),
        filled_decimal_odds=Decimal("2.0400000000000000001"),
        executed_at=now + timedelta(seconds=1),
        message='paper fill said "accepted"',
    )
    settlement = Settlement(
        settlement_id=f"settlement_{prefix}",
        order_id=order.order_id,
        result=SettlementResult.WIN,
        stake=Decimal("10.2500"),
        decimal_odds=receipt.filled_decimal_odds,
        pnl=Decimal("10.660000000000000001025"),
        settled_at=now + timedelta(hours=4),
    )
    return snapshot, forecast, decision, order, receipt, settlement


def _unique_prefix(label: str) -> str:
    return f"{label}_{uuid4().hex}"


def _build_reporting_bundle(
    prefix: str,
    *,
    created_at: datetime,
    model_version: str,
    domain: Domain = Domain.SPORTS,
    market_type: MarketType = MarketType.BINARY,
    action: DecisionAction = DecisionAction.BET,
) -> tuple[MarketSnapshot, Forecast, Decision]:
    snapshot, forecast, decision, _, _, _ = _build_bundle(prefix)
    snapshot = snapshot.model_copy(update={"domain": domain, "market_type": market_type})
    forecast = forecast.model_copy(update={"model_version": model_version})
    decision_updates: dict[str, object] = {"created_at": created_at, "action": action}
    if action is DecisionAction.NO_BET:
        decision_updates["approved_stake"] = Decimal("0")
    decision = decision.model_copy(update=decision_updates)
    return snapshot, forecast, decision


def _append_reporting_record(
    ledger: PostgresLedger | InMemoryLedger,
    record: tuple[MarketSnapshot, Forecast, Decision],
    resolution: ForecastResolution | None = None,
) -> None:
    snapshot, forecast, decision = record
    ledger.append_snapshot(snapshot)
    ledger.append_forecast(forecast)
    if resolution is not None:
        ledger.append_resolution(resolution)
    ledger.append_decision(decision)


def _render_url(url: URL) -> str:
    return url.render_as_string(hide_password=False)


def _sqlstate(error: DBAPIError) -> str | None:
    value = getattr(error.orig, "sqlstate", None)
    return None if value is None else str(value)


def test_postgres_round_trips_every_record_type_and_audits(
    postgres_database_url: str,
) -> None:
    snapshot, forecast, decision, order, receipt, settlement = _build_bundle(
        _unique_prefix("roundtrip")
    )

    with PostgresLedger(postgres_database_url) as ledger:
        ledger.append_snapshot(snapshot)
        ledger.append_forecast(forecast)
        ledger.append_decision(decision)
        ledger.append_order(order)
        ledger.append_receipt(receipt)
        ledger.append_settlement(settlement)

        loaded_snapshot = ledger.get_snapshot(snapshot.snapshot_id)
        loaded_forecast = ledger.get_forecast(forecast.forecast_id)
        loaded_decision = ledger.get_decision(decision.decision_id)
        loaded_order = ledger.get_order(order.order_id)
        loaded_receipt = ledger.get_receipt(receipt.receipt_id)
        loaded_settlement = ledger.get_settlement(settlement.settlement_id)

        assert loaded_snapshot == snapshot
        assert loaded_forecast == forecast
        assert loaded_decision == decision
        assert loaded_order == order
        assert loaded_receipt == receipt
        assert loaded_settlement == settlement

        assert loaded_snapshot is not None
        assert loaded_snapshot.outcome_ids == ("yes", "no")
        assert tuple(quote.quote_id for quote in loaded_snapshot.quotes) == (
            snapshot.quotes[0].quote_id,
            snapshot.quotes[1].quote_id,
        )
        assert loaded_snapshot.quotes[0].decimal_odds == Decimal("2.0500000000000000001")
        assert loaded_snapshot.metadata == snapshot.metadata
        assert loaded_snapshot.captured_at.tzinfo is not None
        assert isinstance(loaded_snapshot.domain, Domain)
        assert isinstance(loaded_snapshot.market_type, MarketType)

        assert loaded_forecast is not None
        assert loaded_forecast.explanation_codes == (
            "FORM_EDGE",
            "MARKET_GAP",
        )
        assert loaded_forecast.probability_mean == Decimal("0.6000000000000000001")

        assert loaded_receipt is not None
        assert loaded_receipt.status is ExecutionStatus.FILLED
        assert loaded_receipt.message == 'paper fill said "accepted"'

        assert loaded_settlement is not None
        assert loaded_settlement.result is SettlementResult.WIN
        assert loaded_settlement.pnl == Decimal("10.660000000000000001025")

        assert ledger.get_snapshot("missing_snapshot") is None
        assert ledger.get_forecast("missing_forecast") is None
        assert ledger.get_decision("missing_decision") is None
        assert ledger.get_order("missing_order") is None
        assert ledger.get_receipt("missing_receipt") is None
        assert ledger.get_settlement("missing_settlement") is None

    audit_ids = (
        snapshot.snapshot_id,
        snapshot.quotes[0].quote_id,
        snapshot.quotes[1].quote_id,
        forecast.forecast_id,
        decision.decision_id,
        order.order_id,
        receipt.receipt_id,
        settlement.settlement_id,
    )
    parameters = {f"entity_{index}": entity_id for index, entity_id in enumerate(audit_ids)}
    placeholders = ", ".join(f":entity_{index}" for index in range(len(audit_ids)))

    engine = create_engine(postgres_database_url)
    try:
        with engine.connect() as connection:
            persisted_mode = connection.execute(
                text("SELECT mode FROM orders WHERE order_id = :order_id"),
                {"order_id": order.order_id},
            ).scalar_one()
            audit_count = connection.execute(
                text(f"SELECT COUNT(*) FROM audit_events WHERE entity_id IN ({placeholders})"),
                parameters,
            ).scalar_one()
    finally:
        engine.dispose()

    assert persisted_mode == "paper"
    assert int(audit_count) == 8


def test_postgres_round_trips_and_audits_forecast_resolution(
    postgres_database_url: str,
) -> None:
    forecast = _build_bundle(_unique_prefix("resolution_roundtrip"))[1]
    resolution = ForecastResolution(
        resolution_id=f"resolution_{forecast.forecast_id}",
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=forecast.as_of + timedelta(hours=3),
    )

    with PostgresLedger(postgres_database_url) as ledger:
        ledger.append_forecast(forecast)
        ledger.append_resolution(resolution)
        assert ledger.get_resolution(resolution.resolution_id) == resolution
        assert ledger.get_resolution("missing_resolution") is None

    engine = create_engine(postgres_database_url)
    try:
        with engine.connect() as connection:
            audit_count = connection.execute(
                text(
                    "SELECT COUNT(*) FROM audit_events "
                    "WHERE entity_type = 'forecast_resolutions' AND entity_id = :entity_id"
                ),
                {"entity_id": resolution.resolution_id},
            ).scalar_one()
    finally:
        engine.dispose()

    assert int(audit_count) == 1


def test_postgres_rejects_duplicate_resolution_and_resolved_forecast(
    postgres_database_url: str,
) -> None:
    forecast = _build_bundle(_unique_prefix("resolution_duplicates"))[1]
    resolution = ForecastResolution(
        resolution_id=f"resolution_{forecast.forecast_id}",
        forecast_id=forecast.forecast_id,
        observed_outcome=0,
        resolved_at=forecast.as_of + timedelta(hours=1),
    )

    with PostgresLedger(postgres_database_url) as ledger:
        ledger.append_forecast(forecast)
        ledger.append_resolution(resolution)

        with pytest.raises(
            LedgerConflictError,
            match=rf"duplicate resolution_id: {resolution.resolution_id}",
        ):
            ledger.append_resolution(resolution)

        second = resolution.model_copy(update={"resolution_id": f"{resolution.resolution_id}_2"})
        with pytest.raises(
            LedgerConflictError,
            match=rf"forecast_id already resolved: {forecast.forecast_id}",
        ):
            ledger.append_resolution(second)


def test_postgres_calibration_reporting_filters_orders_and_matches_in_memory(
    postgres_database_url: str,
) -> None:
    prefix = _unique_prefix("calibration_reporting")
    model_version = f"model_{prefix}"
    base_time = datetime(2090, 1, 1, 12, 0, tzinfo=UTC)
    earlier = _build_reporting_bundle(
        f"{prefix}_a",
        created_at=base_time,
        model_version=model_version,
    )
    same_time = _build_reporting_bundle(
        f"{prefix}_b",
        created_at=base_time + timedelta(minutes=1),
        model_version=model_version,
        domain=Domain.POLITICS,
        market_type=MarketType.SPREAD,
        action=DecisionAction.NO_BET,
    )
    later = _build_reporting_bundle(
        f"{prefix}_c",
        created_at=base_time + timedelta(minutes=1),
        model_version=model_version,
    )
    resolution = ForecastResolution(
        resolution_id=f"resolution_{prefix}",
        forecast_id=earlier[1].forecast_id,
        observed_outcome=1,
        resolved_at=base_time + timedelta(hours=1),
    )
    memory = InMemoryLedger()

    with PostgresLedger(postgres_database_url) as postgres:
        for ledger in (postgres, memory):
            _append_reporting_record(ledger, earlier, resolution)
            _append_reporting_record(ledger, later)
            _append_reporting_record(ledger, same_time)

        isolated = CalibrationReportFilters(model_version=model_version)
        postgres_rows = postgres.read_calibration_rows(isolated)

        assert postgres_rows == memory.read_calibration_rows(isolated)
        assert tuple(row.decision.decision_id for row in postgres_rows) == (
            earlier[2].decision_id,
            same_time[2].decision_id,
            later[2].decision_id,
        )
        assert postgres_rows[0].decision == earlier[2]
        assert postgres_rows[0].forecast == earlier[1]
        assert postgres_rows[0].resolution == resolution
        assert postgres_rows[0].domain is Domain.SPORTS
        assert postgres_rows[0].market_type is MarketType.BINARY
        assert postgres_rows[1].resolution is None

        def decision_ids(filters: CalibrationReportFilters) -> tuple[str, ...]:
            return tuple(
                row.decision.decision_id for row in postgres.read_calibration_rows(filters)
            )

        assert decision_ids(
            CalibrationReportFilters(
                created_at_from=base_time + timedelta(minutes=1),
                model_version=model_version,
            )
        ) == (same_time[2].decision_id, later[2].decision_id)
        assert decision_ids(
            CalibrationReportFilters(
                created_at_before=base_time + timedelta(minutes=1),
                model_version=model_version,
            )
        ) == (earlier[2].decision_id,)
        assert decision_ids(
            CalibrationReportFilters(model_version=model_version, domain=Domain.SPORTS)
        ) == (earlier[2].decision_id, later[2].decision_id)
        assert decision_ids(
            CalibrationReportFilters(model_version=model_version, domain=Domain.POLITICS)
        ) == (same_time[2].decision_id,)
        assert decision_ids(
            CalibrationReportFilters(
                model_version=model_version,
                market_type=MarketType.BINARY,
            )
        ) == (earlier[2].decision_id, later[2].decision_id)
        assert decision_ids(
            CalibrationReportFilters(
                model_version=model_version,
                market_type=MarketType.SPREAD,
            )
        ) == (same_time[2].decision_id,)
        assert decision_ids(
            CalibrationReportFilters(
                model_version=model_version,
                action=DecisionAction.BET,
            )
        ) == (earlier[2].decision_id, later[2].decision_id)
        assert decision_ids(
            CalibrationReportFilters(
                model_version=model_version,
                action=DecisionAction.NO_BET,
            )
        ) == (same_time[2].decision_id,)
        assert (
            postgres.read_calibration_rows(
                CalibrationReportFilters(model_version="nonmatching-model")
            )
            == ()
        )
        assert decision_ids(
            CalibrationReportFilters(
                model_version=model_version,
                domain=Domain.POLITICS,
                market_type=MarketType.SPREAD,
                action=DecisionAction.NO_BET,
            )
        ) == (same_time[2].decision_id,)
        assert (
            decision_ids(
                CalibrationReportFilters(
                    model_version=model_version,
                    domain=Domain.POLITICS,
                    market_type=MarketType.BINARY,
                    action=DecisionAction.NO_BET,
                )
            )
            == ()
        )


def test_postgres_calibration_reporting_is_select_only_and_preserves_all_counts(
    postgres_database_url: str,
) -> None:
    prefix = _unique_prefix("calibration_read_only")
    model_version = f"model_{prefix}"
    record = _build_reporting_bundle(
        prefix,
        created_at=datetime(2091, 1, 1, tzinfo=UTC),
        model_version=model_version,
    )
    resolution = ForecastResolution(
        resolution_id=f"resolution_{prefix}",
        forecast_id=record[1].forecast_id,
        observed_outcome=0,
        resolved_at=datetime(2091, 1, 2, tzinfo=UTC),
    )
    table_names = (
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
    engine = create_engine(postgres_database_url)
    ledger = PostgresLedger(engine=engine)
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
        _append_reporting_record(ledger, record, resolution)
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            before = {
                name: int(connection.execute(text(f"SELECT COUNT(*) FROM {name}")).scalar_one())
                for name in table_names
            }

        event.listen(engine, "before_cursor_execute", capture_statement)
        try:
            rows = ledger.read_calibration_rows(
                CalibrationReportFilters(model_version=model_version)
            )
        finally:
            event.remove(engine, "before_cursor_execute", capture_statement)

        with engine.connect() as connection:
            after = {
                name: int(connection.execute(text(f"SELECT COUNT(*) FROM {name}")).scalar_one())
                for name in table_names
            }
    finally:
        ledger.dispose()
        engine.dispose()

    normalized = tuple(statement.lstrip().upper() for statement in captured)
    assert captured
    assert all(statement.startswith("SELECT") for statement in normalized)
    assert not any(
        statement.startswith(("INSERT", "UPDATE", "DELETE", "TRUNCATE")) for statement in normalized
    )
    assert before == after
    assert len(rows) == 1
    assert rows[0].decision == record[2]
    assert rows[0].forecast == record[1]
    assert rows[0].resolution == resolution


def test_postgres_rejects_every_duplicate_identifier(
    postgres_database_url: str,
) -> None:
    snapshot, forecast, decision, order, receipt, settlement = _build_bundle(
        _unique_prefix("duplicates")
    )

    with PostgresLedger(postgres_database_url) as ledger:
        ledger.append_snapshot(snapshot)
        ledger.append_forecast(forecast)
        ledger.append_decision(decision)
        ledger.append_order(order)
        ledger.append_receipt(receipt)
        ledger.append_settlement(settlement)

        with pytest.raises(
            LedgerConflictError,
            match=rf"duplicate snapshot_id: {snapshot.snapshot_id}",
        ):
            ledger.append_snapshot(snapshot)

        with pytest.raises(
            LedgerConflictError,
            match=rf"duplicate forecast_id: {forecast.forecast_id}",
        ):
            ledger.append_forecast(forecast)

        with pytest.raises(
            LedgerConflictError,
            match=rf"duplicate decision_id: {decision.decision_id}",
        ):
            ledger.append_decision(decision)

        with pytest.raises(
            LedgerConflictError,
            match=rf"duplicate order_id: {order.order_id}",
        ):
            ledger.append_order(order)

        with pytest.raises(
            LedgerConflictError,
            match=rf"duplicate receipt_id: {receipt.receipt_id}",
        ):
            ledger.append_receipt(receipt)

        with pytest.raises(
            LedgerConflictError,
            match=rf"duplicate settlement_id: {settlement.settlement_id}",
        ):
            ledger.append_settlement(settlement)


def test_postgres_atomic_commit_and_rollback(
    postgres_database_url: str,
) -> None:
    committed = _build_bundle(_unique_prefix("atomic_commit"))
    rolled_back = _build_bundle(_unique_prefix("atomic_rollback"))
    committed_resolution = ForecastResolution(
        resolution_id=f"resolution_{committed[1].forecast_id}",
        forecast_id=committed[1].forecast_id,
        observed_outcome=1,
        resolved_at=committed[1].as_of + timedelta(hours=1),
    )
    rolled_back_resolution = ForecastResolution(
        resolution_id=f"resolution_{rolled_back[1].forecast_id}",
        forecast_id=rolled_back[1].forecast_id,
        observed_outcome=0,
        resolved_at=rolled_back[1].as_of + timedelta(hours=1),
    )

    with PostgresLedger(postgres_database_url) as ledger:
        with ledger.atomic() as batch:
            batch.append_snapshot(committed[0])
            batch.append_forecast(committed[1])
            batch.append_resolution(committed_resolution)
            batch.append_decision(committed[2])
            batch.append_order(committed[3])
            batch.append_receipt(committed[4])
            batch.append_settlement(committed[5])

            assert batch.get_snapshot(committed[0].snapshot_id) == committed[0]
            assert ledger.get_snapshot(committed[0].snapshot_id) is None

        assert ledger.get_snapshot(committed[0].snapshot_id) == committed[0]
        assert ledger.get_forecast(committed[1].forecast_id) == committed[1]
        assert ledger.get_resolution(committed_resolution.resolution_id) == committed_resolution
        assert ledger.get_decision(committed[2].decision_id) == committed[2]
        assert ledger.get_order(committed[3].order_id) == committed[3]
        assert ledger.get_receipt(committed[4].receipt_id) == committed[4]
        assert ledger.get_settlement(committed[5].settlement_id) == committed[5]

        with (
            pytest.raises(LedgerConflictError),
            ledger.atomic() as batch,
        ):
            batch.append_snapshot(rolled_back[0])
            batch.append_forecast(rolled_back[1])
            batch.append_resolution(rolled_back_resolution)
            batch.append_forecast(committed[1])

        assert ledger.get_snapshot(rolled_back[0].snapshot_id) is None
        assert ledger.get_resolution(rolled_back_resolution.resolution_id) is None


def test_postgres_foreign_key_failure_leaves_no_record(
    postgres_database_url: str,
) -> None:
    _, _, decision, _, _, _ = _build_bundle(_unique_prefix("foreign_key"))
    invalid_decision = decision.model_copy(
        update={
            "decision_id": f"{decision.decision_id}_invalid",
            "snapshot_id": "missing_snapshot",
            "forecast_id": "missing_forecast",
        }
    )

    with PostgresLedger(postgres_database_url) as ledger:
        with pytest.raises(LedgerError) as error:
            ledger.append_decision(invalid_decision)

        cause = error.value.__cause__
        assert isinstance(cause, IntegrityError)
        assert _sqlstate(cause) == "23503"
        assert ledger.get_decision(invalid_decision.decision_id) is None


def test_postgres_append_only_trigger_rejects_update(
    postgres_database_url: str,
) -> None:
    forecast = _build_bundle(_unique_prefix("immutable"))[1]

    with PostgresLedger(postgres_database_url) as ledger:
        ledger.append_forecast(forecast)

    engine = create_engine(postgres_database_url)
    try:
        with engine.connect() as connection:
            transaction = connection.begin()

            with pytest.raises(DBAPIError) as error:
                connection.execute(
                    text(
                        "UPDATE forecasts "
                        "SET model_version = :model_version "
                        "WHERE forecast_id = :forecast_id"
                    ),
                    {
                        "model_version": "forbidden-change",
                        "forecast_id": forecast.forecast_id,
                    },
                )

            transaction.rollback()
    finally:
        engine.dispose()

    assert _sqlstate(error.value) == "55000"

    with PostgresLedger(postgres_database_url) as ledger:
        assert ledger.get_forecast(forecast.forecast_id) == forecast


@pytest.mark.parametrize(
    "statement",
    [
        "UPDATE forecast_resolutions SET observed_outcome = 0 WHERE resolution_id = :id",
        "DELETE FROM forecast_resolutions WHERE resolution_id = :id",
        "TRUNCATE forecast_resolutions",
    ],
)
def test_forecast_resolutions_reject_update_delete_and_truncate(
    postgres_database_url: str,
    statement: str,
) -> None:
    forecast = _build_bundle(_unique_prefix("resolution_immutable"))[1]
    resolution = ForecastResolution(
        resolution_id=f"resolution_{forecast.forecast_id}",
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=forecast.as_of + timedelta(hours=1),
    )
    with PostgresLedger(postgres_database_url) as ledger:
        ledger.append_forecast(forecast)
        ledger.append_resolution(resolution)

    engine = create_engine(postgres_database_url)
    try:
        with engine.connect() as connection:
            transaction = connection.begin()
            with pytest.raises(DBAPIError) as error:
                connection.execute(text(statement), {"id": resolution.resolution_id})
            transaction.rollback()
    finally:
        engine.dispose()

    assert _sqlstate(error.value) == "55000"


def test_postgres_schema_and_unavailability_translation(
    postgres_database_url: str,
) -> None:
    incompatible = PostgresLedger(
        postgres_database_url,
        expected_schema_version=999,
    )
    try:
        with pytest.raises(
            LedgerSchemaError,
            match="expected 999, got 2",
        ):
            incompatible.validate_schema()
    finally:
        incompatible.dispose()

    base_url = make_url(postgres_database_url)
    missing_schema_url = _render_url(base_url.set(database="postgres"))
    missing_schema = PostgresLedger(missing_schema_url)
    try:
        with pytest.raises(
            LedgerSchemaError,
            match="schema is missing or incompatible",
        ):
            missing_schema.validate_schema()
    finally:
        missing_schema.dispose()

    unavailable_query = dict(base_url.query)
    unavailable_query["connect_timeout"] = "1"
    unavailable_url = _render_url(
        base_url.set(
            port=1,
            query=unavailable_query,
        )
    )
    unavailable = PostgresLedger(unavailable_url)
    try:
        with pytest.raises(
            LedgerUnavailableError,
            match="PostgreSQL ledger is unavailable",
        ):
            unavailable.ping()
    finally:
        unavailable.dispose()


def test_postgres_disposal_is_deterministic(
    postgres_database_url: str,
) -> None:
    ledger = PostgresLedger(postgres_database_url)

    assert ledger.ping() is True

    ledger.dispose()
    ledger.dispose()

    with pytest.raises(
        LedgerUnavailableError,
        match="engine is disposed",
    ):
        ledger.ping()


def test_api_uses_configured_postgres_ledger_and_disposes_on_shutdown(
    postgres_database_url: str,
    market: MarketSnapshot,
    forecast: Forecast,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    settings = AppSettings(database_url=postgres_database_url)
    app = create_app(settings)

    with TestClient(app) as client:
        ledger = app.state.ledger

        assert isinstance(ledger, PostgresLedger)
        assert ledger.ping() is True

        health = client.get("/health")
        assert health.status_code == 200
        assert health.json()["live_enabled"] is False

        decision = client.post(
            "/v1/decisions/value",
            json={
                "market": market.model_dump(mode="json"),
                "forecast": forecast.model_dump(mode="json"),
                "portfolio": portfolio.model_dump(mode="json"),
                "as_of": now.isoformat(),
            },
        )
        assert decision.status_code == 200
        assert decision.json()["action"] == "BET"

    with pytest.raises(
        LedgerUnavailableError,
        match="PostgreSQL ledger engine is disposed",
    ):
        ledger.ping()


def test_api_startup_propagates_unavailable_database_and_disposes_owned_ledger(
    postgres_database_url: str,
) -> None:
    base_url = make_url(postgres_database_url)
    unavailable_query = dict(base_url.query)
    unavailable_query["connect_timeout"] = "1"
    unavailable_url = _render_url(
        base_url.set(
            port=1,
            query=unavailable_query,
        )
    )
    app = create_app(AppSettings(database_url=unavailable_url))

    with (
        pytest.raises(
            LedgerUnavailableError,
            match="PostgreSQL ledger is unavailable",
        ),
        TestClient(app),
    ):
        pass

    ledger = app.state.ledger
    assert isinstance(ledger, PostgresLedger)

    with pytest.raises(
        LedgerUnavailableError,
        match="PostgreSQL ledger engine is disposed",
    ):
        ledger.ping()


def test_api_startup_propagates_missing_schema_and_disposes_owned_ledger(
    postgres_database_url: str,
) -> None:
    base_url = make_url(postgres_database_url)
    missing_schema_url = _render_url(base_url.set(database="postgres"))
    app = create_app(AppSettings(database_url=missing_schema_url))

    with (
        pytest.raises(
            LedgerSchemaError,
            match="PostgreSQL ledger schema is missing or incompatible",
        ),
        TestClient(app),
    ):
        pass

    ledger = app.state.ledger
    assert isinstance(ledger, PostgresLedger)

    with pytest.raises(
        LedgerUnavailableError,
        match="PostgreSQL ledger engine is disposed",
    ):
        ledger.ping()


def test_api_startup_propagates_incompatible_schema_without_disposing_external_ledger(
    postgres_database_url: str,
) -> None:
    ledger = PostgresLedger(
        postgres_database_url,
        expected_schema_version=999,
    )
    app = create_app(AppSettings(), ledger=ledger)

    try:
        with (
            pytest.raises(
                LedgerSchemaError,
                match="expected 999, got 2",
            ),
            TestClient(app),
        ):
            pass

        assert ledger.ping() is True
    finally:
        ledger.dispose()
