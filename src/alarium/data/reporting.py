from __future__ import annotations

from datetime import datetime
from typing import Protocol

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from alarium.core.enums import DecisionAction, Domain, MarketType
from alarium.core.models import Decision, Forecast, ForecastResolution


class CalibrationReportFilters(BaseModel):
    """Filters for calibration reads over ``Decision.created_at``.

    The lower time boundary is inclusive and the upper time boundary is exclusive.
    """

    model_config = ConfigDict(frozen=True, extra="forbid")

    created_at_from: datetime | None = Field(
        default=None,
        description="Inclusive lower boundary for Decision.created_at.",
    )
    created_at_before: datetime | None = Field(
        default=None,
        description="Exclusive upper boundary for Decision.created_at.",
    )
    model_version: str | None = None
    domain: Domain | None = None
    market_type: MarketType | None = None
    action: DecisionAction | None = None

    @field_validator("created_at_from", "created_at_before")
    @classmethod
    def require_aware_boundary(cls, value: datetime | None) -> datetime | None:
        if value is not None and (value.tzinfo is None or value.utcoffset() is None):
            raise ValueError("date boundaries must be timezone-aware")
        return value

    @field_validator("model_version")
    @classmethod
    def normalize_model_version(cls, value: str | None) -> str | None:
        if value is None:
            return None
        normalized = value.strip()
        if not normalized:
            raise ValueError("model_version must not be blank")
        return normalized

    @model_validator(mode="after")
    def validate_date_range(self) -> CalibrationReportFilters:
        if (
            self.created_at_from is not None
            and self.created_at_before is not None
            and self.created_at_from > self.created_at_before
        ):
            raise ValueError("created_at_from must not be later than created_at_before")
        return self


class CalibrationReadRow(BaseModel):
    """Persisted inputs required by downstream calibration reporting."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    decision: Decision
    forecast: Forecast
    resolution: ForecastResolution | None
    domain: Domain
    market_type: MarketType


class CalibrationReader(Protocol):
    """Read contract for calibration report inputs."""

    def read_calibration_rows(
        self,
        filters: CalibrationReportFilters | None = None,
    ) -> tuple[CalibrationReadRow, ...]: ...
