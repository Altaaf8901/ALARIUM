from collections.abc import Mapping
from dataclasses import dataclass
from decimal import Decimal

from alarium.core.decimal_utils import floor_currency
from alarium.core.models import PriceQuote


@dataclass(frozen=True)
class ArbitrageLeg:
    outcome_id: str
    quote_id: str
    venue_id: str
    stake: Decimal
    net_decimal_odds: Decimal


@dataclass(frozen=True)
class ArbitrageOpportunity:
    implied_probability_sum: Decimal
    total_stake: Decimal
    guaranteed_payout: Decimal
    guaranteed_profit: Decimal
    profit_fraction: Decimal
    capacity_limited: bool
    legs: tuple[ArbitrageLeg, ...]


def find_complete_set_arbitrage(
    quotes_by_outcome: Mapping[str, PriceQuote],
    *,
    total_stake: Decimal,
    min_profit_fraction: Decimal = Decimal("0"),
) -> ArbitrageOpportunity | None:
    """Detect an all-outcomes mismatch after commission, liquidity, and cent rounding."""
    if len(quotes_by_outcome) < 2:
        raise ValueError("at least two exhaustive outcomes are required")
    if total_stake <= 0:
        raise ValueError("total_stake must be positive")
    if min_profit_fraction < 0:
        raise ValueError("min_profit_fraction must be non-negative")

    currencies = {quote.currency for quote in quotes_by_outcome.values()}
    if len(currencies) != 1:
        raise ValueError("quotes must use one normalized currency")
    for outcome_id, quote in quotes_by_outcome.items():
        if quote.outcome_id != outcome_id:
            raise ValueError("quote mapping key must match quote.outcome_id")

    implied_sum = sum(
        (Decimal("1") / quote.net_decimal_odds for quote in quotes_by_outcome.values()),
        start=Decimal("0"),
    )
    if implied_sum >= Decimal("1"):
        return None

    maximum_equalized_payout = min(
        quote.available_size * quote.net_decimal_odds for quote in quotes_by_outcome.values()
    )
    maximum_total_stake = maximum_equalized_payout * implied_sum
    effective_total_stake = min(total_stake, maximum_total_stake)
    capacity_limited = effective_total_stake < total_stake
    if effective_total_stake <= 0:
        return None

    target_payout = effective_total_stake / implied_sum
    legs = tuple(
        ArbitrageLeg(
            outcome_id=outcome_id,
            quote_id=quote.quote_id,
            venue_id=quote.venue_id,
            stake=floor_currency(target_payout / quote.net_decimal_odds),
            net_decimal_odds=quote.net_decimal_odds,
        )
        for outcome_id, quote in sorted(quotes_by_outcome.items())
    )
    if any(leg.stake <= 0 for leg in legs):
        return None

    rounded_total_stake = sum((leg.stake for leg in legs), start=Decimal("0"))
    guaranteed_payout = min(leg.stake * leg.net_decimal_odds for leg in legs)
    guaranteed_profit = guaranteed_payout - rounded_total_stake
    if guaranteed_profit <= 0:
        return None
    profit_fraction = guaranteed_profit / rounded_total_stake
    if profit_fraction < min_profit_fraction:
        return None

    return ArbitrageOpportunity(
        implied_probability_sum=implied_sum,
        total_stake=rounded_total_stake,
        guaranteed_payout=guaranteed_payout,
        guaranteed_profit=guaranteed_profit,
        profit_fraction=profit_fraction,
        capacity_limited=capacity_limited,
        legs=legs,
    )
