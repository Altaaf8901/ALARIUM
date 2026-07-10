from pydantic import AwareDatetime, BaseModel, ConfigDict

from alarium.core.models import Forecast, MarketSnapshot, PortfolioState


class EvaluateValueRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    market: MarketSnapshot
    forecast: Forecast
    portfolio: PortfolioState
    as_of: AwareDatetime
