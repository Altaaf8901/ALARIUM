from dataclasses import dataclass

from alarium.core.enums import Domain, MarketType
from alarium.forecasting.interfaces import Forecaster


@dataclass(frozen=True, order=True)
class ForecasterKey:
    domain: Domain
    market_type: MarketType
    name: str


class ForecasterRegistry:
    """Explicit registry for specialized forecasters; silent replacement is prohibited."""

    def __init__(self) -> None:
        self._forecasters: dict[ForecasterKey, Forecaster] = {}

    def register(
        self,
        *,
        domain: Domain,
        market_type: MarketType,
        forecaster: Forecaster,
    ) -> ForecasterKey:
        key = ForecasterKey(domain=domain, market_type=market_type, name=forecaster.name)
        if key in self._forecasters:
            raise ValueError(f"forecaster already registered: {key}")
        self._forecasters[key] = forecaster
        return key

    def resolve(self, key: ForecasterKey) -> Forecaster:
        try:
            return self._forecasters[key]
        except KeyError as exc:
            raise KeyError(f"forecaster not registered: {key}") from exc

    def keys(self) -> tuple[ForecasterKey, ...]:
        return tuple(sorted(self._forecasters))
