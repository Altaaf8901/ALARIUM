from __future__ import annotations

from collections.abc import Iterable, Mapping
from copy import deepcopy
from typing import Any, cast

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

type Row = Mapping[Any, Any]

PAPER_ORDER_MODE = "paper"


def snapshot_to_rows(
    snapshot: MarketSnapshot,
) -> tuple[dict[str, Any], tuple[dict[str, Any], ...]]:
    snapshot_row: dict[str, Any] = {
        "snapshot_id": snapshot.snapshot_id,
        "event_id": snapshot.event_id,
        "contract_id": snapshot.contract_id,
        "domain": snapshot.domain.value,
        "market_type": snapshot.market_type.value,
        "event_start_at": snapshot.event_start_at,
        "captured_at": snapshot.captured_at,
        "jurisdiction": snapshot.jurisdiction,
        "settlement_rules_hash": snapshot.settlement_rules_hash,
        "source_quality": snapshot.source_quality,
        "outcome_ids": list(snapshot.outcome_ids),
        "metadata": deepcopy(snapshot.metadata),
    }

    quote_rows = tuple(
        {
            "quote_id": quote.quote_id,
            "snapshot_id": snapshot.snapshot_id,
            "quote_position": position,
            "venue_id": quote.venue_id,
            "outcome_id": quote.outcome_id,
            "decimal_odds": quote.decimal_odds,
            "available_size": quote.available_size,
            "commission_rate": quote.commission_rate,
            "observed_at": quote.observed_at,
            "received_at": quote.received_at,
            "currency": quote.currency,
        }
        for position, quote in enumerate(snapshot.quotes)
    )
    return snapshot_row, quote_rows


def snapshot_from_rows(
    snapshot_row: Row,
    quote_rows: Iterable[Row],
) -> MarketSnapshot:
    snapshot_id = str(snapshot_row["snapshot_id"])
    ordered_quote_rows = sorted(
        quote_rows,
        key=lambda row: int(row["quote_position"]),
    )

    for expected_position, quote_row in enumerate(ordered_quote_rows):
        actual_position = int(quote_row["quote_position"])
        if actual_position != expected_position:
            raise ValueError("price quote positions must be contiguous and start at zero")
        if str(quote_row["snapshot_id"]) != snapshot_id:
            raise ValueError("price quote belongs to a different snapshot")

    return MarketSnapshot(
        snapshot_id=snapshot_id,
        event_id=snapshot_row["event_id"],
        contract_id=snapshot_row["contract_id"],
        domain=Domain(snapshot_row["domain"]),
        market_type=MarketType(snapshot_row["market_type"]),
        outcome_ids=_string_tuple(snapshot_row, "outcome_ids"),
        event_start_at=snapshot_row["event_start_at"],
        captured_at=snapshot_row["captured_at"],
        jurisdiction=snapshot_row["jurisdiction"],
        settlement_rules_hash=snapshot_row["settlement_rules_hash"],
        source_quality=snapshot_row["source_quality"],
        quotes=tuple(_quote_from_row(row) for row in ordered_quote_rows),
        metadata=_json_object(snapshot_row, "metadata"),
    )


def forecast_to_row(forecast: Forecast) -> dict[str, Any]:
    return {
        "forecast_id": forecast.forecast_id,
        "contract_id": forecast.contract_id,
        "outcome_id": forecast.outcome_id,
        "as_of": forecast.as_of,
        "model_version": forecast.model_version,
        "feature_version": forecast.feature_version,
        "trained_through": forecast.trained_through,
        "probability_mean": forecast.probability_mean,
        "probability_lower": forecast.probability_lower,
        "probability_upper": forecast.probability_upper,
        "market_probability": forecast.market_probability,
        "uncertainty_score": forecast.uncertainty_score,
        "explanation_codes": list(forecast.explanation_codes),
    }


def forecast_from_row(row: Row) -> Forecast:
    return Forecast(
        forecast_id=row["forecast_id"],
        contract_id=row["contract_id"],
        outcome_id=row["outcome_id"],
        as_of=row["as_of"],
        model_version=row["model_version"],
        feature_version=row["feature_version"],
        trained_through=row["trained_through"],
        probability_mean=row["probability_mean"],
        probability_lower=row["probability_lower"],
        probability_upper=row["probability_upper"],
        market_probability=row["market_probability"],
        uncertainty_score=row["uncertainty_score"],
        explanation_codes=_string_tuple(row, "explanation_codes"),
    )


def resolution_to_row(resolution: ForecastResolution) -> dict[str, Any]:
    return {
        "resolution_id": resolution.resolution_id,
        "forecast_id": resolution.forecast_id,
        "observed_outcome": resolution.observed_outcome,
        "resolved_at": resolution.resolved_at,
    }


def resolution_from_row(row: Row) -> ForecastResolution:
    return ForecastResolution(
        resolution_id=row["resolution_id"],
        forecast_id=row["forecast_id"],
        observed_outcome=row["observed_outcome"],
        resolved_at=row["resolved_at"],
    )


def decision_to_row(decision: Decision) -> dict[str, Any]:
    return {
        "decision_id": decision.decision_id,
        "snapshot_id": decision.snapshot_id,
        "forecast_id": decision.forecast_id,
        "event_id": decision.event_id,
        "contract_id": decision.contract_id,
        "outcome_id": decision.outcome_id,
        "created_at": decision.created_at,
        "action": decision.action.value,
        "quote_id": decision.quote_id,
        "venue_id": decision.venue_id,
        "offered_decimal_odds": decision.offered_decimal_odds,
        "mean_net_ev": decision.mean_net_ev,
        "conservative_net_ev": decision.conservative_net_ev,
        "proposed_stake": decision.proposed_stake,
        "approved_stake": decision.approved_stake,
        "rejection_reasons": [reason.value for reason in decision.rejection_reasons],
    }


def decision_from_row(row: Row) -> Decision:
    return Decision(
        decision_id=row["decision_id"],
        snapshot_id=row["snapshot_id"],
        forecast_id=row["forecast_id"],
        event_id=row["event_id"],
        contract_id=row["contract_id"],
        outcome_id=row["outcome_id"],
        created_at=row["created_at"],
        action=DecisionAction(row["action"]),
        quote_id=row["quote_id"],
        venue_id=row["venue_id"],
        offered_decimal_odds=row["offered_decimal_odds"],
        mean_net_ev=row["mean_net_ev"],
        conservative_net_ev=row["conservative_net_ev"],
        proposed_stake=row["proposed_stake"],
        approved_stake=row["approved_stake"],
        rejection_reasons=tuple(
            RejectionCode(value) for value in _string_tuple(row, "rejection_reasons")
        ),
    )


def order_to_row(order: OrderRequest) -> dict[str, Any]:
    return {
        "order_id": order.order_id,
        "decision_id": order.decision_id,
        "event_id": order.event_id,
        "contract_id": order.contract_id,
        "outcome_id": order.outcome_id,
        "mode": PAPER_ORDER_MODE,
        "quote_id": order.quote_id,
        "venue_id": order.venue_id,
        "requested_stake": order.requested_stake,
        "requested_decimal_odds": order.requested_decimal_odds,
        "submitted_at": order.submitted_at,
    }


def order_from_row(row: Row) -> OrderRequest:
    mode = str(row["mode"])
    if mode != PAPER_ORDER_MODE:
        raise ValueError(f"orders.mode must be {PAPER_ORDER_MODE!r}, got {mode!r}")

    return OrderRequest(
        order_id=row["order_id"],
        decision_id=row["decision_id"],
        event_id=row["event_id"],
        contract_id=row["contract_id"],
        outcome_id=row["outcome_id"],
        quote_id=row["quote_id"],
        venue_id=row["venue_id"],
        requested_stake=row["requested_stake"],
        requested_decimal_odds=row["requested_decimal_odds"],
        submitted_at=row["submitted_at"],
    )


def receipt_to_row(receipt: ExecutionReceipt) -> dict[str, Any]:
    return {
        "receipt_id": receipt.receipt_id,
        "order_id": receipt.order_id,
        "status": receipt.status.value,
        "filled_stake": receipt.filled_stake,
        "filled_decimal_odds": receipt.filled_decimal_odds,
        "executed_at": receipt.executed_at,
        "message": receipt.message,
    }


def receipt_from_row(row: Row) -> ExecutionReceipt:
    return ExecutionReceipt(
        receipt_id=row["receipt_id"],
        order_id=row["order_id"],
        status=ExecutionStatus(row["status"]),
        filled_stake=row["filled_stake"],
        filled_decimal_odds=row["filled_decimal_odds"],
        executed_at=row["executed_at"],
        message=row["message"],
    )


def settlement_to_row(settlement: Settlement) -> dict[str, Any]:
    return {
        "settlement_id": settlement.settlement_id,
        "order_id": settlement.order_id,
        "result": settlement.result.value,
        "stake": settlement.stake,
        "decimal_odds": settlement.decimal_odds,
        "pnl": settlement.pnl,
        "settled_at": settlement.settled_at,
    }


def settlement_from_row(row: Row) -> Settlement:
    return Settlement(
        settlement_id=row["settlement_id"],
        order_id=row["order_id"],
        result=SettlementResult(row["result"]),
        stake=row["stake"],
        decimal_odds=row["decimal_odds"],
        pnl=row["pnl"],
        settled_at=row["settled_at"],
    )


def _quote_from_row(row: Row) -> PriceQuote:
    return PriceQuote(
        quote_id=row["quote_id"],
        venue_id=row["venue_id"],
        outcome_id=row["outcome_id"],
        decimal_odds=row["decimal_odds"],
        available_size=row["available_size"],
        commission_rate=row["commission_rate"],
        observed_at=row["observed_at"],
        received_at=row["received_at"],
        currency=row["currency"],
    )


def _string_tuple(row: Row, column_name: str) -> tuple[str, ...]:
    value = row[column_name]
    if not isinstance(value, list):
        raise TypeError(f"{column_name} must be a JSON array")

    if not all(isinstance(item, str) for item in value):
        raise TypeError(f"{column_name} must contain only strings")

    return tuple(cast(list[str], value))


def _json_object(row: Row, column_name: str) -> dict[str, Any]:
    value = row[column_name]
    if not isinstance(value, dict):
        raise TypeError(f"{column_name} must be a JSON object")

    if not all(isinstance(key, str) for key in value):
        raise TypeError(f"{column_name} must contain only string keys")

    return deepcopy(cast(dict[str, Any], value))
