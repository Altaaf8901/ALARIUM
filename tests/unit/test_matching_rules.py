from datetime import UTC, datetime, timedelta

from alarium.markets.matching import EventIdentity, candidate_match
from alarium.markets.rules import rules_are_equivalent, rules_hash


def test_rules_hash_normalizes_case_and_whitespace() -> None:
    assert rules_are_equivalent(" Team A wins. ", "team a   wins.")
    assert len(rules_hash("settlement rule")) == 64


def test_candidate_match_normalizes_labels_and_start_tolerance() -> None:
    start = datetime(2026, 7, 10, 20, 0, tzinfo=UTC)
    left = EventIdentity(("São Paulo", "Team B"), start, "sports")
    right = EventIdentity(("team-b", "Sao Paulo"), start + timedelta(minutes=3), "sports")
    assert candidate_match(left, right)
    late = EventIdentity(right.participant_labels, start + timedelta(minutes=10), "sports")
    assert not candidate_match(left, late)
