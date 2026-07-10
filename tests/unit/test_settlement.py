from datetime import datetime
from decimal import Decimal

from alarium.core.enums import ExecutionStatus, SettlementResult
from alarium.core.models import ExecutionReceipt, OrderRequest, PriceQuote
from alarium.settlement.reconcile import settle_order


def _order(quote: PriceQuote, now: datetime) -> OrderRequest:
    return OrderRequest(
        decision_id="decision_1",
        event_id="event_1",
        contract_id="contract_1",
        outcome_id=quote.outcome_id,
        quote_id=quote.quote_id,
        venue_id=quote.venue_id,
        requested_stake=Decimal("10"),
        requested_decimal_odds=Decimal("2.00"),
        submitted_at=now,
    )


def test_settle_winning_order(quote: PriceQuote, now: datetime) -> None:
    order = _order(quote, now)
    receipt = ExecutionReceipt(
        order_id=order.order_id,
        status=ExecutionStatus.FILLED,
        filled_stake=Decimal("10"),
        filled_decimal_odds=Decimal("2.00"),
        executed_at=now,
    )
    settlement = settle_order(order, receipt, SettlementResult.WIN)
    assert settlement.pnl == Decimal("10.00")


def test_settle_losing_order(quote: PriceQuote, now: datetime) -> None:
    order = _order(quote, now)
    receipt = ExecutionReceipt(
        order_id=order.order_id,
        status=ExecutionStatus.FILLED,
        filled_stake=Decimal("10"),
        filled_decimal_odds=Decimal("2.00"),
        executed_at=now,
    )
    settlement = settle_order(order, receipt, SettlementResult.LOSS)
    assert settlement.pnl == Decimal("-10")
