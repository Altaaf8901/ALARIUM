from decimal import Decimal

from alarium.core.enums import SettlementResult
from alarium.core.models import ExecutionReceipt, OrderRequest, Settlement


def settle_order(
    order: OrderRequest,
    receipt: ExecutionReceipt,
    result: SettlementResult,
) -> Settlement:
    if receipt.order_id != order.order_id:
        raise ValueError("receipt does not belong to order")
    if receipt.filled_stake <= 0:
        raise ValueError("cannot settle an unfilled order")

    stake = receipt.filled_stake
    odds = receipt.filled_decimal_odds or order.requested_decimal_odds
    if result == SettlementResult.WIN:
        pnl = stake * (odds - Decimal("1"))
    elif result == SettlementResult.LOSS:
        pnl = -stake
    elif result in {SettlementResult.VOID, SettlementResult.PUSH}:
        pnl = Decimal("0")
    else:  # pragma: no cover - defensive for future enum extensions
        raise ValueError(f"unsupported settlement result: {result}")

    return Settlement(
        order_id=order.order_id,
        result=result,
        stake=stake,
        decimal_odds=odds,
        pnl=pnl,
    )
