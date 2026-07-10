from uuid import uuid4


def new_id(prefix: str) -> str:
    """Return a sortable-enough, human-identifiable random identifier."""
    normalized = prefix.strip().lower().replace(" ", "_")
    if not normalized:
        raise ValueError("prefix must not be empty")
    return f"{normalized}_{uuid4().hex}"
