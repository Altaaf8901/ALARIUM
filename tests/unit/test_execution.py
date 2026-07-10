from datetime import datetime
from decimal import Decimal

from alarium.core.enums import ExecutionStatus
from alarium.core.models import OrderRequest, PriceQuote
from alarium.execution.paper import PaperExecutor


def _order(quote: PriceQuote, now: datetime, stake: str = "10") -> OrderRequest:
    return OrderRequest(
        decision_id="decision_1",
        event_id="event_1",
        contract_id="contract_1",
        outcome_id=quote.outcome_id,
        quote_id=quote.quote_id,
        venue_id=quote.venue_id,
        requested_stake=Decimal(stake),
        requested_decimal_odds=quote.decimal_odds,
        submitted_at=now,
    )


def test_paper_executor_partial_fill(quote: PriceQuote, now: datetime) -> None:
    thin_quote = quote.model_copy(update={"available_size": Decimal("5")})
    receipt = PaperExecutor().execute(_order(thin_quote, now), thin_quote)
    assert receipt.status == ExecutionStatus.PARTIALLY_FILLED
    assert receipt.filled_stake == Decimal("5")


def test_paper_executor_rejects_quote_mismatch(quote: PriceQuote, now: datetime) -> None:
    order = _order(quote, now).model_copy(update={"quote_id": "wrong_quote"})
    receipt = PaperExecutor().execute(order, quote)
    assert receipt.status == ExecutionStatus.REJECTED
    assert receipt.filled_stake == 0


def test_paper_executor_models_adverse_slippage(quote: PriceQuote, now: datetime) -> None:
    receipt = PaperExecutor(slippage_bps=Decimal("100")).execute(_order(quote, now), quote)
    assert receipt.status == ExecutionStatus.FILLED
    assert receipt.filled_decimal_odds is not None
    assert receipt.filled_decimal_odds < quote.decimal_odds
