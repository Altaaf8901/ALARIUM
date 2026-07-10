from dataclasses import dataclass
from decimal import Decimal

from alarium.core.enums import RejectionCode
from alarium.core.models import Forecast, PriceQuote


@dataclass(frozen=True)
class ValueAssessment:
    eligible: bool
    mean_net_ev: Decimal
    conservative_net_ev: Decimal
    net_decimal_odds: Decimal
    reasons: tuple[RejectionCode, ...]


def assess_value(
    forecast: Forecast,
    quote: PriceQuote,
    *,
    min_conservative_edge: Decimal,
) -> ValueAssessment:
    if forecast.outcome_id != quote.outcome_id:
        raise ValueError("forecast and quote outcomes do not match")
    if min_conservative_edge < 0:
        raise ValueError("min_conservative_edge must be non-negative")

    net_odds = quote.net_decimal_odds
    mean_ev = forecast.probability_mean * net_odds - Decimal("1")
    conservative_ev = forecast.probability_lower * net_odds - Decimal("1")
    reasons: list[RejectionCode] = []
    if conservative_ev < min_conservative_edge:
        reasons.append(RejectionCode.EDGE_TOO_SMALL)

    return ValueAssessment(
        eligible=not reasons,
        mean_net_ev=mean_ev,
        conservative_net_ev=conservative_ev,
        net_decimal_odds=net_odds,
        reasons=tuple(reasons),
    )
