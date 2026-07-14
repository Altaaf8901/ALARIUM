from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Annotated, Literal, Protocol

from pydantic import Field, StrictInt, model_validator

from alarium.core.models import DecimalOdds, DomainModel


def _require_aware(value: datetime, field_name: str) -> None:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{field_name} must be timezone-aware")


class SourceEventStatus(StrEnum):
    SCHEDULED = "scheduled"
    POSTPONED = "postponed"
    CANCELLED = "cancelled"
    IN_PROGRESS = "in_progress"
    FINAL = "final"
    UNKNOWN = "unknown"


class SourceMarketStatus(StrEnum):
    PRE_EVENT = "pre_event"
    LIVE = "live"
    SUSPENDED = "suspended"
    CLOSED = "closed"
    UNKNOWN = "unknown"


class OfficialGameStatus(StrEnum):
    FINAL = "final"
    POSTPONED = "postponed"
    CANCELLED = "cancelled"
    SUSPENDED = "suspended"
    FORFEIT = "forfeit"
    ABANDONED = "abandoned"
    NO_CONTEST = "no_contest"
    CORRECTED = "corrected"
    UNKNOWN = "unknown"


class SourceRejectionCode(StrEnum):
    UNVERIFIED_EVENT_ID = "UNVERIFIED_EVENT_ID"
    INELIGIBLE_SEASON_TYPE = "INELIGIBLE_SEASON_TYPE"
    INELIGIBLE_NBA_CUP_EVENT = "INELIGIBLE_NBA_CUP_EVENT"
    INVALID_OUTCOME_SET = "INVALID_OUTCOME_SET"
    MARKET_NOT_FULL_GAME = "MARKET_NOT_FULL_GAME"
    OVERTIME_NOT_CONFIRMED = "OVERTIME_NOT_CONFIRMED"
    NOT_PRE_EVENT = "NOT_PRE_EVENT"
    AMBIGUOUS_EVENT_MATCH = "AMBIGUOUS_EVENT_MATCH"
    INCOMPLETE_SOURCE_SNAPSHOT = "INCOMPLETE_SOURCE_SNAPSHOT"
    ABNORMAL_OFFICIAL_STATUS = "ABNORMAL_OFFICIAL_STATUS"
    MATERIAL_OFFICIAL_CORRECTION = "MATERIAL_OFFICIAL_CORRECTION"
    MANUAL_REVIEW_REQUIRED = "MANUAL_REVIEW_REQUIRED"


Score = Annotated[StrictInt, Field(ge=0)]


class SourceEvent(DomainModel):
    source_id: str = Field(min_length=1)
    provider_event_id: str = Field(min_length=1)
    canonical_event_id: str = Field(min_length=1)
    league: Literal["nba"] = "nba"
    season_type: Literal["regular_season"] = "regular_season"
    is_nba_cup: Literal[False] = False
    event_status: SourceEventStatus
    home_team_id: str = Field(min_length=1)
    away_team_id: str = Field(min_length=1)
    scheduled_start_at: datetime
    observed_at: datetime
    received_at: datetime

    @model_validator(mode="after")
    def validate_event(self) -> SourceEvent:
        _require_aware(self.scheduled_start_at, "scheduled_start_at")
        _require_aware(self.observed_at, "observed_at")
        _require_aware(self.received_at, "received_at")
        if self.event_status != SourceEventStatus.SCHEDULED:
            raise ValueError("event_status must be scheduled")
        if self.home_team_id == self.away_team_id:
            raise ValueError("home_team_id and away_team_id must differ")
        if self.received_at < self.observed_at:
            raise ValueError("received_at cannot precede observed_at")
        if self.observed_at >= self.scheduled_start_at:
            raise ValueError("observed_at must be earlier than scheduled_start_at")
        return self


class SourceMoneylineOutcome(DomainModel):
    provider_outcome_id: str = Field(min_length=1)
    team_id: str = Field(min_length=1)
    decimal_odds: DecimalOdds


class SourceMoneylineSnapshot(DomainModel):
    source_id: str = Field(min_length=1)
    provider_event_id: str = Field(min_length=1)
    provider_market_id: str = Field(min_length=1)
    canonical_event_id: str = Field(min_length=1)
    market_type: Literal["moneyline"] = "moneyline"
    market_scope: Literal["full_game"] = "full_game"
    market_status: SourceMarketStatus
    includes_overtime: bool
    scheduled_start_at: datetime
    observed_at: datetime
    received_at: datetime
    rules_ref: str = Field(min_length=1)
    provenance: str = Field(min_length=1)
    outcomes: tuple[SourceMoneylineOutcome, SourceMoneylineOutcome]

    @model_validator(mode="after")
    def validate_snapshot(self) -> SourceMoneylineSnapshot:
        _require_aware(self.scheduled_start_at, "scheduled_start_at")
        _require_aware(self.observed_at, "observed_at")
        _require_aware(self.received_at, "received_at")
        if self.market_status != SourceMarketStatus.PRE_EVENT:
            raise ValueError("market_status must be pre_event")
        if not self.includes_overtime:
            raise ValueError("includes_overtime must be true")
        if self.received_at < self.observed_at:
            raise ValueError("received_at cannot precede observed_at")
        if self.observed_at >= self.scheduled_start_at:
            raise ValueError("observed_at must be earlier than scheduled_start_at")
        team_ids = tuple(outcome.team_id for outcome in self.outcomes)
        if len(set(team_ids)) != 2:
            raise ValueError("outcomes must contain two unique team_ids")
        provider_outcome_ids = tuple(outcome.provider_outcome_id for outcome in self.outcomes)
        if len(set(provider_outcome_ids)) != 2:
            raise ValueError("outcomes must contain two unique provider_outcome_ids")
        return self


class SourceMoneylineObservation(DomainModel):
    event: SourceEvent
    snapshot: SourceMoneylineSnapshot

    @model_validator(mode="after")
    def validate_observation(self) -> SourceMoneylineObservation:
        if self.snapshot.source_id != self.event.source_id:
            raise ValueError("snapshot source_id must match event source_id")
        if self.snapshot.provider_event_id != self.event.provider_event_id:
            raise ValueError("snapshot provider_event_id must match event provider_event_id")
        if self.snapshot.canonical_event_id != self.event.canonical_event_id:
            raise ValueError("snapshot canonical_event_id must match event canonical_event_id")
        if self.snapshot.scheduled_start_at != self.event.scheduled_start_at:
            raise ValueError("snapshot scheduled_start_at must match event scheduled_start_at")
        event_team_ids = {self.event.home_team_id, self.event.away_team_id}
        snapshot_team_ids = {outcome.team_id for outcome in self.snapshot.outcomes}
        if snapshot_team_ids != event_team_ids:
            raise ValueError("snapshot outcomes must match event teams")
        return self


class OfficialGameOutcome(DomainModel):
    source_id: str = Field(min_length=1)
    canonical_event_id: str = Field(min_length=1)
    status: OfficialGameStatus
    home_team_id: str = Field(min_length=1)
    away_team_id: str = Field(min_length=1)
    home_score: Score | None = None
    away_score: Score | None = None
    winner_team_id: str | None = None
    observed_at: datetime
    received_at: datetime
    material_correction: bool = False

    @model_validator(mode="after")
    def validate_outcome(self) -> OfficialGameOutcome:
        _require_aware(self.observed_at, "observed_at")
        _require_aware(self.received_at, "received_at")
        if self.home_team_id == self.away_team_id:
            raise ValueError("home_team_id and away_team_id must differ")
        if self.received_at < self.observed_at:
            raise ValueError("received_at cannot precede observed_at")
        if (self.home_score is None) != (self.away_score is None):
            raise ValueError("home_score and away_score must both be present or absent")
        if self.winner_team_id is not None and self.winner_team_id not in {
            self.home_team_id,
            self.away_team_id,
        }:
            raise ValueError("winner_team_id must identify a participating team")
        if self.status == OfficialGameStatus.FINAL:
            if self.home_score is None or self.away_score is None:
                raise ValueError("final outcomes require both official scores")
            if self.home_score == self.away_score:
                raise ValueError("final outcomes require a unique winning team")
            expected_winner = (
                self.home_team_id if self.home_score > self.away_score else self.away_team_id
            )
            if self.winner_team_id != expected_winner:
                raise ValueError("winner_team_id does not match official final scores")
        return self

    @property
    def automatic_resolution_eligible(self) -> bool:
        return self.status == OfficialGameStatus.FINAL and not self.material_correction

    @property
    def review_code(self) -> SourceRejectionCode | None:
        if self.material_correction:
            return SourceRejectionCode.MATERIAL_OFFICIAL_CORRECTION
        if self.status != OfficialGameStatus.FINAL:
            return SourceRejectionCode.ABNORMAL_OFFICIAL_STATUS
        return None


class MarketPriceSource(Protocol):
    source_id: str

    def list_events(
        self,
        starts_at_or_after: datetime,
        starts_before: datetime,
    ) -> tuple[SourceEvent, ...]: ...

    def list_moneyline_snapshots(
        self,
        event: SourceEvent,
        observed_before: datetime,
    ) -> tuple[SourceMoneylineSnapshot, ...]: ...


class OfficialOutcomeSource(Protocol):
    source_id: str

    def get_game_outcome(
        self,
        canonical_event_id: str,
    ) -> OfficialGameOutcome | None: ...
