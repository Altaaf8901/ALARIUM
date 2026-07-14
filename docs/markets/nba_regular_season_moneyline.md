# NBA Regular Season full-game moneyline specification

- **Status:** Frozen for V1 provider-neutral design
- **Decision record:** [ADR-0006](../adr/0006-freeze-nba-moneyline-semantics.md)
- **Market selection:** [ADR-0005](../adr/0005-select-nba-regular-season-moneyline.md)

## 1. Purpose

This document is the normative semantic contract for the first ALARIUM V1 market family. It
defines eligibility, event identity, market equivalence, pre-event observation, outcome
settlement, exceptional-status handling, rejection behavior, and promotion gates.

This specification authorizes research and deterministic paper execution only. It does not
authorize vendor integration or live execution.

## 2. Normative language

The terms **must**, **must not**, **required**, and **prohibited** are binding for V1. When required
evidence is absent, inconsistent, stale, or ambiguous, the system must reject, abstain, or require
manual review. It must not infer eligibility or settlement optimistically.

## 3. Canonical scope

An eligible event must satisfy every condition below:

- The league is the NBA.
- The event has an authoritative official NBA game identity.
- The season type is official NBA Regular Season.
- The event has exactly two participating NBA teams.
- The selected market is pre-event full-game moneyline or team-to-win.
- The contract expressly includes all required overtime.
- The intended use is research or paper execution.

The following are excluded:

- Preseason.
- Summer League.
- Play-In.
- Playoffs.
- All-Star and exhibition games.
- NBA Cup-labelled events during the initial V1 scope.
- Live or in-play markets.
- Regulation-only winner markets.
- Quarters and halves.
- Spreads, totals, props, futures, parlays, alternate lines, and derivatives.
- Events without authoritative official NBA identity.
- Contracts without explicit overtime inclusion.

An event or contract failing any condition is outside the V1 family.

## 4. Canonical event identity

The authoritative official NBA game identifier is the canonical event key.

Provider event identifiers are aliases and must not replace the canonical key. A provider event
may map to the canonical event only when all required identity evidence agrees:

- Official NBA game identifier.
- Home-team identity.
- Away-team identity.
- Official season type.
- Scheduled start timestamp.
- Event status sufficient for the requested operation.

Team names, abbreviations, city labels, or approximate start times alone are insufficient.
Ambiguous, conflicting, or many-to-one mappings must not be accepted automatically.

Fuzzy matching may assist manual investigation but must not produce an accepted mapping without
deterministic corroboration.

## 5. Schedule changes and event continuity

A postponement, reschedule, relocation, or material official schedule correction requires the
event mapping and quote eligibility to be revalidated.

Historical timestamps and prior schedule observations must remain append-only. They must not be
rewritten to make an earlier quote appear eligible under a later schedule.

If continuity of event identity or market equivalence cannot be demonstrated, the event requires
manual review and must not be automatically settled.

## 6. Canonical market contract

The canonical contract asks which of the two participating NBA teams will be the official
full-game winner after all required overtime.

The outcome set must contain exactly two mutually exclusive team outcomes:

- Official home-team identity.
- Official away-team identity.

Home and away designation is event metadata, not the settlement rule. Settlement follows the
official winning team.

A source market is equivalent only when its published rules establish all of the following:

- It represents the full game.
- It includes all required overtime.
- It resolves to one of the two participating teams.
- It is not a regulation-only, period, derivative, or multi-leg contract.
- Its void and exceptional-status rules are available for reconciliation.

A label such as `moneyline`, `winner`, or `team to win` is not sufficient by itself. Missing or
ambiguous rules require rejection.

## 7. Pre-event observation

Every source quote must preserve a source observation timestamp in UTC.

A quote is pre-event eligible only when:

- Its observation timestamp is earlier than the authoritative scheduled start known at that time.
- The source does not classify the market as live, in-play, started, suspended, or closed.
- The event identity and market contract have already passed eligibility checks.
- The timestamp and source lineage are sufficiently precise for point-in-time reconstruction.

A quote at or after the scheduled start is ineligible even when the actual tipoff was delayed.

A quote marked live or in-play is ineligible even when its timestamp precedes the scheduled start.

Missing, contradictory, or low-precision timing evidence requires rejection. A later schedule
change does not retroactively rewrite the original eligibility decision.

## 8. Quote and snapshot semantics

A complete source snapshot must represent both team outcomes from the same source market and
observation context.

The snapshot must preserve enough lineage to reconstruct:

- Source identity.
- Provider event and market identifiers.
- Canonical official NBA game identifier.
- Observation timestamp.
- Both outcome identities.
- Both quoted prices.
- Market status.
- Applicable rules or rules-version reference.
- Ingestion or fixture provenance.

A one-sided quote, mixed-market pair, mismatched event pair, or pair assembled across incompatible
observation contexts is incomplete and must not be treated as a two-outcome snapshot.

Provider prices are source observations. De-vigged probabilities, consensus values, and model
outputs are derived records and must not overwrite source observations.

Raw licensed provider responses must not be committed to Git. Tests and documentation must use
representative synthetic fixtures or data expressly permitted for redistribution.

## 9. Normal outcome settlement

Automatic normal settlement requires:

- The authoritative official NBA game identity.
- An official final game status.
- Official final scores.
- A unique winning team.
- Confirmation that the event remained within the selected V1 scope.

The team with the higher official final score after all required overtime is the winning outcome.

A normal eligible game cannot settle as a draw. A tied or internally inconsistent final record
requires manual review.

## 10. Exceptional statuses and corrections

The following must not be automatically resolved:

- Forfeit.
- Abandoned game.
- No contest.
- Suspended game without an accepted final result.
- Cancellation.
- Unresolved postponement or reschedule.
- Missing or conflicting official final status.
- Material official score or winner correction.
- Any status whose effect on the source contract is not reconciled.

These cases require manual review and explicit evidence. No automatic assumption of win, loss,
void, push, or cancellation is permitted.

Historical forecasts, decisions, orders, receipts, settlements, and source observations remain
append-only. A correction process must not overwrite historical evidence.

## 11. Canonical rejection and review categories

Future provider-neutral contracts and validation logic must be able to distinguish at least these
semantic outcomes:

- `UNVERIFIED_EVENT_ID`
- `INELIGIBLE_SEASON_TYPE`
- `INELIGIBLE_NBA_CUP_EVENT`
- `INVALID_OUTCOME_SET`
- `MARKET_NOT_FULL_GAME`
- `OVERTIME_NOT_CONFIRMED`
- `NOT_PRE_EVENT`
- `AMBIGUOUS_EVENT_MATCH`
- `INCOMPLETE_SOURCE_SNAPSHOT`
- `ABNORMAL_OFFICIAL_STATUS`
- `MATERIAL_OFFICIAL_CORRECTION`
- `MANUAL_REVIEW_REQUIRED`

These labels define required distinctions, not a mandatory implementation type or storage schema.

## 12. Promotion gates

All gates are fail-closed. Failure, uncertainty, or missing evidence blocks promotion.

### Gate 1 — Scope and semantic approval

- ADR-0005 and ADR-0006 are accepted.
- This specification is the reviewed normative source.
- Any material semantic change receives an explicit decision-record update.

### Gate 2 — Separate code authorization

- A separate approval checkpoint occurs after Stage 3.
- Provider-neutral source contracts are not added before that approval.
- No vendor adapter, HTTP client, SDK, credential, scraping, or polling is included.

### Gate 3 — Independent source design

Future design must identify:

- Two independent price-source roles.
- One independent authoritative official NBA outcome source.
- Documented source independence and conflict handling.
- Licensing and redistribution constraints.

Candidate providers named in ADR-0005 remain feasibility candidates only.

### Gate 4 — Deterministic identity and matching

Before promotion beyond contracts:

- Canonical official NBA game identity is mandatory.
- Provider aliases map deterministically.
- Duplicate, collision, reschedule, and ambiguous-match cases are tested.
- No fuzzy match is automatically accepted without corroboration.

### Gate 5 — Point-in-time lineage

Every accepted quote must preserve:

- Source observation time in UTC.
- Canonical event identity.
- Provider event and market identity.
- Market status.
- Outcome identities and prices.
- Rules or rules-version evidence.
- Provenance sufficient for replay and audit.

### Gate 6 — Contract-equivalence enforcement

Before a quote enters research or paper evaluation:

- Full-game scope is confirmed.
- Overtime inclusion is explicit.
- Exactly two team outcomes are confirmed.
- Regulation-only and derivative markets are rejected.
- Exceptional-status rules are available for reconciliation.

### Gate 7 — Data-quality controls

Validation must cover:

- Missing or duplicated outcomes.
- Invalid or non-finite prices.
- Stale or contradictory timestamps.
- Duplicate snapshots and replay behavior.
- Event and team identity conflicts.
- Source disagreement and unexplained outliers.
- Missing rules evidence.
- Schedule changes and abnormal statuses.

### Gate 8 — Append-only paper workflow

- Source observations and downstream records remain append-only.
- Paper execution remains deterministic.
- Rejection, abstention, and manual review remain normal outcomes.
- No real-money integration or live execution exists.

### Gate 9 — Validation evidence

Before any strategy promotion:

- Point-in-time datasets are documented.
- Calibration and coverage are measured.
- Proper scoring is reported.
- A locked holdout or walk-forward protocol is defined.
- Required paper-sample duration and interruption rules are documented.
- Model cards and failure modes are reviewed.

This gate does not authorize model training during Stage 3.

### Gate 10 — Safety and security

- Packaged execution mode remains `paper`.
- Packaged `live_enabled` remains `false`.
- Manual approval remains enabled.
- Credentials remain outside the repository.
- Repository validation, secret scanning, and dependency auditing pass.
- Raw licensed provider payloads are not committed.

### Gate 11 — Final promotion decision

Passing technical checks does not automatically authorize a later stage. Each implementation or
promotion boundary requires an explicit approval decision.

## 13. Stage 3 implementation boundary

Stage 3 changes documentation only.

It adds no:

- Provider-neutral Python contracts.
- Provider-specific adapter.
- HTTP client or SDK.
- API key or credential.
- Scraping or polling.
- Production data ingestion.
- Model training.
- Arbitrage implementation.
- Multi-market expansion.
- Real-money or live execution.

Provider-neutral source contracts may begin only after the separate post-Stage-3 approval
checkpoint.
