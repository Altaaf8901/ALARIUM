from collections.abc import Mapping
from datetime import datetime
from typing import Protocol

from alarium.core.models import Forecast, MarketSnapshot


class Forecaster(Protocol):
    name: str
    version: str

    def forecast(
        self,
        snapshot: MarketSnapshot,
        outcome_id: str,
        features: Mapping[str, float],
        as_of: datetime,
    ) -> Forecast: ...


class ProbabilityCalibrator(Protocol):
    def calibrate(self, probability: float) -> float: ...
