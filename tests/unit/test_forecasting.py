from decimal import Decimal

import pytest

from alarium.forecasting.baseline import market_anchored_probability
from alarium.forecasting.calibration import IdentityCalibrator, LogitCalibrator
from alarium.forecasting.uncertainty import conservative_probability, interval_width


def test_market_anchored_probability_preserves_zero_evidence() -> None:
    assert market_anchored_probability(0.5, 0.0) == pytest.approx(0.5)
    assert market_anchored_probability(0.5, 0.4) > 0.5


def test_market_anchored_probability_rejects_endpoint_prior() -> None:
    with pytest.raises(ValueError):
        market_anchored_probability(1.0, 0.0)


def test_calibrators_return_probabilities() -> None:
    assert IdentityCalibrator().calibrate(0.4) == 0.4
    assert 0.0 < LogitCalibrator(slope=0.8, intercept=0.1).calibrate(0.4) < 1.0
    with pytest.raises(ValueError):
        IdentityCalibrator().calibrate(1.1)


def test_uncertainty_helpers() -> None:
    assert conservative_probability(Decimal("0.60"), Decimal("0.08")) == Decimal("0.52")
    assert interval_width(Decimal("0.45"), Decimal("0.65")) == Decimal("0.20")
