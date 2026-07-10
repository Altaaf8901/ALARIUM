from decimal import Decimal

from alarium.core.enums import ExecutionStatus
from alarium.core.models import ExecutionReceipt, OrderRequest, PriceQuote


class PaperExecutor:
    """Deterministic fill simulator with optional adverse slippage."""

    def __init__(self, *, slippage_bps: Decimal = Decimal("0")) -> None:
        if not Decimal("0") <= slippage_bps < Decimal("10000"):
            raise ValueError("slippage_bps must be between zero and 10000")
        self.slippage_bps = slippage_bps

    def execute(self, order: OrderRequest, quote: PriceQuote) -> ExecutionReceipt:
        if (
            order.quote_id != quote.quote_id
            or order.venue_id != quote.venue_id
            or order.outcome_id != quote.outcome_id
        ):
            return ExecutionReceipt(
                order_id=order.order_id,
                status=ExecutionStatus.REJECTED,
                filled_stake=Decimal("0"),
                message="order and quote do not match",
            )

        filled_stake = min(order.requested_stake, quote.available_size)
        if filled_stake <= 0:
            return ExecutionReceipt(
                order_id=order.order_id,
                status=ExecutionStatus.REJECTED,
                filled_stake=Decimal("0"),
                message="no displayed liquidity",
            )

        multiplier = Decimal("1") - self.slippage_bps / Decimal("10000")
        filled_odds = Decimal("1") + (order.requested_decimal_odds - Decimal("1")) * multiplier
        status = (
            ExecutionStatus.FILLED
            if filled_stake == order.requested_stake
            else ExecutionStatus.PARTIALLY_FILLED
        )
        return ExecutionReceipt(
            order_id=order.order_id,
            status=status,
            filled_stake=filled_stake,
            filled_decimal_odds=filled_odds,
            message="paper fill",
        )
