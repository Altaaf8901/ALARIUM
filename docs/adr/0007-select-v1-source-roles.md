# ADR-0007: Conditionally select NBA V1 source roles

- **Status:** Accepted
- **Date:** 2026-07-14

## Context

The frozen NBA Regular Season full-game moneyline specification and the Stage 4
provider-neutral contracts require two independent price-source roles and one independent
authoritative event and outcome role before provider implementation can be considered.

Public documentation can establish candidate capabilities, but it cannot establish licensed
access, exact payload behavior, canonical identity semantics, retention rights, or contract
equivalence for ALARIUM. Missing or ambiguous evidence must remain a blocker.

## Decision

Conditionally select these roles for later licensed sample-access preflight:

1. **Price source A:** The Odds API.
2. **Price source B:** SportsDataIO Betting Odds API and historical odds offering.
3. **Authoritative event and outcome source:** Sportradar NBA API v8.

The candidate canonical event key is Sportradar's NBA league reference game identifier, not the
Sportradar GUID. Its meaning, uniqueness, and stability must be confirmed with licensed sample
data before implementation.

These selections assign audit roles only. They do not authorize an adapter, credential, HTTP
client, SDK, scraping, polling, persistence, or production ingestion.

The two price roles must use separately contracted provider pipelines. Quotes for the same
sportsbook through both aggregators remain one underlying market source and must not be counted
twice. The authoritative outcome source cannot substitute for either price role, and a price
provider's score feed cannot automatically settle an event.

Direct automated use of NBA.com, undocumented NBA website endpoints, and NBA.com scraping is not
approved. It remains blocked without explicit permission or a separately approved legal and
licensing determination.

Implementation remains fail-closed until every applicable gate in the
[NBA V1 source audit](../sources/nba_v1_source_audit.md) is evidenced and a separate adapter
implementation phase is approved.

## Consequences

Stage 5 is documentation and architecture work only.

Provider disagreements, duplicate underlying sportsbook observations, schedule conflicts,
abnormal official statuses, and corrections must be preserved as evidence rather than overwritten.
No numerical disagreement threshold is established in this decision.

Unknown licensing, payload, timestamp, rules, identity, coverage, retention, or security facts
remain blockers. The frozen
[NBA moneyline specification](../markets/nba_regular_season_moneyline.md) is unchanged.
