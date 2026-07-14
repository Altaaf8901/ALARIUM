# Data contracts

## MarketSnapshot

Represents exactly what ALARIUM knew at a point in time. It includes event and contract IDs,
domain, market type, outcomes, quotes, event start time, jurisdiction, source quality, and a
hash of the settlement rules.

## PriceQuote

A quote is venue- and outcome-specific. Required fields include decimal odds, available size,
commission, observation time, receive time, and currency. Net odds assume commission is paid
on positive winnings:

```text
net_decimal_odds = 1 + (decimal_odds - 1) × (1 - commission_rate)
```

## Forecast

A forecast contains mean, lower, and upper probabilities, the market baseline probability,
model/feature versions, training cutoff, uncertainty score, and explanation codes.

## Decision

A decision records the proposed action, quote, mean and conservative expected values, proposed
and approved stake, rejection reasons, and references to the forecast and market snapshot.

## Temporal requirements

- `observed_at`: source event time.
- `received_at`: time ALARIUM first received the record.
- `as_of`: forecasting cutoff.
- `trained_through`: latest event available to model training.
- `created_at`: decision production time.

Backtests must query by `received_at`, not by the final corrected state of a source.

## Provider-neutral market-source contracts

`src/alarium/data/source_contracts.py` defines the accepted normalized boundary between future
source adapters and ALARIUM's canonical NBA moneyline workflow.

- `SourceEvent` freezes NBA Regular Season, non-NBA-Cup, pre-event event identity.
- `SourceMoneylineSnapshot` requires full-game moneyline scope, explicit overtime inclusion,
  exactly two unique team outcomes, point-in-time timestamps, rules lineage, and provenance.
- `SourceMoneylineObservation` verifies that a snapshot and event describe the same source event,
  canonical NBA game, schedule observation, and participating teams.
- `OfficialGameOutcome` distinguishes automatically resolvable official finals from abnormal
  statuses and material corrections that require review.
- `SourceRejectionCode` preserves the semantic distinctions frozen by the market specification.
- `MarketPriceSource` and `OfficialOutcomeSource` are structural protocols for future adapters.

These contracts contain no HTTP behavior, provider SDK, credential, scraping, polling, database
write, or live execution. Provider-specific payloads must be normalized outside this boundary.
Raw licensed responses remain prohibited from Git; tests use representative synthetic records.
