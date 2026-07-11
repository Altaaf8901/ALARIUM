"""Stable exceptions raised by ledger implementations."""


class LedgerError(Exception):
    """Base class for persistence-ledger failures."""


class LedgerConflictError(LedgerError, ValueError):
    """Raised when an append would overwrite an immutable identifier."""


class LedgerUnavailableError(LedgerError):
    """Raised when a configured ledger backend cannot be reached."""
