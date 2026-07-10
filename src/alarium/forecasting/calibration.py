from dataclasses import dataclass

from alarium.forecasting.baseline import logistic, logit


@dataclass(frozen=True)
class IdentityCalibrator:
    def calibrate(self, probability: float) -> float:
        if not 0.0 <= probability <= 1.0:
            raise ValueError("probability must be between zero and one")
        return probability


@dataclass(frozen=True)
class LogitCalibrator:
    """A compact Platt-style calibration transform with fixed parameters."""

    slope: float = 1.0
    intercept: float = 0.0
    epsilon: float = 1e-9

    def calibrate(self, probability: float) -> float:
        clipped = min(1.0 - self.epsilon, max(self.epsilon, probability))
        return logistic(self.slope * logit(clipped) + self.intercept)
