from datetime import datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from alarium.core.enums import DecisionAction, ExecutionStatus, SettlementResult
from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
    ForecastResolution,
    MarketSnapshot,
    OrderRequest,
    Settlement,
)
from alarium.data.errors import LedgerConflictError
from alarium.data.in_memory import InMemoryLedger
from alarium.data.interfaces import Ledger
from alarium.data.normalize import canonical_label
from alarium.data.validation import validate_point_in_time


def _ledger_records(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> tuple[Decision, OrderRequest, ExecutionReceipt, Settlement]:
    quote = market.quotes[0]
    stake = Decimal("10.00")

    decision = Decision(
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
        order_id=order.order_id,
        status=ExecutionStatus.FILLED,
        filled_stake=stake,
        filled_decimal_odds=quote.decimal_odds,
        executed_at=now,
        message="paper fill",
    )
    settlement = Settlement(
        order_id=order.order_id,
        result=SettlementResult.WIN,
        stake=stake,
        decimal_odds=quote.decimal_odds,
        pnl=stake * (quote.decimal_odds - Decimal("1")),
        settled_at=now,
    )
    return decision, order, receipt, settlement


def test_canonical_label_normalizes_accents_and_punctuation() -> None:
    assert canonical_label("  São-Paulo FC! ") == "sao paulo fc"


def test_point_in_time_validation_detects_future_records(
    market: MarketSnapshot,
    now: datetime,
) -> None:
    violations = validate_point_in_time(market, now - timedelta(seconds=10))
    assert any("snapshot captured" in violation for violation in violations)
    assert any("quote" in violation for violation in violations)


@pytest.mark.parametrize("observed_outcome", [0, 1])
def test_forecast_resolution_accepts_binary_integer_outcomes(
    observed_outcome: int,
    now: datetime,
) -> None:
    resolution = ForecastResolution(
        resolution_id=f"resolution_{observed_outcome}",
        forecast_id="forecast_1",
        observed_outcome=observed_outcome,
        resolved_at=now,
    )

    assert resolution.observed_outcome == observed_outcome


@pytest.mark.parametrize("observed_outcome", [-1, 2, 0.5, True, False])
def test_forecast_resolution_rejects_non_binary_strict_integer_outcomes(
    observed_outcome: object,
    now: datetime,
) -> None:
    with pytest.raises(ValidationError):
        ForecastResolution(
            resolution_id="resolution_invalid",
            forecast_id="forecast_1",
            observed_outcome=observed_outcome,
            resolved_at=now,
        )


def test_forecast_resolution_rejects_timezone_naive_resolved_at() -> None:
    with pytest.raises(ValidationError, match="resolved_at must be timezone-aware"):
        ForecastResolution(
            resolution_id="resolution_naive",
            forecast_id="forecast_1",
            observed_outcome=1,
            resolved_at=datetime(2025, 1, 1),
        )


def test_in_memory_ledger_appends_and_reads_resolution(now: datetime) -> None:
    ledger = InMemoryLedger()
    resolution = ForecastResolution(
        resolution_id="resolution_1",
        forecast_id="forecast_1",
        observed_outcome=1,
        resolved_at=now,
    )

    ledger.append_resolution(resolution)

    assert ledger.get_resolution(resolution.resolution_id) == resolution
    assert ledger.get_resolution("missing_resolution") is None


def test_in_memory_ledger_rejects_duplicate_resolution_id(now: datetime) -> None:
    ledger = InMemoryLedger()
    resolution = ForecastResolution(
        resolution_id="resolution_1",
        forecast_id="forecast_1",
        observed_outcome=1,
        resolved_at=now,
    )
    ledger.append_resolution(resolution)

    with pytest.raises(LedgerConflictError, match="duplicate resolution_id: resolution_1"):
        ledger.append_resolution(resolution)


def test_in_memory_ledger_rejects_second_resolution_for_forecast(now: datetime) -> None:
    ledger = InMemoryLedger()
    ledger.append_resolution(
        ForecastResolution(
            resolution_id="resolution_1",
            forecast_id="forecast_1",
            observed_outcome=1,
            resolved_at=now,
        )
    )

    with pytest.raises(
        LedgerConflictError,
        match="forecast_id already resolved: forecast_1",
    ):
        ledger.append_resolution(
            ForecastResolution(
                resolution_id="resolution_2",
                forecast_id="forecast_1",
                observed_outcome=0,
                resolved_at=now,
            )
        )


def test_in_memory_ledger_atomic_resolution_commit_and_rollback(now: datetime) -> None:
    ledger = InMemoryLedger()
    resolution_store = ledger.resolutions
    committed = ForecastResolution(
        resolution_id="resolution_committed",
        forecast_id="forecast_committed",
        observed_outcome=1,
        resolved_at=now,
    )

    with ledger.atomic() as batch:
        batch.append_resolution(committed)
        assert ledger.get_resolution(committed.resolution_id) is None

    assert ledger.resolutions is resolution_store
    assert ledger.get_resolution(committed.resolution_id) == committed

    rolled_back = ForecastResolution(
        resolution_id="resolution_rolled_back",
        forecast_id="forecast_rolled_back",
        observed_outcome=0,
        resolved_at=now,
    )
    with pytest.raises(RuntimeError, match="abort"), ledger.atomic() as batch:
        batch.append_resolution(rolled_back)
        raise RuntimeError("abort")

    assert ledger.get_resolution(rolled_back.resolution_id) is None


def test_in_memory_ledger_appends_and_reads_every_record_type(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    ledger: Ledger = InMemoryLedger()
    decision, order, receipt, settlement = _ledger_records(market, forecast, now)

    ledger.append_snapshot(market)
    ledger.append_forecast(forecast)
    ledger.append_decision(decision)
    ledger.append_order(order)
    ledger.append_receipt(receipt)
    ledger.append_settlement(settlement)

    assert ledger.get_snapshot(market.snapshot_id) == market
    assert ledger.get_forecast(forecast.forecast_id) == forecast
    assert ledger.get_decision(decision.decision_id) == decision
    assert ledger.get_order(order.order_id) == order
    assert ledger.get_receipt(receipt.receipt_id) == receipt
    assert ledger.get_settlement(settlement.settlement_id) == settlement

    assert ledger.get_snapshot("missing_snapshot") is None
    assert ledger.get_forecast("missing_forecast") is None
    assert ledger.get_decision("missing_decision") is None
    assert ledger.get_order("missing_order") is None
    assert ledger.get_receipt("missing_receipt") is None
    assert ledger.get_settlement("missing_settlement") is None


def test_in_memory_ledger_rejects_duplicate_identifiers(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    ledger: Ledger = InMemoryLedger()
    decision, order, receipt, settlement = _ledger_records(market, forecast, now)

    ledger.append_snapshot(market)
    ledger.append_forecast(forecast)
    ledger.append_decision(decision)
    ledger.append_order(order)
    ledger.append_receipt(receipt)
    ledger.append_settlement(settlement)

    with pytest.raises(LedgerConflictError, match="duplicate snapshot_id"):
        ledger.append_snapshot(market)
    with pytest.raises(LedgerConflictError, match="duplicate forecast_id"):
        ledger.append_forecast(forecast)
    with pytest.raises(LedgerConflictError, match="duplicate decision_id"):
        ledger.append_decision(decision)
    with pytest.raises(LedgerConflictError, match="duplicate order_id"):
        ledger.append_order(order)
    with pytest.raises(LedgerConflictError, match="duplicate receipt_id"):
        ledger.append_receipt(receipt)
    with pytest.raises(LedgerConflictError, match="duplicate settlement_id"):
        ledger.append_settlement(settlement)


def test_in_memory_ledger_commits_successful_atomic_batch(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    ledger = InMemoryLedger()
    decision, order, receipt, settlement = _ledger_records(market, forecast, now)
    snapshot_store = ledger.snapshots
    settlement_store = ledger.settlements

    with ledger.atomic() as batch:
        batch.append_snapshot(market)
        batch.append_forecast(forecast)
        batch.append_decision(decision)
        batch.append_order(order)
        batch.append_receipt(receipt)
        batch.append_settlement(settlement)

        assert batch.get_receipt(receipt.receipt_id) == receipt
        assert ledger.get_snapshot(market.snapshot_id) is None
        assert ledger.get_settlement(settlement.settlement_id) is None

    assert ledger.snapshots is snapshot_store
    assert ledger.settlements is settlement_store
    assert ledger.get_snapshot(market.snapshot_id) == market
    assert ledger.get_forecast(forecast.forecast_id) == forecast
    assert ledger.get_decision(decision.decision_id) == decision
    assert ledger.get_order(order.order_id) == order
    assert ledger.get_receipt(receipt.receipt_id) == receipt
    assert ledger.get_settlement(settlement.settlement_id) == settlement


def test_in_memory_ledger_rolls_back_entire_failed_atomic_batch(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    ledger: Ledger = InMemoryLedger()
    decision, order, receipt, settlement = _ledger_records(market, forecast, now)
    ledger.append_snapshot(market)

    with (
        pytest.raises(LedgerConflictError, match="duplicate snapshot_id"),
        ledger.atomic() as batch,
    ):
        batch.append_forecast(forecast)
        batch.append_decision(decision)
        batch.append_order(order)
        batch.append_receipt(receipt)
        batch.append_settlement(settlement)
        batch.append_snapshot(market)

    assert ledger.get_snapshot(market.snapshot_id) == market
    assert ledger.get_forecast(forecast.forecast_id) is None
    assert ledger.get_decision(decision.decision_id) is None
    assert ledger.get_order(order.order_id) is None
    assert ledger.get_receipt(receipt.receipt_id) is None
    assert ledger.get_settlement(settlement.settlement_id) is None
