import math


def _validate_probability(value: float) -> None:
    if not 0.0 < value < 1.0:
        raise ValueError("probability must be strictly between zero and one")


def logit(probability: float) -> float:
    _validate_probability(probability)
    return math.log(probability / (1.0 - probability))


def logistic(value: float) -> float:
    if value >= 0:
        exponent = math.exp(-value)
        return 1.0 / (1.0 + exponent)
    exponent = math.exp(value)
    return exponent / (1.0 + exponent)


def market_anchored_probability(market_probability: float, evidence_log_odds: float) -> float:
    """Apply model evidence as a log-odds adjustment to a market prior."""
    return logistic(logit(market_probability) + evidence_log_odds)
