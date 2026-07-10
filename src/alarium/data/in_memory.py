from dataclasses import dataclass, field

from alarium.core.models import Decision, Forecast, MarketSnapshot, Settlement


@dataclass
class InMemoryLedger:
    """Append-only in-memory ledger for tests and paper demonstrations."""

    snapshots: dict[str, MarketSnapshot] = field(default_factory=dict)
    forecasts: dict[str, Forecast] = field(default_factory=dict)
    decisions: dict[str, Decision] = field(default_factory=dict)
    settlements: list[Settlement] = field(default_factory=list)

    def append_snapshot(self, snapshot: MarketSnapshot) -> None:
        self._append_unique(self.snapshots, snapshot.snapshot_id, snapshot)

    def append_forecast(self, forecast: Forecast) -> None:
        self._append_unique(self.forecasts, forecast.forecast_id, forecast)

    def append_decision(self, decision: Decision) -> None:
        self._append_unique(self.decisions, decision.decision_id, decision)

    def append_settlement(self, settlement: Settlement) -> None:
        if any(item.settlement_id == settlement.settlement_id for item in self.settlements):
            raise ValueError(f"duplicate settlement_id: {settlement.settlement_id}")
        self.settlements.append(settlement)

    @staticmethod
    def _append_unique[T](target: dict[str, T], key: str, value: T) -> None:
        if key in target:
            raise ValueError(f"duplicate append-only key: {key}")
        target[key] = value
