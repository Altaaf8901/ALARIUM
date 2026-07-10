from typing import Protocol

from alarium.core.models import ExecutionReceipt, OrderRequest, PriceQuote


class Executor(Protocol):
    def execute(self, order: OrderRequest, quote: PriceQuote) -> ExecutionReceipt: ...
