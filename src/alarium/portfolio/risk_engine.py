from dataclasses import dataclass
from decimal import Decimal

from alarium.config import RiskSettings
from alarium.core.decimal_utils import floor_currency
from alarium.core.enums import RejectionCode
from alarium.core.models import Forecast, PortfolioState, PriceQuote
from alarium.portfolio.exposure import remaining_event_capacity
from alarium.portfolio.kelly import fractional_kelly


@dataclass(frozen=True)
class StakeRecommendation:
    approved: bool
    raw_kelly_fraction: Decimal
    proposed_stake: Decimal
    approved_stake: Decimal
    reasons: tuple[RejectionCode, ...]


class RiskEngine:
    def __init__(self, settings: RiskSettings) -> None:
        self.settings = settings

    def recommend(
        self,
        *,
        event_id: str,
        forecast: Forecast,
        quote: PriceQuote,
        portfolio: PortfolioState,
    ) -> StakeRecommendation:
        reasons: list[RejectionCode] = []

        if portfolio.kill_switch_active:
            reasons.append(RejectionCode.KILL_SWITCH_ACTIVE)

        loss_limit = portfolio.opening_bankroll * self.settings.daily_loss_limit_fraction
        if portfolio.daily_pnl <= -loss_limit:
            reasons.append(RejectionCode.DAILY_LOSS_LIMIT)

        fraction = fractional_kelly(
            forecast.probability_lower,
            quote.net_decimal_odds,
            self.settings.kelly_multiplier,
        )
        proposed = floor_currency(portfolio.bankroll * fraction)

        position_cap = floor_currency(portfolio.bankroll * self.settings.max_position_fraction)
        if position_cap <= 0:
            reasons.append(RejectionCode.POSITION_LIMIT)

        event_capacity = floor_currency(
            remaining_event_capacity(
                bankroll=portfolio.bankroll,
                max_event_fraction=self.settings.max_event_exposure_fraction,
                current_event_exposure=portfolio.exposure_for(event_id),
            )
        )
        if event_capacity <= 0:
            reasons.append(RejectionCode.EVENT_EXPOSURE_LIMIT)

        liquidity = floor_currency(quote.available_size)
        if liquidity <= 0:
            reasons.append(RejectionCode.LIQUIDITY_TOO_LOW)

        approved = floor_currency(min(proposed, position_cap, event_capacity, liquidity))
        if approved < self.settings.min_stake:
            reasons.append(RejectionCode.BELOW_MINIMUM_STAKE)
            approved = Decimal("0")

        return StakeRecommendation(
            approved=not reasons and approved > 0,
            raw_kelly_fraction=fraction,
            proposed_stake=proposed,
            approved_stake=approved if not reasons else Decimal("0"),
            reasons=tuple(dict.fromkeys(reasons)),
        )
