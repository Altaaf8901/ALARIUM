from datetime import UTC, datetime
from decimal import Decimal

from alarium.core.models import PriceQuote
from alarium.strategies.arbitrage import find_complete_set_arbitrage


def _quote(outcome: str, venue: str, odds: str) -> PriceQuote:
    now = datetime(2026, 7, 10, tzinfo=UTC)
    return PriceQuote(
        venue_id=venue,
        outcome_id=outcome,
        decimal_odds=Decimal(odds),
        available_size=Decimal("1000"),
        observed_at=now,
        received_at=now,
    )


def test_detects_complete_set_arbitrage() -> None:
    opportunity = find_complete_set_arbitrage(
        {
            "yes": _quote("yes", "venue-a", "2.10"),
            "no": _quote("no", "venue-b", "2.10"),
        },
        total_stake=Decimal("100"),
    )
    assert opportunity is not None
    assert opportunity.guaranteed_profit == Decimal("5.0000000000000000000000000")
    assert sum((leg.stake for leg in opportunity.legs), start=Decimal("0")) == Decimal("100.00")


def test_rejects_non_arbitrage() -> None:
    opportunity = find_complete_set_arbitrage(
        {
            "yes": _quote("yes", "venue-a", "1.90"),
            "no": _quote("no", "venue-b", "1.90"),
        },
        total_stake=Decimal("100"),
    )
    assert opportunity is None


def test_arbitrage_respects_displayed_liquidity() -> None:
    yes = _quote("yes", "venue-a", "2.10").model_copy(update={"available_size": Decimal("10")})
    no = _quote("no", "venue-b", "2.10")
    opportunity = find_complete_set_arbitrage(
        {"yes": yes, "no": no},
        total_stake=Decimal("100"),
    )
    assert opportunity is not None
    assert opportunity.capacity_limited
    assert next(leg for leg in opportunity.legs if leg.outcome_id == "yes").stake <= Decimal("10")
