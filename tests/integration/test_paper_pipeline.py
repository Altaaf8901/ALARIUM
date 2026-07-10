from datetime import datetime

from alarium.config import AppSettings
from alarium.core.enums import DecisionAction, ExecutionStatus
from alarium.core.models import Forecast, MarketSnapshot, PortfolioState
from alarium.services.decision_service import DecisionService
from alarium.services.pipeline import PaperTradingPipeline


def test_positive_signal_reaches_paper_fill(
    settings: AppSettings,
    market: MarketSnapshot,
    forecast: Forecast,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    pipeline = PaperTradingPipeline(DecisionService(settings))
    result = pipeline.run(
        market=market,
        forecast=forecast,
        portfolio=portfolio,
        as_of=now,
    )
    assert result.decision.action == DecisionAction.BET
    assert result.decision.approved_stake > 0
    assert result.order is not None
    assert result.receipt is not None
    assert result.receipt.status == ExecutionStatus.FILLED


def test_pipeline_skips_stale_better_quote_for_fresh_executable_quote(
    settings: AppSettings,
    market: MarketSnapshot,
    forecast: Forecast,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    from datetime import timedelta
    from decimal import Decimal

    stale_better = market.quotes[0].model_copy(
        update={
            "quote_id": "quote_stale_better",
            "venue_id": "stale-venue",
            "decimal_odds": Decimal("2.20"),
            "received_at": now - timedelta(minutes=5),
            "observed_at": now - timedelta(minutes=5, seconds=1),
        }
    )
    mixed_market = market.model_copy(update={"quotes": (stale_better, *market.quotes)})
    result = PaperTradingPipeline(DecisionService(settings)).run(
        market=mixed_market,
        forecast=forecast,
        portfolio=portfolio,
        as_of=now,
    )
    assert result.decision.action == DecisionAction.BET
    assert result.decision.venue_id == "paper-venue"
    assert result.receipt is not None
    assert result.receipt.status == ExecutionStatus.FILLED


def test_stale_forecast_is_no_bet(
    settings: AppSettings,
    market: MarketSnapshot,
    forecast: Forecast,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    from datetime import timedelta

    from alarium.core.enums import RejectionCode

    stale_forecast = forecast.model_copy(update={"as_of": now - timedelta(hours=1)})
    result = PaperTradingPipeline(DecisionService(settings)).run(
        market=market,
        forecast=stale_forecast,
        portfolio=portfolio,
        as_of=now,
    )
    assert result.decision.action == DecisionAction.NO_BET
    assert RejectionCode.FORECAST_STALE in result.decision.rejection_reasons
    assert result.order is None
