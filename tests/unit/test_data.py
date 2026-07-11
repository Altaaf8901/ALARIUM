from datetime import datetime, timedelta
from decimal import Decimal

import pytest

from alarium.core.enums import DecisionAction, ExecutionStatus, SettlementResult
from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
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
