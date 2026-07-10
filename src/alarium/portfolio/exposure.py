from collections.abc import Mapping
from decimal import Decimal


def remaining_event_capacity(
    *,
    bankroll: Decimal,
    max_event_fraction: Decimal,
    current_event_exposure: Decimal,
) -> Decimal:
    if bankroll <= 0:
        raise ValueError("bankroll must be positive")
    if not Decimal("0") <= max_event_fraction <= Decimal("1"):
        raise ValueError("max_event_fraction must be between zero and one")
    if current_event_exposure < 0:
        raise ValueError("current_event_exposure must be non-negative")
    return max(
        Decimal("0"),
        bankroll * max_event_fraction - current_event_exposure,
    )


def total_exposure(exposure_by_factor: Mapping[str, Decimal]) -> Decimal:
    if any(value < 0 for value in exposure_by_factor.values()):
        raise ValueError("exposures must be non-negative")
    return sum(exposure_by_factor.values(), start=Decimal("0"))
