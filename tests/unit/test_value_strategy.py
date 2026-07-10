from datetime import datetime
from decimal import Decimal

from alarium.core.enums import RejectionCode
from alarium.core.models import Forecast, PriceQuote
from alarium.strategies.value import assess_value


def test_value_assessment_accepts_positive_lower_bound(
    forecast: Forecast,
    quote: PriceQuote,
) -> None:
    assessment = assess_value(
        forecast,
        quote,
        min_conservative_edge=Decimal("0.01"),
    )
    assert assessment.eligible
    assert assessment.conservative_net_ev == Decimal("0.1275")


def test_value_assessment_rejects_small_edge(
    forecast: Forecast,
    quote: PriceQuote,
    now: datetime,
) -> None:
    weak = forecast.model_copy(
        update={
            "probability_mean": Decimal("0.50"),
            "probability_lower": Decimal("0.48"),
            "probability_upper": Decimal("0.52"),
            "as_of": now,
        }
    )
    assessment = assess_value(
        weak,
        quote,
        min_conservative_edge=Decimal("0.01"),
    )
    assert not assessment.eligible
    assert RejectionCode.EDGE_TOO_SMALL in assessment.reasons
