from enum import StrEnum


class Domain(StrEnum):
    SPORTS = "sports"
    POLITICS = "politics"
    WEATHER = "weather"
    ECONOMICS = "economics"
    ENTERTAINMENT = "entertainment"
    ESPORTS = "esports"
    OTHER = "other"


class MarketType(StrEnum):
    BINARY = "binary"
    MONEYLINE = "moneyline"
    SPREAD = "spread"
    TOTAL = "total"
    PROP = "prop"
    MULTI_OUTCOME = "multi_outcome"


class DecisionAction(StrEnum):
    NO_BET = "NO_BET"
    BET = "BET"
    HEDGE = "HEDGE"
    ARBITRAGE = "ARBITRAGE"


class ExecutionMode(StrEnum):
    RESEARCH = "research"
    PAPER = "paper"
    SHADOW = "shadow"
    MANUAL_APPROVAL = "manual_approval"
    LIVE_RESTRICTED = "live_restricted"


class ExecutionStatus(StrEnum):
    REJECTED = "rejected"
    PROPOSED = "proposed"
    FILLED = "filled"
    PARTIALLY_FILLED = "partially_filled"
    CANCELLED = "cancelled"


class SettlementResult(StrEnum):
    WIN = "win"
    LOSS = "loss"
    VOID = "void"
    PUSH = "push"


class RejectionCode(StrEnum):
    NO_QUOTE = "NO_QUOTE"
    QUOTE_STALE = "QUOTE_STALE"
    EVENT_STARTED = "EVENT_STARTED"
    LOW_SOURCE_QUALITY = "LOW_SOURCE_QUALITY"
    HIGH_UNCERTAINTY = "HIGH_UNCERTAINTY"
    FORECAST_STALE = "FORECAST_STALE"
    EDGE_TOO_SMALL = "EDGE_TOO_SMALL"
    KILL_SWITCH_ACTIVE = "KILL_SWITCH_ACTIVE"
    DAILY_LOSS_LIMIT = "DAILY_LOSS_LIMIT"
    POSITION_LIMIT = "POSITION_LIMIT"
    EVENT_EXPOSURE_LIMIT = "EVENT_EXPOSURE_LIMIT"
    LIQUIDITY_TOO_LOW = "LIQUIDITY_TOO_LOW"
    BELOW_MINIMUM_STAKE = "BELOW_MINIMUM_STAKE"
    LIVE_DISABLED = "LIVE_DISABLED"
    MANUAL_APPROVAL_REQUIRED = "MANUAL_APPROVAL_REQUIRED"
    JURISDICTION_NOT_ALLOWED = "JURISDICTION_NOT_ALLOWED"
    VENUE_NOT_ALLOWED = "VENUE_NOT_ALLOWED"
    RULES_MISMATCH = "RULES_MISMATCH"
    INVALID_INPUT = "INVALID_INPUT"
