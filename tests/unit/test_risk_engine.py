from datetime import datetime
from decimal import Decimal

from alarium.config import AppSettings
from alarium.core.enums import RejectionCode
from alarium.core.models import Forecast, PortfolioState, PriceQuote
from alarium.portfolio.risk_engine import RiskEngine


def test_risk_engine_applies_position_cap(
    settings: AppSettings,
    forecast: Forecast,
    quote: PriceQuote,
    portfolio: PortfolioState,
) -> None:
    result = RiskEngine(settings.risk).recommend(
        event_id="evt_1",
        forecast=forecast,
        quote=quote,
        portfolio=portfolio,
    )
    assert result.approved
    assert result.proposed_stake > Decimal("25")
    assert result.approved_stake == Decimal("25.00")


def test_risk_engine_kill_switch_has_veto(
    settings: AppSettings,
    forecast: Forecast,
    quote: PriceQuote,
    portfolio: PortfolioState,
) -> None:
    stopped = portfolio.model_copy(update={"kill_switch_active": True})
    result = RiskEngine(settings.risk).recommend(
        event_id="evt_1",
        forecast=forecast,
        quote=quote,
        portfolio=stopped,
    )
    assert not result.approved
    assert result.approved_stake == 0
    assert RejectionCode.KILL_SWITCH_ACTIVE in result.reasons


def test_risk_engine_blocks_exhausted_event_capacity(
    settings: AppSettings,
    forecast: Forecast,
    quote: PriceQuote,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    del now
    exhausted = portfolio.model_copy(update={"event_exposure": {"evt_1": Decimal("100")}})
    result = RiskEngine(settings.risk).recommend(
        event_id="evt_1",
        forecast=forecast,
        quote=quote,
        portfolio=exhausted,
    )
    assert not result.approved
    assert RejectionCode.EVENT_EXPOSURE_LIMIT in result.reasons
