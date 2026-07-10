from dataclasses import dataclass
from decimal import Decimal

from alarium.core.enums import RejectionCode
from alarium.core.models import Forecast


@dataclass(frozen=True)
class AbstentionAssessment:
    abstain: bool
    reasons: tuple[RejectionCode, ...]


def assess_abstention(
    forecast: Forecast,
    *,
    max_uncertainty_score: Decimal,
) -> AbstentionAssessment:
    reasons: list[RejectionCode] = []
    if forecast.uncertainty_score > max_uncertainty_score:
        reasons.append(RejectionCode.HIGH_UNCERTAINTY)
    return AbstentionAssessment(abstain=bool(reasons), reasons=tuple(reasons))
