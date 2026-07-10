from decimal import ROUND_DOWN, Decimal

CURRENCY_QUANTUM = Decimal("0.01")
PROBABILITY_QUANTUM = Decimal("0.000001")


def floor_currency(value: Decimal, quantum: Decimal = CURRENCY_QUANTUM) -> Decimal:
    """Round a non-negative monetary value down to the specified unit."""
    if value < 0:
        raise ValueError("value must be non-negative")
    if quantum <= 0:
        raise ValueError("quantum must be positive")
    return value.quantize(quantum, rounding=ROUND_DOWN)


def clamp(value: Decimal, lower: Decimal, upper: Decimal) -> Decimal:
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return max(lower, min(value, upper))
