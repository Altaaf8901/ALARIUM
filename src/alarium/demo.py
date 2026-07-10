from datetime import UTC, datetime, timedelta
from decimal import Decimal

from alarium.config import AppSettings
from alarium.core.enums import Domain, MarketType
from alarium.core.models import Forecast, MarketSnapshot, PortfolioState, PriceQuote
from alarium.markets.rules import rules_hash
from alarium.services.decision_service import DecisionService
from alarium.services.pipeline import PaperTradingPipeline, PipelineResult


def run_demo(settings: AppSettings) -> PipelineResult:
    now = datetime.now(UTC)
    quote = PriceQuote(
        venue_id="synthetic-paper-venue",
        outcome_id="home",
        decimal_odds=Decimal("2.05"),
        available_size=Decimal("500.00"),
        commission_rate=Decimal("0"),
        observed_at=now - timedelta(seconds=2),
        received_at=now - timedelta(seconds=1),
    )
    market = MarketSnapshot(
        event_id="evt_demo",
        contract_id="ctr_demo",
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        outcome_ids=("home", "away"),
        event_start_at=now + timedelta(hours=4),
        captured_at=now,
        jurisdiction="research-only",
        settlement_rules_hash=rules_hash("Synthetic binary market; home wins or away wins."),
        source_quality=Decimal("0.99"),
        quotes=(quote,),
    )
    forecast = Forecast(
        contract_id=market.contract_id,
        outcome_id="home",
        as_of=now,
        model_version="demo-market-residual@0.1.0",
        feature_version="demo-features@0.1.0",
        trained_through=now - timedelta(days=1),
        probability_mean=Decimal("0.58"),
        probability_lower=Decimal("0.55"),
        probability_upper=Decimal("0.61"),
        market_probability=Decimal("0.4878"),
        uncertainty_score=Decimal("0.10"),
        explanation_codes=("SYNTHETIC_DEMO",),
    )
    portfolio = PortfolioState(
        bankroll=settings.risk.reference_bankroll,
        opening_bankroll=settings.risk.reference_bankroll,
    )
    pipeline = PaperTradingPipeline(DecisionService(settings))
    return pipeline.run(
        market=market,
        forecast=forecast,
        portfolio=portfolio,
        as_of=now,
    )
