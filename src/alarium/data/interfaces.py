from __future__ import annotations

from contextlib import AbstractContextManager
from typing import Protocol

from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
    ForecastResolution,
    MarketSnapshot,
    OrderRequest,
    Settlement,
)


class Ledger(Protocol):
    """Append-only persistence contract for reconstructable ALARIUM records.

    Price quotes are persisted as part of their containing market snapshot.
    An atomic context exposes an isolated staged ledger and publishes all
    staged appends only after the context exits successfully.
    """

    def append_snapshot(self, snapshot: MarketSnapshot) -> None: ...

    def get_snapshot(self, snapshot_id: str) -> MarketSnapshot | None: ...

    def append_forecast(self, forecast: Forecast) -> None: ...

    def get_forecast(self, forecast_id: str) -> Forecast | None: ...

    def append_resolution(self, resolution: ForecastResolution) -> None: ...

    def get_resolution(
        self,
        resolution_id: str,
    ) -> ForecastResolution | None: ...

    def append_decision(self, decision: Decision) -> None: ...

    def get_decision(self, decision_id: str) -> Decision | None: ...

    def append_order(self, order: OrderRequest) -> None: ...

    def get_order(self, order_id: str) -> OrderRequest | None: ...

    def append_receipt(self, receipt: ExecutionReceipt) -> None: ...

    def get_receipt(self, receipt_id: str) -> ExecutionReceipt | None: ...

    def append_settlement(self, settlement: Settlement) -> None: ...

    def get_settlement(self, settlement_id: str) -> Settlement | None: ...

    def atomic(self) -> AbstractContextManager[Ledger]:
        """Return an isolated all-or-nothing append context."""
        ...
