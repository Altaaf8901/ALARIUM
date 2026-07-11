from datetime import datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from alarium.core.enums import DecisionAction, Domain, MarketType
from alarium.core.models import Decision, Forecast, ForecastResolution, MarketSnapshot
from alarium.data.in_memory import InMemoryLedger
from alarium.data.reporting import CalibrationReader, CalibrationReadRow, CalibrationReportFilters


def make_decision(
    forecast: Forecast,
    created_at: datetime,
    snapshot_id: str = "snapshot_1",
) -> Decision:
    return Decision(
        snapshot_id=snapshot_id,
        forecast_id=forecast.forecast_id,
        event_id="event_1",
        contract_id=forecast.contract_id,
        outcome_id=forecast.outcome_id,
        created_at=created_at,
        action=DecisionAction.NO_BET,
    )


def make_reporting_ledger(
    market: MarketSnapshot,
    forecast: Forecast,
    decision: Decision,
    resolution: ForecastResolution | None = None,
) -> InMemoryLedger:
    ledger = InMemoryLedger()
    ledger.append_snapshot(market)
    ledger.append_forecast(forecast)
    ledger.append_decision(decision)
    if resolution is not None:
        ledger.append_resolution(resolution)
    return ledger


def require_calibration_reader(reader: CalibrationReader) -> CalibrationReader:
    return reader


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


def test_in_memory_ledger_structurally_satisfies_calibration_reader() -> None:
    reader = require_calibration_reader(InMemoryLedger())

    assert reader.read_calibration_rows() == ()


def test_empty_in_memory_ledger_returns_empty_tuple() -> None:
    rows = InMemoryLedger().read_calibration_rows()

    assert rows == ()
    assert isinstance(rows, tuple)


def test_resolved_decision_produces_calibration_row(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    decision = make_decision(forecast, now, market.snapshot_id)
    resolution = ForecastResolution(
        resolution_id="resolution_1",
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=now + timedelta(hours=1),
    )
    ledger = make_reporting_ledger(market, forecast, decision, resolution)

    assert ledger.read_calibration_rows() == (
        CalibrationReadRow(
            decision=decision,
            forecast=forecast,
            resolution=resolution,
            domain=market.domain,
            market_type=market.market_type,
        ),
    )


def test_unresolved_decision_produces_none_resolution(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    ledger = make_reporting_ledger(
        market,
        forecast,
        make_decision(forecast, now, market.snapshot_id),
    )

    assert ledger.read_calibration_rows()[0].resolution is None


def test_decision_missing_forecast_is_excluded(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    decision = make_decision(forecast, now, market.snapshot_id)
    ledger = InMemoryLedger(snapshots={market.snapshot_id: market})
    ledger.append_decision(decision)

    assert ledger.read_calibration_rows() == ()


def test_decision_missing_snapshot_is_excluded(forecast: Forecast, now: datetime) -> None:
    decision = make_decision(forecast, now)
    ledger = InMemoryLedger(forecasts={forecast.forecast_id: forecast})
    ledger.append_decision(decision)

    assert ledger.read_calibration_rows() == ()


def test_created_at_from_is_inclusive(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    decision = make_decision(forecast, now, market.snapshot_id)
    ledger = make_reporting_ledger(market, forecast, decision)

    rows = ledger.read_calibration_rows(CalibrationReportFilters(created_at_from=now))

    assert tuple(row.decision for row in rows) == (decision,)


def test_created_at_before_is_exclusive(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    decision = make_decision(forecast, now, market.snapshot_id)
    ledger = make_reporting_ledger(market, forecast, decision)

    rows = ledger.read_calibration_rows(CalibrationReportFilters(created_at_before=now))

    assert rows == ()


@pytest.mark.parametrize(
    ("filters", "matches"),
    [
        (CalibrationReportFilters(model_version="test-model@1"), True),
        (CalibrationReportFilters(model_version="other-model"), False),
        (CalibrationReportFilters(domain=Domain.SPORTS), True),
        (CalibrationReportFilters(domain=Domain.POLITICS), False),
        (CalibrationReportFilters(market_type=MarketType.BINARY), True),
        (CalibrationReportFilters(market_type=MarketType.SPREAD), False),
        (CalibrationReportFilters(action=DecisionAction.NO_BET), True),
        (CalibrationReportFilters(action=DecisionAction.HEDGE), False),
    ],
)
def test_typed_filters_match_forecast_snapshot_and_decision_fields(
    filters: CalibrationReportFilters,
    matches: bool,
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    ledger = make_reporting_ledger(
        market,
        forecast,
        make_decision(forecast, now, market.snapshot_id),
    )

    rows = ledger.read_calibration_rows(filters)

    assert bool(rows) is matches


def test_combined_filters_use_logical_and(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    ledger = make_reporting_ledger(
        market,
        forecast,
        make_decision(forecast, now, market.snapshot_id),
    )
    matching = CalibrationReportFilters(
        created_at_from=now,
        created_at_before=now + timedelta(microseconds=1),
        model_version=forecast.model_version,
        domain=market.domain,
        market_type=market.market_type,
        action=DecisionAction.NO_BET,
    )

    assert len(ledger.read_calibration_rows(matching)) == 1
    assert (
        ledger.read_calibration_rows(matching.model_copy(update={"domain": Domain.POLITICS})) == ()
    )


def test_rows_are_ordered_by_created_at(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    later = make_decision(forecast, now, market.snapshot_id).model_copy(
        update={"decision_id": "decision_later"}
    )
    earlier = make_decision(forecast, now - timedelta(seconds=1), market.snapshot_id).model_copy(
        update={"decision_id": "decision_earlier"}
    )
    ledger = InMemoryLedger(
        snapshots={market.snapshot_id: market},
        forecasts={forecast.forecast_id: forecast},
        decisions={later.decision_id: later, earlier.decision_id: earlier},
    )

    rows = ledger.read_calibration_rows()

    assert tuple(row.decision.decision_id for row in rows) == (
        "decision_earlier",
        "decision_later",
    )


def test_equal_timestamps_are_ordered_by_decision_id(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    decision_b = make_decision(forecast, now, market.snapshot_id).model_copy(
        update={"decision_id": "decision_b"}
    )
    decision_a = make_decision(forecast, now, market.snapshot_id).model_copy(
        update={"decision_id": "decision_a"}
    )
    ledger = InMemoryLedger(
        snapshots={market.snapshot_id: market},
        forecasts={forecast.forecast_id: forecast},
        decisions={decision_b.decision_id: decision_b, decision_a.decision_id: decision_a},
    )

    rows = ledger.read_calibration_rows()

    assert tuple(row.decision.decision_id for row in rows) == ("decision_a", "decision_b")


def test_ordering_does_not_depend_on_insertion_order(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    first = make_decision(forecast, now, market.snapshot_id).model_copy(
        update={"decision_id": "decision_a"}
    )
    second = make_decision(forecast, now, market.snapshot_id).model_copy(
        update={"decision_id": "decision_b"}
    )
    forward = InMemoryLedger(
        snapshots={market.snapshot_id: market},
        forecasts={forecast.forecast_id: forecast},
        decisions={first.decision_id: first, second.decision_id: second},
    )
    reverse = InMemoryLedger(
        snapshots={market.snapshot_id: market},
        forecasts={forecast.forecast_id: forecast},
        decisions={second.decision_id: second, first.decision_id: first},
    )

    forward_ids = tuple(row.decision.decision_id for row in forward.read_calibration_rows())
    reverse_ids = tuple(row.decision.decision_id for row in reverse.read_calibration_rows())

    assert forward_ids == reverse_ids == ("decision_a", "decision_b")


def test_reporting_is_read_only_and_preserves_collection_identities(
    market: MarketSnapshot,
    forecast: Forecast,
    now: datetime,
) -> None:
    decision = make_decision(forecast, now, market.snapshot_id)
    resolution = ForecastResolution(
        forecast_id=forecast.forecast_id,
        observed_outcome=1,
        resolved_at=now,
    )
    ledger = make_reporting_ledger(market, forecast, decision, resolution)
    collection_identities = (
        id(ledger.snapshots),
        id(ledger.forecasts),
        id(ledger.resolutions),
        id(ledger.decisions),
        id(ledger.orders),
        id(ledger.receipts),
        id(ledger.settlements),
    )
    collection_contents = (
        ledger.snapshots.copy(),
        ledger.forecasts.copy(),
        ledger.resolutions.copy(),
        ledger.decisions.copy(),
        ledger.orders.copy(),
        ledger.receipts.copy(),
        ledger.settlements.copy(),
    )
    record_identities = (
        id(market),
        id(forecast),
        id(resolution),
        id(decision),
    )

    ledger.read_calibration_rows()

    assert (
        id(ledger.snapshots),
        id(ledger.forecasts),
        id(ledger.resolutions),
        id(ledger.decisions),
        id(ledger.orders),
        id(ledger.receipts),
        id(ledger.settlements),
    ) == collection_identities
    assert (
        ledger.snapshots,
        ledger.forecasts,
        ledger.resolutions,
        ledger.decisions,
        ledger.orders,
        ledger.receipts,
        ledger.settlements,
    ) == collection_contents
    assert (
        id(ledger.snapshots[market.snapshot_id]),
        id(ledger.forecasts[forecast.forecast_id]),
        id(ledger.resolutions[resolution.resolution_id]),
        id(ledger.decisions[decision.decision_id]),
    ) == record_identities
