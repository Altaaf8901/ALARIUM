from collections.abc import Mapping
from decimal import Decimal


def implied_probability(decimal_odds: Decimal) -> Decimal:
    if decimal_odds <= 1:
        raise ValueError("decimal_odds must exceed one")
    return Decimal("1") / decimal_odds


def remove_vig_proportional(odds_by_outcome: Mapping[str, Decimal]) -> dict[str, Decimal]:
    """Normalize implied probabilities so a complete outcome set sums to one."""
    if len(odds_by_outcome) < 2:
        raise ValueError("at least two outcomes are required")
    implied = {outcome: implied_probability(odds) for outcome, odds in odds_by_outcome.items()}
    total = sum(implied.values(), start=Decimal("0"))
    if total <= 0:
        raise ValueError("invalid implied-probability total")
    return {outcome: probability / total for outcome, probability in implied.items()}


def overround(odds_by_outcome: Mapping[str, Decimal]) -> Decimal:
    if len(odds_by_outcome) < 2:
        raise ValueError("at least two outcomes are required")
    total = sum(
        (implied_probability(odds) for odds in odds_by_outcome.values()),
        start=Decimal("0"),
    )
    return total - Decimal("1")
