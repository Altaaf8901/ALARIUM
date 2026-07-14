# ADR-0005: Select NBA regular-season full-game moneyline for V1

- **Status:** Accepted
- **Date:** 2026-07-14

## Context

V1 requires one narrowly bounded, pre-event binary market family before data-source or model work
begins. The selection must support authoritative event identity, two-outcome settlement,
independent outcome verification, point-in-time price research, calibration, and deterministic
paper execution without expanding into multiple leagues or market types.

This selection is a scope decision. It is not a legal approval, provider commitment, or
authorization to build ingestion or live-execution infrastructure.

## Audit

- **Scope containment:** One league, one season type, one pre-event market, and one full-game
  horizon.
- **Outcome structure:** Exactly the two participating NBA teams. Normal settlement follows the
  official winner after all required overtime.
- **Independent outcome source:** Official NBA schedule, game status, and final score are the
  intended future authority for event identity and outcomes.
- **Price-source feasibility:** The Odds API and SportsDataIO Betting Odds API and historical Vault
  are candidates for later evaluation. Neither provider is selected or integrated by this
  decision.
- **Ambiguity controls:** Events without authoritative NBA identity, contracts without express
  overtime inclusion, and abnormal official statuses are outside automatic resolution.
- **Safety boundary:** Research and paper execution only. No credentials, HTTP clients, provider
  SDKs, scraping, polling, real-money integration, or live execution are authorized.

## Decision

Select exactly this V1 market family:

- **League:** NBA only.
- **Season type:** Official NBA Regular Season only.
- **Market:** Full-game moneyline or team-to-win.
- **Outcomes:** Exactly the two participating NBA teams.
- **Settlement:** Official winner after all required overtime.
- **Observation window:** Pre-event only.
- **Use:** Research and paper execution only.

Explicitly exclude:

- Preseason, Summer League, Play-In, Playoffs, All-Star, and exhibition games.
- NBA Cup-labelled events during the initial scope.
- Live or in-play markets, regulation-only winner markets, quarters, and halves.
- Spreads, totals, props, futures, parlays, alternate lines, and derivative markets.
- Events without authoritative NBA identity.
- Contracts that do not expressly include overtime.

Do not automatically resolve forfeits, abandoned games, no contests, or material official
corrections. Stage 3 must define canonical semantics and manual handling for those cases before
provider-neutral source contracts begin.

## Consequences

The first V1 roadmap item is complete. Stage 3 is the next milestone and must freeze market
semantics and promotion gates before any provider-neutral code begins.

The named price providers and official NBA outcome source remain feasibility candidates only. This
decision adds no HTTP client, vendor adapter, provider SDK, API key, credential, scraping,
polling, model training, arbitrage implementation, multi-market expansion, or live execution.
