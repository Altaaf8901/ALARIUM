from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field, StrictInt, field_validator, model_validator

from alarium.core.enums import (
    DecisionAction,
    Domain,
    ExecutionStatus,
    MarketType,
    RejectionCode,
    SettlementResult,
)
from alarium.core.ids import new_id

Probability = Annotated[Decimal, Field(ge=Decimal("0"), le=Decimal("1"))]
NonNegativeMoney = Annotated[Decimal, Field(ge=Decimal("0"))]
PositiveMoney = Annotated[Decimal, Field(gt=Decimal("0"))]
DecimalOdds = Annotated[Decimal, Field(gt=Decimal("1"))]


def utc_now() -> datetime:
    return datetime.now(UTC)


def _require_aware(value: datetime, field_name: str) -> None:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{field_name} must be timezone-aware")


class DomainModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid", str_strip_whitespace=True)


class PriceQuote(DomainModel):
    quote_id: str = Field(default_factory=lambda: new_id("quote"), min_length=1)
    venue_id: str = Field(min_length=1)
    outcome_id: str = Field(min_length=1)
    decimal_odds: DecimalOdds
    available_size: NonNegativeMoney
    commission_rate: Probability = Decimal("0")
    observed_at: datetime
    received_at: datetime
    currency: str = Field(default="USD", min_length=3, max_length=3)

    @field_validator("currency", mode="before")
    @classmethod
    def normalize_currency(cls, value: object) -> str:
        return str(value).strip().upper()

    @model_validator(mode="after")
    def validate_times(self) -> PriceQuote:
        _require_aware(self.observed_at, "observed_at")
        _require_aware(self.received_at, "received_at")
        if self.received_at < self.observed_at:
            raise ValueError("received_at cannot precede observed_at")
        if self.commission_rate >= Decimal("1"):
            raise ValueError("commission_rate must be below one")
        return self

    @property
    def net_decimal_odds(self) -> Decimal:
        """Decimal odds after commission on positive winnings."""
        return Decimal("1") + (self.decimal_odds - Decimal("1")) * (
            Decimal("1") - self.commission_rate
        )


class MarketSnapshot(DomainModel):
    snapshot_id: str = Field(default_factory=lambda: new_id("snapshot"), min_length=1)
    event_id: str = Field(min_length=1)
    contract_id: str = Field(min_length=1)
    domain: Domain
    market_type: MarketType
    outcome_ids: tuple[str, ...] = Field(min_length=2)
    event_start_at: datetime
    captured_at: datetime = Field(default_factory=utc_now)
    jurisdiction: str = Field(min_length=1)
    settlement_rules_hash: str = Field(min_length=64, max_length=64)
    source_quality: Probability
    quotes: tuple[PriceQuote, ...]
    metadata: dict[str, Any] = Field(default_factory=dict)

    @model_validator(mode="after")
    def validate_snapshot(self) -> MarketSnapshot:
        _require_aware(self.event_start_at, "event_start_at")
        _require_aware(self.captured_at, "captured_at")
        if len(set(self.outcome_ids)) != len(self.outcome_ids):
            raise ValueError("outcome_ids must be unique")
        unknown = {quote.outcome_id for quote in self.quotes} - set(self.outcome_ids)
        if unknown:
            raise ValueError(f"quotes contain unknown outcomes: {sorted(unknown)}")
        future_receipts = [
            quote.quote_id for quote in self.quotes if quote.received_at > self.captured_at
        ]
        if future_receipts:
            raise ValueError(f"quotes received after snapshot capture: {sorted(future_receipts)}")
        if any(char not in "0123456789abcdef" for char in self.settlement_rules_hash.lower()):
            raise ValueError("settlement_rules_hash must be hexadecimal")
        return self

    def quotes_for(self, outcome_id: str) -> tuple[PriceQuote, ...]:
        candidates = (quote for quote in self.quotes if quote.outcome_id == outcome_id)
        return tuple(sorted(candidates, key=lambda quote: quote.net_decimal_odds, reverse=True))

    def best_quote(self, outcome_id: str) -> PriceQuote | None:
        candidates = self.quotes_for(outcome_id)
        return candidates[0] if candidates else None


class Forecast(DomainModel):
    forecast_id: str = Field(default_factory=lambda: new_id("forecast"), min_length=1)
    contract_id: str = Field(min_length=1)
    outcome_id: str = Field(min_length=1)
    as_of: datetime
    model_version: str = Field(min_length=1)
    feature_version: str = Field(min_length=1)
    trained_through: datetime
    probability_mean: Probability
    probability_lower: Probability
    probability_upper: Probability
    market_probability: Probability
    uncertainty_score: Probability
    explanation_codes: tuple[str, ...] = ()

    @model_validator(mode="after")
    def validate_forecast(self) -> Forecast:
        _require_aware(self.as_of, "as_of")
        _require_aware(self.trained_through, "trained_through")
        if not self.probability_lower <= self.probability_mean <= self.probability_upper:
            raise ValueError("probability bounds must contain probability_mean")
        if self.trained_through > self.as_of:
            raise ValueError("trained_through cannot be after as_of")
        return self


class ForecastResolution(DomainModel):
    resolution_id: str = Field(default_factory=lambda: new_id("resolution"), min_length=1)
    forecast_id: str = Field(min_length=1)
    observed_outcome: StrictInt = Field(ge=0, le=1)
    resolved_at: datetime = Field(default_factory=utc_now)

    @model_validator(mode="after")
    def validate_resolution(self) -> ForecastResolution:
        _require_aware(self.resolved_at, "resolved_at")
        return self


class PortfolioState(DomainModel):
    bankroll: PositiveMoney
    opening_bankroll: PositiveMoney
    daily_pnl: Decimal = Decimal("0")
    event_exposure: dict[str, NonNegativeMoney] = Field(default_factory=dict)
    kill_switch_active: bool = False

    def exposure_for(self, event_id: str) -> Decimal:
        return Decimal(self.event_exposure.get(event_id, Decimal("0")))


class Decision(DomainModel):
    decision_id: str = Field(default_factory=lambda: new_id("decision"), min_length=1)
    snapshot_id: str = Field(min_length=1)
    forecast_id: str = Field(min_length=1)
    event_id: str = Field(min_length=1)
    contract_id: str = Field(min_length=1)
    outcome_id: str = Field(min_length=1)
    created_at: datetime = Field(default_factory=utc_now)
    action: DecisionAction
    quote_id: str | None = None
    venue_id: str | None = None
    offered_decimal_odds: Decimal | None = None
    mean_net_ev: Decimal | None = None
    conservative_net_ev: Decimal | None = None
    proposed_stake: NonNegativeMoney = Decimal("0")
    approved_stake: NonNegativeMoney = Decimal("0")
    rejection_reasons: tuple[RejectionCode, ...] = ()

    @model_validator(mode="after")
    def validate_decision(self) -> Decision:
        _require_aware(self.created_at, "created_at")
        if self.action == DecisionAction.BET and self.approved_stake <= 0:
            raise ValueError("BET decisions require a positive approved_stake")
        if self.action == DecisionAction.NO_BET and self.approved_stake != 0:
            raise ValueError("NO_BET decisions cannot approve a stake")
        return self


class OrderRequest(DomainModel):
    order_id: str = Field(default_factory=lambda: new_id("order"), min_length=1)
    decision_id: str = Field(min_length=1)
    event_id: str = Field(min_length=1)
    contract_id: str = Field(min_length=1)
    outcome_id: str = Field(min_length=1)
    quote_id: str = Field(min_length=1)
    venue_id: str = Field(min_length=1)
    requested_stake: PositiveMoney
    requested_decimal_odds: DecimalOdds
    submitted_at: datetime = Field(default_factory=utc_now)

    @model_validator(mode="after")
    def validate_order(self) -> OrderRequest:
        _require_aware(self.submitted_at, "submitted_at")
        return self


class ExecutionReceipt(DomainModel):
    receipt_id: str = Field(default_factory=lambda: new_id("receipt"), min_length=1)
    order_id: str = Field(min_length=1)
    status: ExecutionStatus
    filled_stake: NonNegativeMoney
    filled_decimal_odds: Decimal | None = None
    executed_at: datetime = Field(default_factory=utc_now)
    message: str = ""

    @model_validator(mode="after")
    def validate_receipt(self) -> ExecutionReceipt:
        _require_aware(self.executed_at, "executed_at")
        if self.status == ExecutionStatus.FILLED and self.filled_stake <= 0:
            raise ValueError("filled receipt requires positive filled_stake")
        return self


class Settlement(DomainModel):
    settlement_id: str = Field(default_factory=lambda: new_id("settlement"), min_length=1)
    order_id: str = Field(min_length=1)
    result: SettlementResult
    stake: NonNegativeMoney
    decimal_odds: Decimal | None = None
    pnl: Decimal
    settled_at: datetime = Field(default_factory=utc_now)

    @model_validator(mode="after")
    def validate_settlement(self) -> Settlement:
        _require_aware(self.settled_at, "settled_at")
        return self
