from collections.abc import Mapping
from datetime import datetime

import pytest

from alarium.core.enums import Domain, MarketType
from alarium.core.models import Forecast, MarketSnapshot
from alarium.forecasting.registry import ForecasterKey, ForecasterRegistry


class StubForecaster:
    name = "stub"
    version = "1"

    def forecast(
        self,
        snapshot: MarketSnapshot,
        outcome_id: str,
        features: Mapping[str, float],
        as_of: datetime,
    ) -> Forecast:
        raise NotImplementedError


def test_registry_requires_explicit_unique_domain_key() -> None:
    registry = ForecasterRegistry()
    forecaster = StubForecaster()
    key = registry.register(
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        forecaster=forecaster,
    )
    assert key == ForecasterKey(Domain.SPORTS, MarketType.BINARY, "stub")
    assert registry.resolve(key) is forecaster
    with pytest.raises(ValueError):
        registry.register(
            domain=Domain.SPORTS,
            market_type=MarketType.BINARY,
            forecaster=forecaster,
        )
