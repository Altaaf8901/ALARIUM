from decimal import Decimal

from alarium.core.decimal_utils import clamp


def conservative_probability(
    mean: Decimal,
    uncertainty_penalty: Decimal,
    *,
    floor: Decimal = Decimal("0"),
    ceiling: Decimal = Decimal("1"),
) -> Decimal:
    """Simple lower-bound helper for deterministic baselines and tests."""
    if uncertainty_penalty < 0:
        raise ValueError("uncertainty_penalty must be non-negative")
    return clamp(mean - uncertainty_penalty, floor, ceiling)


def interval_width(lower: Decimal, upper: Decimal) -> Decimal:
    if not Decimal("0") <= lower <= upper <= Decimal("1"):
        raise ValueError("invalid probability interval")
    return upper - lower
