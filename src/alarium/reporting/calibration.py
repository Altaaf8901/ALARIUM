from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from alarium.core.enums import RejectionCode


class CalibrationBucket(BaseModel):
    """One explicitly bounded interval in a ten-bucket calibration table."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    bucket_index: int = Field(ge=0, le=9)
    lower_bound: Decimal = Field(ge=Decimal("0"), le=Decimal("1"))
    upper_bound: Decimal = Field(ge=Decimal("0"), le=Decimal("1"))
    includes_upper_bound: bool
    count: int = Field(ge=0)
    mean_probability: Decimal | None = Field(default=None, ge=Decimal("0"), le=Decimal("1"))
    observed_positive_rate: Decimal | None = Field(
        default=None,
        ge=Decimal("0"),
        le=Decimal("1"),
    )
    absolute_calibration_gap: Decimal | None = Field(
        default=None,
        ge=Decimal("0"),
        le=Decimal("1"),
    )

    @model_validator(mode="after")
    def validate_bounds(self) -> CalibrationBucket:
        if self.lower_bound >= self.upper_bound:
            raise ValueError("lower_bound must be less than upper_bound")
        return self


class RejectionReasonFrequency(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    reason: RejectionCode
    count: int = Field(ge=0)


class AccuracyCoveragePoint(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    sample_count: int = Field(gt=0)
    coverage: Decimal = Field(ge=Decimal("0"), le=Decimal("1"))
    accuracy: Decimal = Field(ge=Decimal("0"), le=Decimal("1"))


class CalibrationReport(BaseModel):
    """Deterministic typed output of a future calibration calculation."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    total_rows: int = Field(ge=0)
    total_decisions: int = Field(ge=0)
    bet_count: int = Field(ge=0)
    no_bet_count: int = Field(ge=0)
    decision_coverage: Decimal | None = Field(default=None, ge=Decimal("0"), le=Decimal("1"))
    settled_count: int = Field(ge=0)
    unresolved_count: int = Field(ge=0)
    correct_count: int = Field(ge=0)
    incorrect_count: int = Field(ge=0)
    accuracy: Decimal | None = Field(default=None, ge=Decimal("0"), le=Decimal("1"))
    brier_score: Decimal | None = Field(default=None, ge=Decimal("0"), le=Decimal("1"))
    binary_log_loss: Decimal | None = Field(default=None, ge=Decimal("0"))
    mean_forecast_probability: Decimal | None = Field(
        default=None,
        ge=Decimal("0"),
        le=Decimal("1"),
    )
    observed_positive_rate: Decimal | None = Field(
        default=None,
        ge=Decimal("0"),
        le=Decimal("1"),
    )
    expected_calibration_error: Decimal | None = Field(
        default=None,
        ge=Decimal("0"),
        le=Decimal("1"),
    )
    calibration_buckets: tuple[CalibrationBucket, ...] = Field(min_length=10, max_length=10)
    rejection_reason_frequencies: tuple[RejectionReasonFrequency, ...]
    accuracy_coverage_curve: tuple[AccuracyCoveragePoint, ...]

    @model_validator(mode="after")
    def validate_calibration_buckets(self) -> CalibrationReport:
        for index, bucket in enumerate(self.calibration_buckets):
            expected_lower = Decimal(index) / Decimal("10")
            expected_upper = Decimal(index + 1) / Decimal("10")
            if bucket.bucket_index != index:
                raise ValueError("bucket indexes must be exactly 0 through 9 in ascending order")
            if bucket.lower_bound != expected_lower or bucket.upper_bound != expected_upper:
                raise ValueError("bucket intervals must match the fixed calibration intervals")
            if bucket.includes_upper_bound is not (index == 9):
                raise ValueError("only the final bucket may include its upper bound")
        return self
