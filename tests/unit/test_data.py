from datetime import datetime, timedelta

import pytest

from alarium.core.models import Forecast, MarketSnapshot
from alarium.data.in_memory import InMemoryLedger
from alarium.data.normalize import canonical_label
from alarium.data.validation import validate_point_in_time


def test_canonical_label_normalizes_accents_and_punctuation() -> None:
    assert canonical_label("  São-Paulo FC! ") == "sao paulo fc"


def test_point_in_time_validation_detects_future_records(
    market: MarketSnapshot,
    now: datetime,
) -> None:
    violations = validate_point_in_time(market, now - timedelta(seconds=10))
    assert any("snapshot captured" in violation for violation in violations)
    assert any("quote" in violation for violation in violations)


def test_in_memory_ledger_is_append_only(
    market: MarketSnapshot,
    forecast: Forecast,
) -> None:
    ledger = InMemoryLedger()
    ledger.append_snapshot(market)
    ledger.append_forecast(forecast)
    assert ledger.snapshots[market.snapshot_id] == market
    assert ledger.forecasts[forecast.forecast_id] == forecast
    with pytest.raises(ValueError):
        ledger.append_snapshot(market)
