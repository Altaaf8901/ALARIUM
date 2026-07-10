import re
import unicodedata


def canonical_label(value: str) -> str:
    """Normalize an external label for candidate matching, not final identity."""
    ascii_value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    lowered = ascii_value.casefold()
    return re.sub(r"[^a-z0-9]+", " ", lowered).strip()
