from datetime import datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from alarium.core.enums import DecisionAction, Domain, MarketType
from alarium.core.models import Decision, Forecast, ForecastResolution
from alarium.data.reporting import CalibrationReadRow, CalibrationReportFilters


def make_decision(forecast: Forecast, created_at: datetime) -> Decision:
    return Decision(
        snapshot_id="snapshot_1",
        forecast_id=forecast.forecast_id,
        event_id="event_1",
        contract_id=forecast.contract_id,
        outcome_id=forecast.outcome_id,
        created_at=created_at,
        action=DecisionAction.NO_BET,
    )


def test_empty_filters_have_default_values() -> None:
    filters = CalibrationReportFilters()

    assert filters.created_at_from is None
    assert filters.created_at_before is None
    assert filters.model_version is None
    assert filters.domain is None
    assert filters.market_type is None
    assert filters.action is None


def test_filters_store_every_typed_field(now: datetime) -> None:
    created_at_from = now - timedelta(days=7)
    filters = CalibrationReportFilters(
        created_at_from=created_at_from,
        created_at_before=now,
        model_version="model@1",
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        action=DecisionAction.NO_BET,
    )

    assert filters.created_at_from == created_at_from
    assert filters.created_at_before == now
    assert filters.model_version == "model@1"
    assert filters.domain is Domain.SPORTS
    assert filters.market_type is MarketType.BINARY
    assert filters.action is DecisionAction.NO_BET


def test_date_boundaries_preserve_inclusive_and_exclusive_fields(now: datetime) -> None:
    lower = now - timedelta(hours=1)

    filters = CalibrationReportFilters(created_at_from=lower, created_at_before=now)

    assert filters.created_at_from == lower
    assert filters.created_at_before == now


@pytest.mark.parametrize("field_name", ["created_at_from", "created_at_before"])
def test_filters_reject_timezone_naive_boundaries(field_name: str) -> None:
    with pytest.raises(ValidationError, match="timezone-aware"):
        CalibrationReportFilters(**{field_name: datetime(2026, 7, 10, 12, 0)})


def test_filters_reject_start_later_than_upper_boundary(now: datetime) -> None:
    with pytest.raises(ValidationError, match="must not be later"):
        CalibrationReportFilters(
            created_at_from=now + timedelta(microseconds=1),
            created_at_before=now,
        )


def test_filters_accept_equal_date_boundaries(now: datetime) -> None:
    filters = CalibrationReportFilters(created_at_from=now, created_at_before=now)

    assert filters.created_at_from == filters.created_at_before


@pytest.mark.parametrize("model_version", ["", "   ", "\t\n"])
def test_filters_reject_blank_model_version(model_version: str) -> None:
    with pytest.raises(ValidationError, match="must not be blank"):
        CalibrationReportFilters(model_version=model_version)


def test_filters_strip_model_version() -> None:
    filters = CalibrationReportFilters(model_version="  model@1 \n")

    assert filters.model_version == "model@1"


def test_construct_resolved_calibration_read_row(now: datetime, forecast: Forecast) -> None:
    decision = make_decision(forecast, now)
    resolution = ForecastResolution(
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=now + timedelta(hours=1),
    )

    row = CalibrationReadRow(
        decision=decision,
        forecast=forecast,
        resolution=resolution,
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
    )

    assert row.decision == decision
    assert row.forecast == forecast
    assert row.resolution == resolution
    assert row.domain is Domain.SPORTS
    assert row.market_type is MarketType.BINARY


def test_construct_unresolved_calibration_read_row(now: datetime, forecast: Forecast) -> None:
    row = CalibrationReadRow(
        decision=make_decision(forecast, now),
        forecast=forecast,
        resolution=None,
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
    )

    assert row.resolution is None


def test_calibration_report_filters_are_immutable() -> None:
    filters = CalibrationReportFilters()
    field_name = "model_version"

    with pytest.raises(ValidationError, match="frozen"):
        setattr(filters, field_name, "model@2")


def test_calibration_read_rows_are_immutable(now: datetime, forecast: Forecast) -> None:
    row = CalibrationReadRow(
        decision=make_decision(forecast, now),
        forecast=forecast,
        resolution=None,
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
    )
    field_name = "domain"

    with pytest.raises(ValidationError, match="frozen"):
        setattr(row, field_name, Domain.POLITICS)


def test_reporting_models_reject_unexpected_extra_fields(
    now: datetime,
    forecast: Forecast,
) -> None:
    with pytest.raises(ValidationError, match="Extra inputs are not permitted"):
        CalibrationReportFilters.model_validate({"unexpected": True})

    with pytest.raises(ValidationError, match="Extra inputs are not permitted"):
        CalibrationReadRow.model_validate(
            {
                "decision": make_decision(forecast, now),
                "forecast": forecast,
                "resolution": None,
                "domain": Domain.SPORTS,
                "market_type": MarketType.BINARY,
                "brier_score": Decimal("0.01"),
            }
        )
