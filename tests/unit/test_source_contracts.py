from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from alarium.data.source_contracts import (
    MarketPriceSource,
    OfficialGameOutcome,
    OfficialGameStatus,
    OfficialOutcomeSource,
    SourceEvent,
    SourceEventStatus,
    SourceMarketStatus,
    SourceMoneylineObservation,
    SourceMoneylineOutcome,
    SourceMoneylineSnapshot,
    SourceRejectionCode,
)


def _event() -> SourceEvent:
    observed_at = datetime(2026, 1, 15, 20, 0, tzinfo=UTC)
    return SourceEvent(
        source_id="synthetic-price-source",
        provider_event_id="provider-event-1",
        canonical_event_id="nba-game-1",
        event_status=SourceEventStatus.SCHEDULED,
        home_team_id="nba-team-home",
        away_team_id="nba-team-away",
        scheduled_start_at=observed_at + timedelta(hours=2),
        observed_at=observed_at,
        received_at=observed_at + timedelta(seconds=1),
    )


def _snapshot(event: SourceEvent) -> SourceMoneylineSnapshot:
    observed_at = event.observed_at + timedelta(minutes=5)
    return SourceMoneylineSnapshot(
        source_id=event.source_id,
        provider_event_id=event.provider_event_id,
        provider_market_id="provider-market-1",
        canonical_event_id=event.canonical_event_id,
        market_status=SourceMarketStatus.PRE_EVENT,
        includes_overtime=True,
        scheduled_start_at=event.scheduled_start_at,
        observed_at=observed_at,
        received_at=observed_at + timedelta(seconds=1),
        rules_ref="synthetic-rules-v1",
        provenance="synthetic-fixture-v1",
        outcomes=(
            SourceMoneylineOutcome(
                provider_outcome_id="provider-home",
                team_id=event.home_team_id,
                decimal_odds=Decimal("1.80"),
            ),
            SourceMoneylineOutcome(
                provider_outcome_id="provider-away",
                team_id=event.away_team_id,
                decimal_odds=Decimal("2.10"),
            ),
        ),
    )


def _final_outcome(event: SourceEvent) -> OfficialGameOutcome:
    observed_at = event.scheduled_start_at + timedelta(hours=3)
    return OfficialGameOutcome(
        source_id="synthetic-official-source",
        canonical_event_id=event.canonical_event_id,
        status=OfficialGameStatus.FINAL,
        home_team_id=event.home_team_id,
        away_team_id=event.away_team_id,
        home_score=112,
        away_score=108,
        winner_team_id=event.home_team_id,
        observed_at=observed_at,
        received_at=observed_at + timedelta(seconds=1),
    )


def test_source_event_is_frozen_to_selected_v1_scope() -> None:
    event = _event()

    assert event.league == "nba"
    assert event.season_type == "regular_season"
    assert event.is_nba_cup is False


def test_source_event_rejects_same_team_on_both_sides() -> None:
    event = _event()

    with pytest.raises(
        ValidationError,
        match="home_team_id and away_team_id must differ",
    ):
        SourceEvent.model_validate(
            {
                **event.model_dump(),
                "away_team_id": event.home_team_id,
            }
        )


def test_source_event_rejects_nba_cup_event() -> None:
    event = _event()

    with pytest.raises(ValidationError):
        SourceEvent.model_validate(
            {
                **event.model_dump(),
                "is_nba_cup": True,
            }
        )


def test_source_event_rejects_non_regular_season() -> None:
    event = _event()

    with pytest.raises(ValidationError):
        SourceEvent.model_validate(
            {
                **event.model_dump(),
                "season_type": "playoffs",
            }
        )


def test_source_event_rejects_non_scheduled_status() -> None:
    event = _event()

    with pytest.raises(ValidationError, match="event_status must be scheduled"):
        SourceEvent.model_validate(
            {
                **event.model_dump(),
                "event_status": SourceEventStatus.IN_PROGRESS,
            }
        )


def test_source_rejection_codes_match_frozen_semantic_categories() -> None:
    assert {code.value for code in SourceRejectionCode} == {
        "UNVERIFIED_EVENT_ID",
        "INELIGIBLE_SEASON_TYPE",
        "INELIGIBLE_NBA_CUP_EVENT",
        "INVALID_OUTCOME_SET",
        "MARKET_NOT_FULL_GAME",
        "OVERTIME_NOT_CONFIRMED",
        "NOT_PRE_EVENT",
        "AMBIGUOUS_EVENT_MATCH",
        "INCOMPLETE_SOURCE_SNAPSHOT",
        "ABNORMAL_OFFICIAL_STATUS",
        "MATERIAL_OFFICIAL_CORRECTION",
        "MANUAL_REVIEW_REQUIRED",
    }


def test_source_snapshot_accepts_complete_pre_event_moneyline() -> None:
    event = _event()
    snapshot = _snapshot(event)
    observation = SourceMoneylineObservation(
        event=event,
        snapshot=snapshot,
    )

    assert observation.snapshot.market_type == "moneyline"
    assert observation.snapshot.market_scope == "full_game"
    assert {outcome.team_id for outcome in observation.snapshot.outcomes} == {
        event.home_team_id,
        event.away_team_id,
    }


@pytest.mark.parametrize(
    ("update", "message"),
    [
        (
            {"market_status": SourceMarketStatus.LIVE},
            "market_status must be pre_event",
        ),
        (
            {"includes_overtime": False},
            "includes_overtime must be true",
        ),
    ],
)
def test_source_snapshot_rejects_ineligible_market_semantics(
    update: dict[str, object],
    message: str,
) -> None:
    snapshot = _snapshot(_event())

    with pytest.raises(ValidationError, match=message):
        SourceMoneylineSnapshot.model_validate(
            {
                **snapshot.model_dump(),
                **update,
            }
        )


def test_source_snapshot_rejects_incomplete_outcome_set() -> None:
    snapshot = _snapshot(_event())

    with pytest.raises(ValidationError):
        SourceMoneylineSnapshot.model_validate(
            {
                **snapshot.model_dump(),
                "outcomes": [snapshot.outcomes[0]],
            }
        )


def test_source_snapshot_rejects_quote_at_scheduled_start() -> None:
    snapshot = _snapshot(_event())

    with pytest.raises(
        ValidationError,
        match="observed_at must be earlier than scheduled_start_at",
    ):
        SourceMoneylineSnapshot.model_validate(
            {
                **snapshot.model_dump(),
                "observed_at": snapshot.scheduled_start_at,
                "received_at": snapshot.scheduled_start_at,
            }
        )


def test_source_observation_rejects_mismatched_team_outcomes() -> None:
    event = _event()
    snapshot = _snapshot(event)
    mismatched_snapshot = SourceMoneylineSnapshot.model_validate(
        {
            **snapshot.model_dump(),
            "outcomes": [
                snapshot.outcomes[0],
                SourceMoneylineOutcome(
                    provider_outcome_id="provider-other",
                    team_id="nba-team-other",
                    decimal_odds=Decimal("2.20"),
                ),
            ],
        }
    )

    with pytest.raises(
        ValidationError,
        match="snapshot outcomes must match event teams",
    ):
        SourceMoneylineObservation(
            event=event,
            snapshot=mismatched_snapshot,
        )


def test_official_final_outcome_is_automatically_resolvable() -> None:
    outcome = _final_outcome(_event())

    assert outcome.automatic_resolution_eligible is True
    assert outcome.review_code is None


def test_official_final_outcome_rejects_winner_score_mismatch() -> None:
    outcome = _final_outcome(_event())

    with pytest.raises(
        ValidationError,
        match="winner_team_id does not match official final scores",
    ):
        OfficialGameOutcome.model_validate(
            {
                **outcome.model_dump(),
                "winner_team_id": outcome.away_team_id,
            }
        )


@pytest.mark.parametrize(
    "status",
    [
        OfficialGameStatus.POSTPONED,
        OfficialGameStatus.CANCELLED,
        OfficialGameStatus.SUSPENDED,
        OfficialGameStatus.FORFEIT,
        OfficialGameStatus.ABANDONED,
        OfficialGameStatus.NO_CONTEST,
        OfficialGameStatus.CORRECTED,
        OfficialGameStatus.UNKNOWN,
    ],
)
def test_abnormal_official_status_requires_review(
    status: OfficialGameStatus,
) -> None:
    event = _event()
    observed_at = event.scheduled_start_at + timedelta(hours=1)
    outcome = OfficialGameOutcome(
        source_id="synthetic-official-source",
        canonical_event_id=event.canonical_event_id,
        status=status,
        home_team_id=event.home_team_id,
        away_team_id=event.away_team_id,
        observed_at=observed_at,
        received_at=observed_at + timedelta(seconds=1),
    )

    assert outcome.automatic_resolution_eligible is False
    assert outcome.review_code == SourceRejectionCode.ABNORMAL_OFFICIAL_STATUS


def test_material_official_correction_requires_review() -> None:
    outcome = OfficialGameOutcome.model_validate(
        {
            **_final_outcome(_event()).model_dump(),
            "material_correction": True,
        }
    )

    assert outcome.automatic_resolution_eligible is False
    assert outcome.review_code == SourceRejectionCode.MATERIAL_OFFICIAL_CORRECTION


class _SyntheticPriceSource:
    source_id = "synthetic-price-source"

    def __init__(
        self,
        event: SourceEvent,
        snapshot: SourceMoneylineSnapshot,
    ) -> None:
        self._event = event
        self._snapshot = snapshot

    def list_events(
        self,
        starts_at_or_after: datetime,
        starts_before: datetime,
    ) -> tuple[SourceEvent, ...]:
        if starts_at_or_after <= self._event.scheduled_start_at < starts_before:
            return (self._event,)
        return ()

    def list_moneyline_snapshots(
        self,
        event: SourceEvent,
        observed_before: datetime,
    ) -> tuple[SourceMoneylineSnapshot, ...]:
        if (
            event.canonical_event_id == self._event.canonical_event_id
            and self._snapshot.observed_at < observed_before
        ):
            return (self._snapshot,)
        return ()


class _SyntheticOutcomeSource:
    source_id = "synthetic-official-source"

    def __init__(self, outcome: OfficialGameOutcome) -> None:
        self._outcome = outcome

    def get_game_outcome(
        self,
        canonical_event_id: str,
    ) -> OfficialGameOutcome | None:
        if canonical_event_id == self._outcome.canonical_event_id:
            return self._outcome
        return None


def test_protocols_accept_structural_synthetic_sources() -> None:
    event = _event()
    snapshot = _snapshot(event)
    outcome = _final_outcome(event)

    price_source: MarketPriceSource = _SyntheticPriceSource(event, snapshot)
    outcome_source: OfficialOutcomeSource = _SyntheticOutcomeSource(outcome)

    assert price_source.list_events(
        event.observed_at,
        event.scheduled_start_at + timedelta(seconds=1),
    ) == (event,)
    assert price_source.list_moneyline_snapshots(
        event,
        event.scheduled_start_at,
    ) == (snapshot,)
    assert outcome_source.get_game_outcome(event.canonical_event_id) == outcome
    assert outcome_source.get_game_outcome("missing-game") is None
