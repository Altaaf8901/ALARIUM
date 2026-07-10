from datetime import datetime

from alarium.core.models import MarketSnapshot


def validate_point_in_time(snapshot: MarketSnapshot, as_of: datetime) -> tuple[str, ...]:
    """Return temporal violations that would make a historical replay invalid."""
    violations: list[str] = []
    if snapshot.captured_at > as_of:
        violations.append("snapshot captured after replay cutoff")
    for quote in snapshot.quotes:
        if quote.received_at > as_of:
            violations.append(f"quote {quote.quote_id} received after replay cutoff")
    return tuple(violations)
