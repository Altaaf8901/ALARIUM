from datetime import datetime, timedelta

from alarium.config import AppSettings
from alarium.core.enums import RejectionCode
from alarium.core.models import MarketSnapshot, PortfolioState, PriceQuote
from alarium.execution.firewall import ExecutionFirewall


def test_firewall_rejects_stale_quote(
    settings: AppSettings,
    market: MarketSnapshot,
    quote: PriceQuote,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    stale = quote.model_copy(update={"received_at": now - timedelta(minutes=5)})
    stale_market = market.model_copy(update={"quotes": (stale,)})
    reasons = ExecutionFirewall(settings).check(
        market=stale_market,
        quote=stale,
        portfolio=portfolio,
        as_of=now,
    )
    assert RejectionCode.QUOTE_STALE in reasons


def test_firewall_accepts_fresh_paper_quote(
    settings: AppSettings,
    market: MarketSnapshot,
    quote: PriceQuote,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    reasons = ExecutionFirewall(settings).check(
        market=market,
        quote=quote,
        portfolio=portfolio,
        as_of=now,
    )
    assert reasons == ()


def test_live_mode_requires_explicit_enablement_and_allowlists(
    market: MarketSnapshot,
    quote: PriceQuote,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    from alarium.config import ExecutionSettings
    from alarium.core.enums import ExecutionMode

    live_settings = AppSettings(
        execution=ExecutionSettings(
            mode=ExecutionMode.LIVE_RESTRICTED,
            live_enabled=False,
            require_manual_approval=True,
        )
    )
    reasons = ExecutionFirewall(live_settings).check(
        market=market,
        quote=quote,
        portfolio=portfolio,
        as_of=now,
    )
    assert RejectionCode.LIVE_DISABLED in reasons
    assert RejectionCode.JURISDICTION_NOT_ALLOWED in reasons
    assert RejectionCode.VENUE_NOT_ALLOWED in reasons
    assert RejectionCode.MANUAL_APPROVAL_REQUIRED in reasons
