import hashlib
import re


def normalize_rules(rules_text: str) -> str:
    return re.sub(r"\s+", " ", rules_text).strip().casefold()


def rules_hash(rules_text: str) -> str:
    normalized = normalize_rules(rules_text)
    if not normalized:
        raise ValueError("rules text must not be empty")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def rules_are_equivalent(left_text: str, right_text: str) -> bool:
    return rules_hash(left_text) == rules_hash(right_text)
