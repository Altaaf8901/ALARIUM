from __future__ import annotations

from collections.abc import Iterator
from contextlib import AbstractContextManager, contextmanager
from dataclasses import dataclass, field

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
from alarium.data.reporting import CalibrationReadRow, CalibrationReportFilters


@dataclass
class InMemoryLedger:
    """Append-only in-memory ledger for tests and paper demonstrations."""

    snapshots: dict[str, MarketSnapshot] = field(default_factory=dict)
    forecasts: dict[str, Forecast] = field(default_factory=dict)
    resolutions: dict[str, ForecastResolution] = field(default_factory=dict)
    decisions: dict[str, Decision] = field(default_factory=dict)
    orders: dict[str, OrderRequest] = field(default_factory=dict)
    receipts: dict[str, ExecutionReceipt] = field(default_factory=dict)
    settlements: list[Settlement] = field(default_factory=list)

    def append_snapshot(self, snapshot: MarketSnapshot) -> None:
        self._append_unique(
            self.snapshots,
            snapshot.snapshot_id,
            snapshot,
            identifier_name="snapshot_id",
        )

    def get_snapshot(self, snapshot_id: str) -> MarketSnapshot | None:
        return self.snapshots.get(snapshot_id)

    def append_forecast(self, forecast: Forecast) -> None:
        self._append_unique(
            self.forecasts,
            forecast.forecast_id,
            forecast,
            identifier_name="forecast_id",
        )

    def get_forecast(self, forecast_id: str) -> Forecast | None:
        return self.forecasts.get(forecast_id)

    def append_resolution(self, resolution: ForecastResolution) -> None:
        if resolution.resolution_id in self.resolutions:
            raise LedgerConflictError(f"duplicate resolution_id: {resolution.resolution_id}")
        if any(
            existing.forecast_id == resolution.forecast_id for existing in self.resolutions.values()
        ):
            raise LedgerConflictError(f"forecast_id already resolved: {resolution.forecast_id}")
        self.resolutions[resolution.resolution_id] = resolution

    def get_resolution(self, resolution_id: str) -> ForecastResolution | None:
        return self.resolutions.get(resolution_id)

    def append_decision(self, decision: Decision) -> None:
        self._append_unique(
            self.decisions,
            decision.decision_id,
            decision,
            identifier_name="decision_id",
        )

    def get_decision(self, decision_id: str) -> Decision | None:
        return self.decisions.get(decision_id)

    def read_calibration_rows(
        self,
        filters: CalibrationReportFilters | None = None,
    ) -> tuple[CalibrationReadRow, ...]:
        effective_filters = filters or CalibrationReportFilters()
        resolutions_by_forecast = {
            resolution.forecast_id: resolution for resolution in self.resolutions.values()
        }
        rows: list[CalibrationReadRow] = []

        for decision in self.decisions.values():
            forecast = self.forecasts.get(decision.forecast_id)
            snapshot = self.snapshots.get(decision.snapshot_id)
            if forecast is None or snapshot is None:
                continue
            if (
                effective_filters.created_at_from is not None
                and decision.created_at < effective_filters.created_at_from
            ):
                continue
            if (
                effective_filters.created_at_before is not None
                and decision.created_at >= effective_filters.created_at_before
            ):
                continue
            if (
                effective_filters.model_version is not None
                and forecast.model_version != effective_filters.model_version
            ):
                continue
            if effective_filters.domain is not None and snapshot.domain != effective_filters.domain:
                continue
            if (
                effective_filters.market_type is not None
                and snapshot.market_type != effective_filters.market_type
            ):
                continue
            if effective_filters.action is not None and decision.action != effective_filters.action:
                continue

            rows.append(
                CalibrationReadRow(
                    decision=decision,
                    forecast=forecast,
                    resolution=resolutions_by_forecast.get(forecast.forecast_id),
                    domain=snapshot.domain,
                    market_type=snapshot.market_type,
                )
            )

        return tuple(
            sorted(rows, key=lambda row: (row.decision.created_at, row.decision.decision_id))
        )

    def append_order(self, order: OrderRequest) -> None:
        self._append_unique(
            self.orders,
            order.order_id,
            order,
            identifier_name="order_id",
        )

    def get_order(self, order_id: str) -> OrderRequest | None:
        return self.orders.get(order_id)

    def append_receipt(self, receipt: ExecutionReceipt) -> None:
        self._append_unique(
            self.receipts,
            receipt.receipt_id,
            receipt,
            identifier_name="receipt_id",
        )

    def get_receipt(self, receipt_id: str) -> ExecutionReceipt | None:
        return self.receipts.get(receipt_id)

    def append_settlement(self, settlement: Settlement) -> None:
        if self.get_settlement(settlement.settlement_id) is not None:
            raise LedgerConflictError(f"duplicate settlement_id: {settlement.settlement_id}")
        self.settlements.append(settlement)

    def get_settlement(self, settlement_id: str) -> Settlement | None:
        return next(
            (
                settlement
                for settlement in self.settlements
                if settlement.settlement_id == settlement_id
            ),
            None,
        )

    def atomic(self) -> AbstractContextManager[InMemoryLedger]:
        return self._atomic()

    @contextmanager
    def _atomic(self) -> Iterator[InMemoryLedger]:
        staged = self._clone()
        yield staged
        self._replace_with(staged)

    def _clone(self) -> InMemoryLedger:
        return InMemoryLedger(
            snapshots=self.snapshots.copy(),
            forecasts=self.forecasts.copy(),
            resolutions=self.resolutions.copy(),
            decisions=self.decisions.copy(),
            orders=self.orders.copy(),
            receipts=self.receipts.copy(),
            settlements=self.settlements.copy(),
        )

    def _replace_with(self, staged: InMemoryLedger) -> None:
        self.snapshots.clear()
        self.snapshots.update(staged.snapshots)
        self.forecasts.clear()
        self.forecasts.update(staged.forecasts)
        self.resolutions.clear()
        self.resolutions.update(staged.resolutions)
        self.decisions.clear()
        self.decisions.update(staged.decisions)
        self.orders.clear()
        self.orders.update(staged.orders)
        self.receipts.clear()
        self.receipts.update(staged.receipts)
        self.settlements[:] = staged.settlements

    @staticmethod
    def _append_unique[T](
        target: dict[str, T],
        key: str,
        value: T,
        *,
        identifier_name: str,
    ) -> None:
        if key in target:
            raise LedgerConflictError(f"duplicate {identifier_name}: {key}")
        target[key] = value
