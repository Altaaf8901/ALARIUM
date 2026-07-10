from decimal import Decimal

from alarium.core.decimal_utils import clamp


def full_kelly_fraction(probability: Decimal, decimal_odds: Decimal) -> Decimal:
    if not Decimal("0") <= probability <= Decimal("1"):
        raise ValueError("probability must be between zero and one")
    if decimal_odds <= Decimal("1"):
        raise ValueError("decimal_odds must exceed one")
    fraction = (probability * decimal_odds - Decimal("1")) / (decimal_odds - Decimal("1"))
    return clamp(fraction, Decimal("0"), Decimal("1"))


def fractional_kelly(
    probability: Decimal,
    decimal_odds: Decimal,
    multiplier: Decimal,
) -> Decimal:
    if not Decimal("0") <= multiplier <= Decimal("1"):
        raise ValueError("multiplier must be between zero and one")
    return full_kelly_fraction(probability, decimal_odds) * multiplier
