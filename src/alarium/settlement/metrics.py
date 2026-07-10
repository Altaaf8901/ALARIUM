import math
from collections.abc import Iterable


def brier_score(probabilities: Iterable[float], outcomes: Iterable[int]) -> float:
    pairs = list(zip(probabilities, outcomes, strict=True))
    if not pairs:
        raise ValueError("at least one forecast is required")
    for probability, outcome in pairs:
        if not 0.0 <= probability <= 1.0:
            raise ValueError("probabilities must be between zero and one")
        if outcome not in {0, 1}:
            raise ValueError("outcomes must be binary")
    return sum((probability - outcome) ** 2 for probability, outcome in pairs) / len(pairs)


def log_loss(
    probabilities: Iterable[float],
    outcomes: Iterable[int],
    *,
    epsilon: float = 1e-15,
) -> float:
    pairs = list(zip(probabilities, outcomes, strict=True))
    if not pairs:
        raise ValueError("at least one forecast is required")
    losses: list[float] = []
    for probability, outcome in pairs:
        if not 0.0 <= probability <= 1.0:
            raise ValueError("probabilities must be between zero and one")
        if outcome not in {0, 1}:
            raise ValueError("outcomes must be binary")
        clipped = min(1.0 - epsilon, max(epsilon, probability))
        losses.append(-(outcome * math.log(clipped) + (1 - outcome) * math.log(1 - clipped)))
    return sum(losses) / len(losses)
