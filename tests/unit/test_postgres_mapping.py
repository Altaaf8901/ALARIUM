from datetime import datetime, timedelta
from decimal import Decimal
from typing import Any

import pytest

from alarium.core.enums import (
    DecisionAction,
    Domain,
    ExecutionStatus,
    MarketType,
    RejectionCode,
    SettlementResult,
)
from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
    ForecastResolution,
    MarketSnapshot,
    OrderRequest,
    PriceQuote,
    Settlement,
)
from alarium.data.postgres_mapping import (
    PAPER_ORDER_MODE,
    decision_from_row,
    decision_to_row,
    forecast_from_row,
    forecast_to_row,
    order_from_row,
    order_to_row,
    receipt_from_row,
    receipt_to_row,
    resolution_from_row,
    resolution_to_row,
    settlement_from_row,
    settlement_to_row,
    snapshot_from_rows,
    snapshot_to_rows,
)


def _snapshot(now: datetime) -> MarketSnapshot:
    first_quote = PriceQuote(
        quote_id="quote_first",
        venue_id="venue-a",
        outcome_id="yes",
        decimal_odds=Decimal("2.0500000000000000001"),
        available_size=Decimal("125.7500"),
        commission_rate=Decimal("0.015"),
        observed_at=now - timedelta(seconds=4),
        received_at=now - timedelta(seconds=3),
        currency="usd",
    )
    second_quote = PriceQuote(
        quote_id="quote_second",
        venue_id="venue-b",
        outcome_id="no",
        decimal_odds=Decimal("1.9500000000000000002"),
        available_size=Decimal("80.125"),
        commission_rate=Decimal("0.02"),
        observed_at=now - timedelta(seconds=2),
        received_at=now - timedelta(seconds=1),
        currency="eur",
    )
    return MarketSnapshot(
        snapshot_id="snapshot_mapping",
        event_id="event_mapping",
        contract_id="contract_mapping",
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
        outcome_ids=("yes", "no"),
        event_start_at=now + timedelta(hours=2),
        captured_at=now,
        jurisdiction="research-only",
        settlement_rules_hash="a" * 64,
        source_quality=Decimal("0.987654321"),
        quotes=(first_quote, second_quote),
        metadata={
            "source": "unit-test",
            "nested": {
                "labels": ["alpha", "beta"],
                "confidence": 0.77,
            },
        },
    )


def test_snapshot_mapping_round_trip_preserves_domain_values_and_quote_order(
    now: datetime,
) -> None:
    snapshot = _snapshot(now)

    snapshot_row, quote_rows = snapshot_to_rows(snapshot)

    assert snapshot_row["domain"] == "sports"
    assert snapshot_row["market_type"] == "binary"
    assert snapshot_row["outcome_ids"] == ["yes", "no"]
    assert [row["quote_position"] for row in quote_rows] == [0, 1]
    assert [row["quote_id"] for row in quote_rows] == [
        "quote_first",
        "quote_second",
    ]

    reconstructed = snapshot_from_rows(snapshot_row, reversed(quote_rows))

    assert reconstructed == snapshot
    assert reconstructed.outcome_ids == ("yes", "no")
    assert tuple(quote.quote_id for quote in reconstructed.quotes) == (
        "quote_first",
        "quote_second",
    )
    assert reconstructed.quotes[0].decimal_odds == Decimal("2.0500000000000000001")
    assert reconstructed.quotes[1].received_at == now - timedelta(seconds=1)


def test_snapshot_mapping_copies_mutable_json_metadata(now: datetime) -> None:
    snapshot = _snapshot(now)

    snapshot_row, _ = snapshot_to_rows(snapshot)
    metadata = snapshot_row["metadata"]
    assert isinstance(metadata, dict)

    nested = metadata["nested"]
    assert isinstance(nested, dict)
    nested["source_mutation"] = "row-only"

    assert "source_mutation" not in snapshot.metadata["nested"]


def test_snapshot_mapping_rejects_non_contiguous_quote_positions(
    now: datetime,
) -> None:
    snapshot_row, quote_rows = snapshot_to_rows(_snapshot(now))
    malformed_rows: list[dict[str, Any]] = [dict(quote_row) for quote_row in quote_rows]
    malformed_rows[1]["quote_position"] = 2

    with pytest.raises(
        ValueError,
        match="positions must be contiguous and start at zero",
    ):
        snapshot_from_rows(snapshot_row, malformed_rows)


def test_snapshot_mapping_rejects_quote_from_another_snapshot(
    now: datetime,
) -> None:
    snapshot_row, quote_rows = snapshot_to_rows(_snapshot(now))
    malformed_rows: list[dict[str, Any]] = [dict(quote_row) for quote_row in quote_rows]
    malformed_rows[0]["snapshot_id"] = "different_snapshot"

    with pytest.raises(
        ValueError,
        match="quote belongs to a different snapshot",
    ):
        snapshot_from_rows(snapshot_row, malformed_rows)


def test_forecast_mapping_round_trip_preserves_decimal_and_tuple_values(
    now: datetime,
) -> None:
    forecast = Forecast(
        forecast_id="forecast_mapping",
        contract_id="contract_mapping",
        outcome_id="yes",
        as_of=now,
        model_version="model@mapping",
        feature_version="features@mapping",
        trained_through=now - timedelta(days=2),
        probability_mean=Decimal("0.6000000000000000001"),
        probability_lower=Decimal("0.5500000000000000001"),
        probability_upper=Decimal("0.6500000000000000001"),
        market_probability=Decimal("0.4878048780487804878"),
        uncertainty_score=Decimal("0.123456789"),
        explanation_codes=("FORM_EDGE", "MARKET_GAP"),
    )

    row = forecast_to_row(forecast)

    assert row["explanation_codes"] == ["FORM_EDGE", "MARKET_GAP"]
    assert forecast_from_row(row) == forecast


def test_resolution_mapping_round_trip_preserves_strict_domain_values(
    now: datetime,
) -> None:
    resolution = ForecastResolution(
        resolution_id="resolution_mapping",
        forecast_id="forecast_mapping",
        observed_outcome=1,
        resolved_at=now,
    )

    row = resolution_to_row(resolution)

    assert row == {
        "resolution_id": "resolution_mapping",
        "forecast_id": "forecast_mapping",
        "observed_outcome": 1,
        "resolved_at": now,
    }
    assert resolution_from_row(row) == resolution
    assert resolution_from_row(row).resolved_at.tzinfo is not None


@pytest.mark.parametrize("invalid_outcome", [True, "1", 2])
def test_resolution_mapping_rejects_incompatible_outcomes(
    now: datetime,
    invalid_outcome: object,
) -> None:
    with pytest.raises(ValueError):
        resolution_from_row(
            {
                "resolution_id": "resolution_invalid",
                "forecast_id": "forecast_mapping",
                "observed_outcome": invalid_outcome,
                "resolved_at": now,
            }
        )


def test_decision_mapping_round_trip_preserves_enums_and_optional_decimals(
    now: datetime,
) -> None:
    decision = Decision(
        decision_id="decision_mapping",
        snapshot_id="snapshot_mapping",
        forecast_id="forecast_mapping",
        event_id="event_mapping",
        contract_id="contract_mapping",
        outcome_id="yes",
        created_at=now,
        action=DecisionAction.NO_BET,
        quote_id="quote_first",
        venue_id="venue-a",
        offered_decimal_odds=Decimal("2.0500000000000000001"),
        mean_net_ev=Decimal("0.0123456789"),
        conservative_net_ev=Decimal("-0.004321"),
        proposed_stake=Decimal("7.500"),
        approved_stake=Decimal("0"),
        rejection_reasons=(
            RejectionCode.EDGE_TOO_SMALL,
            RejectionCode.HIGH_UNCERTAINTY,
        ),
    )

    row = decision_to_row(decision)

    assert row["action"] == "NO_BET"
    assert row["rejection_reasons"] == [
        "EDGE_TOO_SMALL",
        "HIGH_UNCERTAINTY",
    ]
    assert decision_from_row(row) == decision


def test_order_mapping_always_writes_and_requires_paper_mode(
    now: datetime,
) -> None:
    order = OrderRequest(
        order_id="order_mapping",
        decision_id="decision_mapping",
        event_id="event_mapping",
        contract_id="contract_mapping",
        outcome_id="yes",
        quote_id="quote_first",
        venue_id="venue-a",
        requested_stake=Decimal("10.2500"),
        requested_decimal_odds=Decimal("2.0500000000000000001"),
        submitted_at=now,
    )

    row = order_to_row(order)

    assert row["mode"] == PAPER_ORDER_MODE
    assert order_from_row(row) == order

    incompatible_row = dict(row)
    incompatible_row["mode"] = "live_restricted"

    with pytest.raises(
        ValueError,
        match=r"orders\.mode must be 'paper'",
    ):
        order_from_row(incompatible_row)


def test_receipt_and_settlement_mappings_round_trip(
    now: datetime,
) -> None:
    receipt = ExecutionReceipt(
        receipt_id="receipt_mapping",
        order_id="order_mapping",
        status=ExecutionStatus.PARTIALLY_FILLED,
        filled_stake=Decimal("4.1250"),
        filled_decimal_odds=Decimal("2.0400000000000000001"),
        executed_at=now,
        message="paper partial fill",
    )
    settlement = Settlement(
        settlement_id="settlement_mapping",
        order_id="order_mapping",
        result=SettlementResult.LOSS,
        stake=Decimal("4.1250"),
        decimal_odds=Decimal("2.0400000000000000001"),
        pnl=Decimal("-4.1250"),
        settled_at=now + timedelta(hours=4),
    )

    assert receipt_from_row(receipt_to_row(receipt)) == receipt
    assert settlement_from_row(settlement_to_row(settlement)) == settlement
