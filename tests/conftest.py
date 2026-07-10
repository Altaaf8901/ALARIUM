from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

from alarium.config import AppSettings
from alarium.core.enums import Domain, MarketType
from alarium.core.models import Forecast, MarketSnapshot, PortfolioState, PriceQuote
from alarium.markets.rules import rules_hash


@pytest.fixture
def now() -> datetime:
    return datetime(2026, 7, 10, 12, 0, tzinfo=UTC)


@pytest.fixture
def settings() -> AppSettings:
    return AppSettings()


@pytest.fixture
def quote(now: datetime) -> PriceQuote:
    return PriceQuote(
        venue_id="paper-venue",
        outcome_id="yes",
        decimal_odds=Decimal("2.05"),
        available_size=Decimal("500"),
        observed_at=now - timedelta(seconds=2),
        received_at=now - timedelta(seconds=1),
    )


@pytest.fixture
def market(now: datetime, quote: PriceQuote) -> MarketSnapshot:
    return MarketSnapshot(
        event_id="evt_1",
        contract_id="ctr_1",
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        outcome_ids=("yes", "no"),
        event_start_at=now + timedelta(hours=2),
        captured_at=now,
        jurisdiction="research-only",
        settlement_rules_hash=rules_hash("yes or no synthetic settlement"),
        source_quality=Decimal("0.99"),
        quotes=(quote,),
    )


@pytest.fixture
def forecast(now: datetime) -> Forecast:
    return Forecast(
        contract_id="ctr_1",
        outcome_id="yes",
        as_of=now,
        model_version="test-model@1",
        feature_version="test-features@1",
        trained_through=now - timedelta(days=1),
        probability_mean=Decimal("0.58"),
        probability_lower=Decimal("0.55"),
        probability_upper=Decimal("0.61"),
        market_probability=Decimal("0.4878"),
        uncertainty_score=Decimal("0.10"),
    )


@pytest.fixture
def portfolio() -> PortfolioState:
    return PortfolioState(
        bankroll=Decimal("10000"),
        opening_bankroll=Decimal("10000"),
    )
