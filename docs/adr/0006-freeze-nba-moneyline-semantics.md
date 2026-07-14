# ADR-0006: Freeze NBA moneyline semantics and promotion gates

- **Status:** Accepted
- **Date:** 2026-07-14

## Context

ADR-0005 selected official NBA Regular Season, pre-event, full-game, two-outcome moneyline as the
only V1 market family. Provider-neutral contracts must not begin until event eligibility,
contract equivalence, observation timing, outcome settlement, exceptional statuses, and promotion
requirements have one unambiguous definition.

## Decision

Adopt `docs/markets/nba_regular_season_moneyline.md` as the normative V1 market specification.

Ambiguous identity, season type, market rules, overtime treatment, observation timing, outcome
sets, or official status must produce rejection or manual review rather than automatic acceptance
or settlement.

Provider-neutral source contracts require a separate approval checkpoint. This decision does not
authorize provider adapters, HTTP clients, credentials, scraping, polling, model training,
arbitrage, live execution, or expansion beyond the selected market family.

## Consequences

Stage 3 is complete when this decision and the normative specification are committed. Future
provider-neutral contracts, fixtures, matching logic, reporting, and paper workflows must conform
to the specification.

A material semantic change requires an explicit decision-record update. Failed promotion gates
must preserve abstention, rejection, or manual review as valid outcomes.
