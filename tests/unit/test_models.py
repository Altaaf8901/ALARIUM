from datetime import datetime
from decimal import Decimal

import pytest
from pydantic import ValidationError

from alarium.core.models import Forecast, MarketSnapshot, PriceQuote


def test_forecast_rejects_inverted_interval(forecast: Forecast, now: datetime) -> None:
    with pytest.raises(ValidationError):
        Forecast(
            contract_id=forecast.contract_id,
            outcome_id=forecast.outcome_id,
            as_of=now,
            model_version="bad",
            feature_version="bad",
            trained_through=forecast.trained_through,
            probability_mean=Decimal("0.50"),
            probability_lower=Decimal("0.60"),
            probability_upper=Decimal("0.70"),
            market_probability=Decimal("0.50"),
            uncertainty_score=Decimal("0.10"),
        )


def test_snapshot_rejects_quote_received_after_capture(
    market: MarketSnapshot,
    now: datetime,
) -> None:
    from datetime import timedelta

    future_quote = market.quotes[0].model_copy(
        update={
            "observed_at": now + timedelta(seconds=1),
            "received_at": now + timedelta(seconds=2),
        }
    )
    with pytest.raises(ValidationError):
        MarketSnapshot.model_validate(
            {
                **market.model_dump(),
                "quotes": [future_quote],
                "captured_at": now,
            }
        )


def test_quote_normalizes_currency(quote: PriceQuote) -> None:
    normalized = PriceQuote.model_validate({**quote.model_dump(), "currency": "usd"})
    assert normalized.currency == "USD"
