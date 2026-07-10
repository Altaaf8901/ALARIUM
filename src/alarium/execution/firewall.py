from datetime import datetime

from alarium.config import AppSettings
from alarium.core.enums import ExecutionMode, RejectionCode
from alarium.core.models import MarketSnapshot, PortfolioState, PriceQuote


class ExecutionFirewall:
    def __init__(self, settings: AppSettings) -> None:
        self.settings = settings

    def check(
        self,
        *,
        market: MarketSnapshot,
        quote: PriceQuote,
        portfolio: PortfolioState,
        as_of: datetime,
    ) -> tuple[RejectionCode, ...]:
        reasons: list[RejectionCode] = []
        risk = self.settings.risk
        execution = self.settings.execution

        if portfolio.kill_switch_active:
            reasons.append(RejectionCode.KILL_SWITCH_ACTIVE)
        if as_of >= market.event_start_at:
            reasons.append(RejectionCode.EVENT_STARTED)
        quote_age = (as_of - quote.received_at).total_seconds()
        if quote_age < 0 or quote_age > risk.max_quote_age_seconds:
            reasons.append(RejectionCode.QUOTE_STALE)
        if market.source_quality < risk.min_source_quality:
            reasons.append(RejectionCode.LOW_SOURCE_QUALITY)

        if execution.mode == ExecutionMode.LIVE_RESTRICTED:
            if not execution.live_enabled:
                reasons.append(RejectionCode.LIVE_DISABLED)
            if market.jurisdiction not in execution.allowed_jurisdictions:
                reasons.append(RejectionCode.JURISDICTION_NOT_ALLOWED)
            if quote.venue_id not in execution.allowed_venues:
                reasons.append(RejectionCode.VENUE_NOT_ALLOWED)
            if execution.require_manual_approval:
                reasons.append(RejectionCode.MANUAL_APPROVAL_REQUIRED)

        return tuple(dict.fromkeys(reasons))
