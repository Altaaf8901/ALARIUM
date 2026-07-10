from typing import Protocol

from alarium.core.models import Decision, Forecast, MarketSnapshot, Settlement


class MarketSnapshotRepository(Protocol):
    def append(self, snapshot: MarketSnapshot) -> None: ...

    def get(self, snapshot_id: str) -> MarketSnapshot | None: ...


class ForecastRepository(Protocol):
    def append(self, forecast: Forecast) -> None: ...

    def get(self, forecast_id: str) -> Forecast | None: ...


class DecisionRepository(Protocol):
    def append(self, decision: Decision) -> None: ...

    def get(self, decision_id: str) -> Decision | None: ...


class SettlementRepository(Protocol):
    def append(self, settlement: Settlement) -> None: ...
