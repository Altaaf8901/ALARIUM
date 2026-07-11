from datetime import datetime, timedelta
from decimal import Decimal
from unittest.mock import MagicMock, patch

import pytest
from sqlalchemy.engine import Connection, Engine
from sqlalchemy.exc import (
    IntegrityError,
    OperationalError,
    ProgrammingError,
)
from sqlalchemy.exc import (
    TimeoutError as SQLAlchemyTimeoutError,
)

from alarium.core.enums import DecisionAction, Domain, ExecutionStatus, MarketType, SettlementResult
from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
    ForecastResolution,
    MarketSnapshot,
    OrderRequest,
    Settlement,
)
from alarium.data.errors import (
    LedgerConflictError,
    LedgerSchemaError,
    LedgerUnavailableError,
)
from alarium.data.interfaces import Ledger
from alarium.data.postgres import PostgresLedger
from alarium.data.postgres_mapping import (
    decision_to_row,
    forecast_to_row,
    order_to_row,
    resolution_to_row,
    snapshot_to_rows,
)
from alarium.data.reporting import CalibrationReader, CalibrationReportFilters


class _Diagnostics:
    constraint_name: str = "forecasts_pkey"


class _UniqueViolation(Exception):
    sqlstate: str = "23505"
    diag: _Diagnostics = _Diagnostics()


class _ResolutionIdDiagnostics:
    constraint_name: str = "forecast_resolutions_pkey"


class _ResolutionIdViolation(Exception):
    sqlstate: str = "23505"
    diag: _ResolutionIdDiagnostics = _ResolutionIdDiagnostics()


class _ResolutionForecastDiagnostics:
    constraint_name: str = "forecast_resolutions_forecast_id_key"


class _ResolutionForecastViolation(Exception):
    sqlstate: str = "23505"
    diag: _ResolutionForecastDiagnostics = _ResolutionForecastDiagnostics()


def _mock_engine() -> tuple[MagicMock, MagicMock]:
    engine = MagicMock(spec=Engine)
    connection = MagicMock(spec=Connection)

    engine.begin.return_value.__enter__.return_value = connection
    engine.connect.return_value.__enter__.return_value = connection

    return engine, connection


def _ledger_records(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> tuple[Decision, OrderRequest, ExecutionReceipt, Settlement]:
    quote = market.quotes[0]
    stake = Decimal("10.00")

    decision = Decision(
        decision_id="decision_postgres_unit",
        snapshot_id=market.snapshot_id,
        forecast_id=forecast.forecast_id,
        event_id=market.event_id,
        contract_id=market.contract_id,
        outcome_id=forecast.outcome_id,
        created_at=now,
        action=DecisionAction.BET,
        quote_id=quote.quote_id,
        venue_id=quote.venue_id,
        offered_decimal_odds=quote.decimal_odds,
        proposed_stake=stake,
        approved_stake=stake,
    )
    order = OrderRequest(
        order_id="order_postgres_unit",
        decision_id=decision.decision_id,
        event_id=decision.event_id,
        contract_id=decision.contract_id,
        outcome_id=decision.outcome_id,
        quote_id=quote.quote_id,
        venue_id=quote.venue_id,
        requested_stake=stake,
        requested_decimal_odds=quote.decimal_odds,
        submitted_at=now,
    )
    receipt = ExecutionReceipt(
        receipt_id="receipt_postgres_unit",
        order_id=order.order_id,
        status=ExecutionStatus.FILLED,
        filled_stake=stake,
        filled_decimal_odds=quote.decimal_odds,
        executed_at=now,
        message="paper fill",
    )
    settlement = Settlement(
        settlement_id="settlement_postgres_unit",
        order_id=order.order_id,
        result=SettlementResult.WIN,
        stake=stake,
        decimal_odds=quote.decimal_odds,
        pnl=stake * (quote.decimal_odds - Decimal("1")),
        settled_at=now,
    )
    return decision, order, receipt, settlement


def _reporting_row(
    market: MarketSnapshot,
    forecast: Forecast,
    decision: Decision,
    now: datetime,
    resolution: ForecastResolution | None = None,
) -> dict[str, object]:
    row: dict[str, object] = {
        **{f"decision__{key}": value for key, value in decision_to_row(decision).items()},
        "decision__inserted_at": now,
        **{f"forecast__{key}": value for key, value in forecast_to_row(forecast).items()},
        "forecast__inserted_at": now,
        "snapshot__domain": market.domain.value,
        "snapshot__market_type": market.market_type.value,
    }
    resolution_values: dict[str, object | None] = {
        "resolution_id": None,
        "forecast_id": None,
        "observed_outcome": None,
        "resolved_at": None,
        "inserted_at": None,
    }
    if resolution is not None:
        resolution_values.update(resolution_to_row(resolution))
        resolution_values["inserted_at"] = now
    row.update({f"resolution__{key}": value for key, value in resolution_values.items()})
    return row


def test_postgres_ledger_satisfies_ledger_protocol_for_type_checking() -> None:
    engine, _ = _mock_engine()
    ledger: Ledger = PostgresLedger(engine=engine)

    assert ledger is not None


def test_postgres_ledger_satisfies_calibration_reader_for_type_checking() -> None:
    engine, _ = _mock_engine()
    reader: CalibrationReader = PostgresLedger(engine=engine)

    assert reader is not None


def test_calibration_reporting_executes_one_select_and_reconstructs_rows(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    decision, _, _, _ = _ledger_records(market, forecast, now)
    resolution = ForecastResolution(
        resolution_id="resolution_reporting_unit",
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=now + timedelta(hours=1),
    )
    unresolved_decision = decision.model_copy(
        update={"decision_id": "decision_reporting_unresolved"}
    )
    result = MagicMock()
    result.mappings.return_value.all.return_value = [
        _reporting_row(market, forecast, decision, now, resolution),
        _reporting_row(market, forecast, unresolved_decision, now),
    ]
    connection.execute.return_value = result

    rows = ledger.read_calibration_rows()

    engine.connect.assert_called_once_with()
    engine.begin.assert_not_called()
    connection.execute.assert_called_once()
    statement = connection.execute.call_args.args[0]
    assert statement.is_select is True
    assert statement.is_insert is False
    assert statement.is_update is False
    assert statement.is_delete is False
    assert rows[0].decision == decision
    assert rows[0].forecast == forecast
    assert rows[0].resolution == resolution
    assert rows[0].domain is Domain.SPORTS
    assert rows[0].market_type is MarketType.BINARY
    assert rows[1].decision == unresolved_decision
    assert rows[1].resolution is None


def test_calibration_reporting_query_has_required_joins_filters_and_ordering(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    result = MagicMock()
    result.mappings.return_value.all.return_value = []
    connection.execute.return_value = result
    filters = CalibrationReportFilters(
        created_at_from=now,
        created_at_before=now + timedelta(days=1),
        model_version=forecast.model_version,
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        action=DecisionAction.BET,
    )

    assert ledger.read_calibration_rows(filters) == ()

    statement = connection.execute.call_args.args[0]
    compiled = statement.compile()
    sql = " ".join(str(compiled).split())
    assert "decisions JOIN forecasts ON decisions.forecast_id = forecasts.forecast_id" in sql
    assert "JOIN market_snapshots ON decisions.snapshot_id = market_snapshots.snapshot_id" in sql
    assert (
        "LEFT OUTER JOIN forecast_resolutions ON forecasts.forecast_id = "
        "forecast_resolutions.forecast_id" in sql
    )
    assert "decisions.created_at >=" in sql
    assert "decisions.created_at <" in sql
    assert "forecasts.model_version =" in sql
    assert "market_snapshots.domain =" in sql
    assert "market_snapshots.market_type =" in sql
    assert "decisions.action =" in sql
    assert sql.endswith("ORDER BY decisions.created_at ASC, decisions.decision_id ASC")
    assert set(compiled.params.values()) == {
        now,
        now + timedelta(days=1),
        forecast.model_version,
        Domain.SPORTS.value,
        MarketType.BINARY.value,
        DecisionAction.BET.value,
    }


def test_append_snapshot_uses_one_transaction_and_insert_only(
    market: MarketSnapshot,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)

    ledger.append_snapshot(market)

    engine.begin.assert_called_once_with()
    assert connection.execute.call_count == 2

    snapshot_call = connection.execute.call_args_list[0]
    quote_call = connection.execute.call_args_list[1]

    snapshot_statement = snapshot_call.args[0]
    quote_statement = quote_call.args[0]

    assert snapshot_statement.is_insert
    assert quote_statement.is_insert
    assert snapshot_call.args[1]["snapshot_id"] == market.snapshot_id
    assert [row["quote_id"] for row in quote_call.args[1]] == [
        quote.quote_id for quote in market.quotes
    ]


def test_get_snapshot_uses_select_only_and_reconstructs_quotes(
    market: MarketSnapshot,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    snapshot_row, quote_rows = snapshot_to_rows(market)

    snapshot_result = MagicMock()
    snapshot_result.mappings.return_value.one_or_none.return_value = snapshot_row

    quotes_result = MagicMock()
    quotes_result.mappings.return_value.all.return_value = list(reversed(quote_rows))

    connection.execute.side_effect = [snapshot_result, quotes_result]

    reconstructed = ledger.get_snapshot(market.snapshot_id)

    assert reconstructed == market
    assert connection.execute.call_count == 2
    assert all(call.args[0].is_select for call in connection.execute.call_args_list)


def test_forecast_append_and_get_preserve_mapping(
    forecast: Forecast,
    now: datetime,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)

    ledger.append_forecast(forecast)

    append_call = connection.execute.call_args
    assert append_call.args[0].is_insert
    assert append_call.args[1] == forecast_to_row(forecast)

    connection.reset_mock()
    result = MagicMock()
    row = forecast_to_row(forecast)
    row["inserted_at"] = now
    result.mappings.return_value.one_or_none.return_value = row
    connection.execute.return_value = result

    assert ledger.get_forecast(forecast.forecast_id) == forecast
    assert connection.execute.call_args.args[0].is_select


def test_get_forecast_returns_none_when_identifier_is_missing() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    result = MagicMock()
    result.mappings.return_value.one_or_none.return_value = None
    connection.execute.return_value = result

    assert ledger.get_forecast("missing_forecast") is None


def test_resolution_append_and_get_preserve_mapping(
    forecast: Forecast,
    now: datetime,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    resolution = ForecastResolution(
        resolution_id="resolution_postgres_unit",
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=now,
    )

    ledger.append_resolution(resolution)

    append_call = connection.execute.call_args
    assert append_call.args[0].is_insert
    assert append_call.args[1] == resolution_to_row(resolution)

    connection.reset_mock()
    result = MagicMock()
    row = resolution_to_row(resolution)
    row["inserted_at"] = now
    result.mappings.return_value.one_or_none.return_value = row
    connection.execute.return_value = result

    assert ledger.get_resolution(resolution.resolution_id) == resolution
    assert connection.execute.call_args.args[0].is_select


def test_get_resolution_returns_none_when_identifier_is_missing() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    result = MagicMock()
    result.mappings.return_value.one_or_none.return_value = None
    connection.execute.return_value = result

    assert ledger.get_resolution("missing_resolution") is None


def test_atomic_reuses_one_connection_for_all_record_types(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    decision, order, receipt, settlement = _ledger_records(
        market,
        forecast,
        now,
    )
    resolution = ForecastResolution(
        resolution_id="resolution_postgres_unit",
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=now,
    )

    with ledger.atomic() as batch:
        batch.append_snapshot(market)
        batch.append_forecast(forecast)
        batch.append_resolution(resolution)
        batch.append_decision(decision)
        batch.append_order(order)
        batch.append_receipt(receipt)
        batch.append_settlement(settlement)

    engine.connect.assert_called_once_with()
    connection.begin.assert_called_once_with()
    engine.begin.assert_not_called()
    assert connection.execute.call_count == 8


def test_nested_atomic_uses_savepoint_on_bound_connection(
    forecast: Forecast,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)

    with ledger.atomic() as batch, batch.atomic() as nested:
        nested.append_forecast(forecast)

    connection.begin_nested.assert_called_once_with()
    assert connection.execute.call_count == 1


def test_atomic_propagates_failure_through_transaction_context(
    forecast: Forecast,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    transaction = connection.begin.return_value

    with (
        pytest.raises(RuntimeError, match="force rollback"),
        ledger.atomic() as batch,
    ):
        batch.append_forecast(forecast)
        raise RuntimeError("force rollback")

    exit_call = transaction.__exit__.call_args
    assert exit_call.args[0] is RuntimeError


def test_duplicate_identifier_is_translated_to_conflict(
    forecast: Forecast,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    connection.execute.side_effect = IntegrityError(
        "INSERT",
        {},
        _UniqueViolation("duplicate key"),
    )

    with pytest.raises(
        LedgerConflictError,
        match=rf"duplicate forecast_id: {forecast.forecast_id}",
    ):
        ledger.append_forecast(forecast)


@pytest.mark.parametrize(
    ("original_error", "message"),
    [
        (_ResolutionIdViolation("duplicate key"), "duplicate resolution_id: resolution_duplicate"),
        (
            _ResolutionForecastViolation("duplicate key"),
            "forecast_id already resolved: forecast_duplicate",
        ),
    ],
)
def test_resolution_unique_violations_are_translated_with_correct_values(
    original_error: Exception,
    message: str,
    now: datetime,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    resolution = ForecastResolution(
        resolution_id="resolution_duplicate",
        forecast_id="forecast_duplicate",
        observed_outcome=0,
        resolved_at=now,
    )
    connection.execute.side_effect = IntegrityError("INSERT", {}, original_error)

    with pytest.raises(LedgerConflictError, match=message):
        ledger.append_resolution(resolution)


def test_connection_failure_is_translated_to_unavailable() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    connection.execute.side_effect = OperationalError(
        "SELECT 1",
        {},
        Exception("connection refused"),
    )

    with pytest.raises(
        LedgerUnavailableError,
        match="PostgreSQL ledger is unavailable",
    ):
        ledger.ping()


def test_pool_timeout_is_translated_to_unavailable() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    connection.execute.side_effect = SQLAlchemyTimeoutError("connection pool exhausted")

    with pytest.raises(
        LedgerUnavailableError,
        match="PostgreSQL ledger is unavailable",
    ):
        ledger.ping()


def test_incompatible_database_row_is_translated_to_schema_error(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    _, order, _, _ = _ledger_records(market, forecast, now)

    incompatible_row = order_to_row(order)
    incompatible_row["mode"] = "live_restricted"

    result = MagicMock()
    result.mappings.return_value.one_or_none.return_value = incompatible_row
    connection.execute.return_value = result

    with pytest.raises(
        LedgerSchemaError,
        match="row is incompatible with the domain model",
    ):
        ledger.get_order(order.order_id)


def test_missing_schema_is_translated_to_schema_error() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    connection.execute.side_effect = ProgrammingError(
        "SELECT schema_versions",
        {},
        Exception("relation does not exist"),
    )

    with pytest.raises(
        LedgerSchemaError,
        match="schema is missing or incompatible",
    ):
        ledger.validate_schema()


def test_validate_schema_rejects_incompatible_version() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(
        engine=engine,
        expected_schema_version=1,
    )
    result = MagicMock()
    result.scalar_one_or_none.return_value = 2
    connection.execute.return_value = result

    with pytest.raises(
        LedgerSchemaError,
        match="expected 1, got 2",
    ):
        ledger.validate_schema()


def test_validate_schema_checks_version_and_all_ledger_tables() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)

    version_result = MagicMock()
    version_result.scalar_one_or_none.return_value = 2
    connection.execute.side_effect = [
        version_result,
        MagicMock(),
        MagicMock(),
        MagicMock(),
        MagicMock(),
        MagicMock(),
        MagicMock(),
        MagicMock(),
        MagicMock(),
    ]

    ledger.validate_schema()

    assert connection.execute.call_count == 9
    assert all(call.args[0].is_select for call in connection.execute.call_args_list)


def test_ping_returns_true_for_successful_database_round_trip() -> None:
    engine, connection = _mock_engine()
    ledger = PostgresLedger(engine=engine)
    result = MagicMock()
    result.scalar_one.return_value = 1
    connection.execute.return_value = result

    assert ledger.ping() is True


def test_owned_engine_disposal_is_idempotent_and_blocks_reuse() -> None:
    engine, _ = _mock_engine()

    with patch(
        "alarium.data.postgres.create_engine",
        return_value=engine,
    ):
        ledger = PostgresLedger("postgresql+psycopg://user:password@localhost/alarium")

    ledger.dispose()
    ledger.dispose()

    engine.dispose.assert_called_once_with()

    with pytest.raises(
        LedgerUnavailableError,
        match="engine is disposed",
    ):
        ledger.ping()


def test_constructor_rejects_missing_or_ambiguous_engine_configuration() -> None:
    engine, _ = _mock_engine()

    with pytest.raises(
        ValueError,
        match="database_url is required",
    ):
        PostgresLedger()

    with pytest.raises(
        ValueError,
        match="database_url or engine, not both",
    ):
        PostgresLedger(
            "postgresql+psycopg://user:password@localhost/alarium",
            engine=engine,
        )
