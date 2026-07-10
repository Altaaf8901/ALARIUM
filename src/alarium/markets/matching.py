from dataclasses import dataclass
from datetime import datetime, timedelta

from alarium.data.normalize import canonical_label


@dataclass(frozen=True)
class EventIdentity:
    participant_labels: tuple[str, ...]
    starts_at: datetime
    domain: str


def candidate_match(
    left: EventIdentity,
    right: EventIdentity,
    *,
    start_tolerance: timedelta = timedelta(minutes=5),
) -> bool:
    """Generate a candidate pair; settlement rules still require separate verification."""
    left_labels = {canonical_label(label) for label in left.participant_labels}
    right_labels = {canonical_label(label) for label in right.participant_labels}
    return (
        left.domain == right.domain
        and left_labels == right_labels
        and abs(left.starts_at - right.starts_at) <= start_tolerance
    )
