from datetime import datetime
from decimal import Decimal

from alarium.config import AppSettings
from alarium.core.enums import DecisionAction, RejectionCode
from alarium.core.models import Decision, Forecast, MarketSnapshot, PortfolioState
from alarium.execution.firewall import ExecutionFirewall
from alarium.portfolio.risk_engine import RiskEngine
from alarium.strategies.abstention import assess_abstention
from alarium.strategies.value import assess_value


class DecisionService:
    def __init__(self, settings: AppSettings) -> None:
        self.settings = settings
        self.firewall = ExecutionFirewall(settings)
        self.risk_engine = RiskEngine(settings.risk)

    def evaluate_value(
        self,
        *,
        market: MarketSnapshot,
        forecast: Forecast,
        portfolio: PortfolioState,
        as_of: datetime,
    ) -> Decision:
        if as_of.tzinfo is None or as_of.utcoffset() is None:
            raise ValueError("as_of must be timezone-aware")
        if market.contract_id != forecast.contract_id:
            raise ValueError("market and forecast contract IDs do not match")

        preflight_reasons: list[RejectionCode] = []
        if market.captured_at > as_of or forecast.as_of > as_of:
            preflight_reasons.append(RejectionCode.INVALID_INPUT)
        elif (as_of - forecast.as_of).total_seconds() > self.settings.risk.max_forecast_age_seconds:
            preflight_reasons.append(RejectionCode.FORECAST_STALE)

        quotes = market.quotes_for(forecast.outcome_id)
        if not quotes:
            return self._no_bet(
                market=market,
                forecast=forecast,
                reasons=tuple(dict.fromkeys([*preflight_reasons, RejectionCode.NO_QUOTE])),
            )

        quote = None
        firewall_reasons: list[RejectionCode] = []
        for candidate in quotes:
            candidate_reasons = self.firewall.check(
                market=market,
                quote=candidate,
                portfolio=portfolio,
                as_of=as_of,
            )
            if not candidate_reasons:
                quote = candidate
                break
            firewall_reasons.extend(candidate_reasons)

        if quote is None:
            best_quote = quotes[0]
            return Decision(
                snapshot_id=market.snapshot_id,
                forecast_id=forecast.forecast_id,
                event_id=market.event_id,
                contract_id=market.contract_id,
                outcome_id=forecast.outcome_id,
                action=DecisionAction.NO_BET,
                quote_id=best_quote.quote_id,
                venue_id=best_quote.venue_id,
                offered_decimal_odds=best_quote.decimal_odds,
                rejection_reasons=tuple(dict.fromkeys([*preflight_reasons, *firewall_reasons])),
            )

        reasons: list[RejectionCode] = list(preflight_reasons)
        abstention = assess_abstention(
            forecast,
            max_uncertainty_score=self.settings.risk.max_uncertainty_score,
        )
        reasons.extend(abstention.reasons)

        value = assess_value(
            forecast,
            quote,
            min_conservative_edge=self.settings.risk.min_conservative_edge,
        )
        reasons.extend(value.reasons)

        recommendation = self.risk_engine.recommend(
            event_id=market.event_id,
            forecast=forecast,
            quote=quote,
            portfolio=portfolio,
        )
        reasons.extend(recommendation.reasons)
        reasons_tuple = tuple(dict.fromkeys(reasons))

        if reasons_tuple:
            return Decision(
                snapshot_id=market.snapshot_id,
                forecast_id=forecast.forecast_id,
                event_id=market.event_id,
                contract_id=market.contract_id,
                outcome_id=forecast.outcome_id,
                action=DecisionAction.NO_BET,
                quote_id=quote.quote_id,
                venue_id=quote.venue_id,
                offered_decimal_odds=quote.decimal_odds,
                mean_net_ev=value.mean_net_ev,
                conservative_net_ev=value.conservative_net_ev,
                proposed_stake=recommendation.proposed_stake,
                approved_stake=Decimal("0"),
                rejection_reasons=reasons_tuple,
            )

        return Decision(
            snapshot_id=market.snapshot_id,
            forecast_id=forecast.forecast_id,
            event_id=market.event_id,
            contract_id=market.contract_id,
            outcome_id=forecast.outcome_id,
            action=DecisionAction.BET,
            quote_id=quote.quote_id,
            venue_id=quote.venue_id,
            offered_decimal_odds=quote.decimal_odds,
            mean_net_ev=value.mean_net_ev,
            conservative_net_ev=value.conservative_net_ev,
            proposed_stake=recommendation.proposed_stake,
            approved_stake=recommendation.approved_stake,
        )

    @staticmethod
    def _no_bet(
        *,
        market: MarketSnapshot,
        forecast: Forecast,
        reasons: tuple[RejectionCode, ...],
    ) -> Decision:
        return Decision(
            snapshot_id=market.snapshot_id,
            forecast_id=forecast.forecast_id,
            event_id=market.event_id,
            contract_id=market.contract_id,
            outcome_id=forecast.outcome_id,
            action=DecisionAction.NO_BET,
            rejection_reasons=reasons,
        )
