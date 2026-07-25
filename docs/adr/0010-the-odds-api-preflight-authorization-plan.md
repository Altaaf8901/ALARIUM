# ADR-0010: Define The Odds API v4 preflight authorization plan

## 1. Title, status, date, and normative links

- **Status:** Proposed
- **Date:** 2026-07-22
- **Stage:** 6C — The Odds API v4 Price-Source A Preflight Authorization Package
- **Source-role decision:** [ADR-0007](0007-select-v1-source-roles.md)
- **General preflight decision:** [ADR-0008](0008-provider-preflight-readiness.md)
- **Authoritative-source planning decision:**
  [ADR-0009](0009-sportradar-preflight-authorization-plan.md)
- **General operating policy:**
  [Provider-preflight policy](../sources/provider_preflight_policy.md)
- **Current source audit:** [NBA V1 source-role audit](../sources/nba_v1_source_audit.md)
- **Frozen market semantics:**
  [NBA Regular Season full-game moneyline specification](../markets/nba_regular_season_moneyline.md)
- **Provider-neutral contract documentation:** [Data contracts](../DATA_CONTRACTS.md)
- **Provider-neutral contract implementation:**
  [`source_contracts.py`](../../src/alarium/data/source_contracts.py)

This ADR approves a provider-specific authorization plan only. It does not authorize active
provider preflight, provider access, manifest execution, or implementation.

## 2. Context and dependency on ADR-0007 through ADR-0009

ADR-0007 conditionally assigned The Odds API to Price Source A, SportsDataIO to the independent
Price Source B role, and Sportradar to the authoritative event and outcome role. Those assignments
are candidates for later licensed preflight, not findings that any provider is licensed,
compatible, or ready to implement.

ADR-0008 and the provider-preflight policy established the general fail-closed procedure for
credentials, commercial documents, confidential evidence, raw responses, redacted evidence
summaries, synthetic fixtures, incident response, retention, deletion, and the boundary before
adapter implementation. Stage 6A did not activate a provider or close provider-specific gates.

ADR-0009 then defined the Sportradar NBA API v8 authorization package because authoritative NBA
identity, participants, event eligibility, schedule continuity, official status, finality,
outcomes, and corrections must be established before price-provider aliases can be matched or a
game can be settled. Sportradar remains unauthorized, its manifest remains unexecuted, and its
provider-specific gates remain open.

Stage 6C applies those inherited decisions to the conditional Price Source A role. It defines the
questions, evidence boundaries, bounded future request design, and fail-closed controls that HQ
could separately authorize later. It does not begin active The Odds API preflight.

## 3. Bounded Price Source A role

The Odds API remains conditionally assigned only to **Price Source A**. That role is:

- One independently contracted price-aggregation pipeline.
- A possible source of sportsbook-specific NBA pre-event `h2h` price observations.
- A candidate source of evidence toward `SourceEvent`, `SourceMoneylineSnapshot`,
  `SourceMoneylineOutcome`, and `SourceMoneylineObservation`.

The Odds API is not:

- The authoritative NBA event source.
- The authoritative outcome or settlement source.
- A substitute for Sportradar.
- Price Source B.
- A consensus source.
- A de-vigging source.
- An independent second underlying market source merely because a sportsbook also appears through
  SportsDataIO or another aggregator.

Sportradar remains the conditional authoritative event and outcome candidate. SportsDataIO
remains the conditional independent Price Source B candidate. A price-provider score, status, or
result must not settle an event.

Each future accepted observation must retain both The Odds API pipeline identity and the
canonical underlying sportsbook identity. Provider, bookmaker, event, market, outcome, price,
timestamp, schedule, and rules disagreements must be preserved as append-only evidence, not
overwritten or collapsed into consensus.

## 4. Decision

Define a provider-specific authorization plan for a possible later, separately approved The Odds
API v4 preflight. The later normative plan will expand this decision into field-level matrices,
an official-public evidence ledger, an exact numbered manifest, evidence-capture requirements,
and entry, stop, and exit checklists.

Stage 6C establishes planning controls only. It does not establish account access, plan selection,
subscription, entitlement, endpoint availability, payload behavior, field presence, identifier
stability, historical completeness, semantic compatibility, licensed rights, security approval,
fixture approval, dependency approval, or adapter readiness.

All missing, ambiguous, conflicting, stale, or expired provider evidence fails closed. Technical
feasibility does not authorize provider access or implementation. Commercial access would not by
itself prove semantic compatibility.

The provider-neutral contracts, frozen NBA Regular Season moneyline semantics, append-only source
history, persistence behavior, database behavior, paper-only execution, and live-disabled boundary
remain unchanged.

## 5. Official-public evidence baseline and limitations

The Stage 6C public review used only unauthenticated official The Odds API pages, including the v4
documentation, public historical-data page, bookmaker and market descriptions, update-interval
guidance, public error and rate-limit guidance, release information concerning provider game IDs,
the public status surface, public usage-plan descriptions, and public terms.

Those pages identify public candidate capabilities including:

- The `basketball_nba` sport key and `h2h` market label.
- Current events, current sport odds, and current single-event odds endpoint classes.
- Historical events, historical sport odds, and historical single-event odds endpoint classes.
- Provider event aliases, commence times, and home and away labels.
- Bookmaker keys and titles, bookmaker-level and market-level update layers, outcome names, and
  prices.
- Optional event, market, and outcome source-identifier layers when available.
- Historical requested dates, returned snapshot timestamps, and previous/next navigation fields.
- Quota headers, candidate cost formulas, public error categories, and public rate-limit guidance.

Public examples were not copied and do not constitute evidence. Public documentation does not
prove:

- Account access, a selected plan, subscription, entitlement, or endpoint availability to
  ALARIUM.
- The actual shape of an entitled response or the presence of any field in that response.
- Identifier meaning, scope, uniqueness, current-versus-historical stability, replay stability, or
  correction stability.
- Historical completeness, continuous bookmaker coverage, correction completeness, or an SLA.
- Canonical NBA event or team identity.
- NBA Regular Season classification or NBA Cup exclusion.
- Full-game scope, all-required-overtime inclusion, exactly-two-outcome atomicity, or
  sportsbook-specific exceptional and void rules.
- The semantics required to populate `observed_at`.
- Raw or normalized storage, persistence, retention, derived-data, model-use, display,
  redistribution, fixture, or post-termination rights.
- Adapter compatibility or implementation authorization.

No public provider field is accepted as `observed_at`. Public-document facts must be revalidated
before any later active preflight and may close only the narrowly stated public-document question,
not a commercial, licensed, payload, semantic, or implementation gate.

## 6. Candidate product, plan, account, and environment boundary

The candidate technical scope is The Odds API v4 for NBA sportsbook-specific price observations.
No account, plan, subscription, product tier, quota, bookmaker set, credential, or environment has
been selected or authorized.

Before active preflight, written current evidence must identify the exact legal customer,
contracting entity, product, API version, account, plan, subscription, entitlement, permitted
environments, quota, current and historical NBA access, intended use, and authorized people,
workstation, and time window.

Development, CI, research, and paper environments require express evidence. Production, live, and
real-money use remain excluded. Checked-in execution remains paper-only and
`ALARIUM_LIVE_ENABLED=false`.

## 7. Minimum current and historical endpoint candidates

The minimum public endpoint candidates are recorded as non-executable path templates without a
host, credential, authorization value, or selected account tier:

1. Current events: `/v4/sports/{sport}/events`
2. Current sport odds: `/v4/sports/{sport}/odds`
3. Current single-event odds: `/v4/sports/{sport}/events/{event_id}/odds`
4. Historical events: `/v4/historical/sports/{sport}/events`
5. Historical sport odds: `/v4/historical/sports/{sport}/odds`
6. Historical single-event odds:
   `/v4/historical/sports/{sport}/events/{event_id}/odds`

Candidate future parameter limits are `basketball_nba`, `h2h`, ISO timestamps, decimal odds, an
exact one-to-three-bookmaker allowlist, and only separately entitled and authorized optional source
identifiers. No `regions` fallback is allowed. Links, bet limits, rotation-number expansion,
additional markets, endpoint substitution, and exploratory requests are excluded.

Endpoint existence in public documentation is only a candidate capability. Entitlement, account
availability, exact parameters, response behavior, fields, quota cost, history, and licensed use
remain open.

## 8. Protected assets and provider-specific threats

Protected assets include credentials and tokens; account, subscription, entitlement, usage, and
quota data; commercial documents and pricing; provider and sportsbook identifiers; public and
licensed schemas; raw and normalized price observations; historical snapshots and corrections;
bookmaker and market timestamps; canonical-event and sportsbook mappings; safe evidence
summaries; deletion records; and confidential support correspondence.

Provider-specific threats include:

- Credential exposure through source, `.env`, command arguments, shell history, logs, tracebacks,
  tests, terminal captures, screenshots, clipboard history, editor recovery files, CI, caches,
  artifacts, chats, issues, or pull requests.
- Raw licensed evidence escaping the ignored workspace through Git staging, symlinks, archives,
  copies, cloud synchronization, removable media, backups, or local multi-user access.
- Requests before authorization, hidden client or SDK retries, redirects, market or endpoint scope
  expansion, exploratory recovery requests, and quota overrun.
- Stale or overprivileged credentials, compromised workstations, malware, and dependency
  exfiltration.
- Event, team, sportsbook, market, or outcome alias collisions and silent remapping.
- Mixing responses, bookmakers, markets, update contexts, or historical snapshots into an
  observation that never existed at the source.
- Treating delayed, stale, partial, live, post-start, corrected, or regulation-only data as an
  eligible V1 quote.
- Overwriting earlier source evidence with a later schedule, price, identifier, or correction.
- Retention, backup, derived use, display, or access beyond written rights or after termination.

Controls must include fail-closed handling, least privilege, an approved external secret store,
encrypted need-to-know confidential storage, redacted summaries, no default raw-data backup,
append-only evidence, deletion verification, repository and history secret scans, immediate
containment and revocation on suspected exposure, and a later separate adapter threat model.

## 9. Commercial, entitlement, and licensed-rights prerequisites

Before any active preflight, current written evidence must establish:

- The legal customer and contracting entity.
- The exact product and API version.
- Account, plan, subscription, entitlement, current NBA access, historical NBA access, exact
  endpoint access, permitted environments, quota, and request allowance.
- Internal research, betting-related analytical, paper decision-support, and sportsbook-specific
  price-analysis use.
- Raw-response acquisition and encrypted temporary storage.
- Persistence of normalized records and provider event, market, bookmaker, outcome, participant,
  and optional source identifiers.
- Historical point-in-time observations and correction-history retention.
- Retention duration, archival, backup, deletion, cryptographic erasure, and destruction
  certification.
- Creation and retention of derived and de-vigged data and treatment of model inputs and outputs.
- Internal display, external display, attribution, redistribution, and support disclosure.
- Schema-documentation and fixture rights.
- Development, CI, and paper-environment use.
- Post-termination access, retention, deletion, and certification.

Public terms may identify restrictions or questions but do not grant ALARIUM authorization. Every
commercial, entitlement, permitted-use, storage, retention, and licensed-rights gate remains open.

## 10. Field-to-`SourceEvent` evidence requirements

The later licensed preflight must address every existing `SourceEvent` field without changing the
contract:

| Field | Candidate evidence layer | Exact future proof required | Failure behavior | Status |
|---|---|---|---|---|
| `source_id` | ALARIUM pipeline identity | One configured Price Source A identity tied to the authorized account and operation | Reject a missing or mismatched pipeline | Local value; implementation open |
| `provider_event_id` | Provider event alias | Presence and equality across current events, bulk odds, single-event odds, historical responses, replay, and corrections | Reject missing, replaced without lineage, or conflicting aliases | Open |
| `canonical_event_id` | No provider field is sufficient | Exact association with separately authorized authoritative NBA identity | Reject or require manual review; never fuzzy-match | Open |
| `league` | `basketball_nba` candidate | Exact NBA scope and exclusion of other basketball products | Reject ambiguous scope | Open |
| `season_type` | No sufficient public field | Authoritative NBA Regular Season evidence at observation time | Fail closed | Open |
| `is_nba_cup` | No sufficient public field | Authoritative Cup/non-Cup evidence at observation time | Cup, missing, or conflicting evidence rejects | Open |
| `event_status` | Current-event and odds response context | Strictly scheduled/pre-event status, not live, suspended, closed, or otherwise ineligible | Reject unsupported state | Open |
| `home_team_id` | Home label or optional identifier layer | Exact mapping to the authoritative home-team identity | Reject ambiguous or conflicting alias | Open |
| `away_team_id` | Away label or optional identifier layer | Exact mapping to the authoritative away-team identity | Reject ambiguous or conflicting alias | Open |
| `scheduled_start_at` | Provider commence time | UTC meaning, precision, authoritative equality, and append-only reschedule lineage | Reject conflict or require manual review | Open |
| `observed_at` | Wrapper, bookmaker, market, HTTP, and cache timestamps are only candidates | One timestamp with proven observation meaning, atomic scope, timezone, precision, ordering, replay, and correction semantics | Reject when no truthful timestamp is proven | Open; no public field accepted |
| `received_at` | Local UTC receipt clock | Capture at first local receipt with deterministic ordering | Reject missing or invalid local lineage | Not applicable to raw schema; implementation open |

Each provider identifier remains an alias. Approximate team or time matching cannot promote an alias
to canonical identity. Written identifier-persistence rights are required.

## 11. Field-to-`SourceMoneylineSnapshot` evidence requirements

The later licensed preflight must address every existing `SourceMoneylineSnapshot` field:

| Field | Candidate evidence layer | Exact future proof required | Failure behavior | Status |
|---|---|---|---|---|
| `source_id` | ALARIUM pipeline identity | Exact equality with the associated event source | Reject mismatch | Local value; implementation open |
| `provider_event_id` | Provider event alias | Exact equality with the associated `SourceEvent` in the same context | Reject mismatch or mixed response | Open |
| `provider_market_id` | `h2h` key or optional market source ID | Durable event/bookmaker/market-scoped identity across current, history, replay, and correction | Reject missing or ambiguous identity | Open |
| `canonical_event_id` | Authoritative mapping | Exact equality with the associated event canonical identity | Reject mismatch | Open |
| `market_type` | `h2h` label | Moneyline meaning for the represented sportsbook | Reject incompatible type | Open |
| `market_scope` | `h2h` is insufficient | Full-game, non-period, non-derivative, non-alternate, non-multi-leg scope | Reject unknown or incompatible scope | Open |
| `market_status` | Endpoint and source context | Strict pre-event eligibility and absence of live, suspended, closed, or corrected-in-place state | Reject ineligible state | Open |
| `includes_overtime` | No sufficient public field | Written sportsbook-level proof that all required overtime is included | Reject unknown or regulation-only market | Open |
| `scheduled_start_at` | Provider commence time plus authority | Exact equality with the associated event and authoritative start known then | Reject mismatch; never rewrite history | Open |
| `observed_at` | Wrapper, bookmaker, market, HTTP, and cache layers | One proven atomic source-observation time | Reject missing or ambiguous meaning | Open; no public field accepted |
| `received_at` | Local UTC receipt clock | First local receipt with deterministic ordering | Reject missing local lineage | Not applicable to raw schema; implementation open |
| `rules_ref` | Written sportsbook rules | Versioned full-game, overtime, void, postponement, suspension, abandonment, cancellation, and correction rules applicable at observation time | Reject absent or incompatible rules | Open |
| `provenance` | Provider, endpoint class, bookmaker, market, timestamps, headers, slot, and evidence reference | Complete immutable lineage without credential or payload disclosure | Reject incomplete provenance | Open |
| `outcomes` | Provider outcome layer | Exactly two unique participating-team outcomes in one atomic context | Reject draw, duplicate, missing, extra, or one-sided outcome | Open |

The exact rights to retain raw prices, normalized snapshots, provider identifiers, rules references,
timestamps, provenance, and corrections must be established in writing.

## 12. `SourceMoneylineOutcome` evidence requirements

The later licensed preflight must address every existing `SourceMoneylineOutcome` field:

| Field | Candidate evidence layer | Exact future proof required | Failure behavior | Status |
|---|---|---|---|---|
| `provider_outcome_id` | Outcome name or optional selection source ID | Durable selection identity scoped to the exact event, sportsbook, market, rules, and observation across history, replay, and correction | Outcome names alone are insufficient; reject or review ambiguous identity | Open |
| `team_id` | Outcome label or optional identifier | Exact mapping to one authoritative participating team | Reject unknown, duplicate, or nonparticipant mapping | Open |
| `decimal_odds` | Provider price with decimal format requested | Finite positive decimal semantics, precision, source representation, and any conversion or rounding behavior | Reject invalid, lossy, or ambiguous prices | Open |

Outcome and price persistence, historical retention, correction retention, derived use, and display
rights remain open.

## 13. Field-to-`SourceMoneylineObservation` coherence requirements

A future observation must prove all existing coherence invariants together:

- `snapshot.source_id` exactly equals `event.source_id`.
- `snapshot.provider_event_id` exactly equals `event.provider_event_id`.
- `snapshot.canonical_event_id` exactly equals `event.canonical_event_id`.
- `snapshot.scheduled_start_at` exactly equals `event.scheduled_start_at`.
- The two snapshot outcome team IDs exactly equal the event home/away team set.

The event and snapshot must come from the same authorized pipeline and compatible evidence context.
No mixing is allowed across current bulk, current single-event, historical bulk, historical
single-event, bookmakers, markets, rules, update contexts, requested historical dates, returned
snapshots, or incompatible timestamps. Any failed invariant rejects the observation.

## 14. Provider event and canonical-event matching gate

The provider event ID is an alias, never the canonical NBA event key by itself. Future evidence
must test presence, scope, uniqueness, current-versus-historical consistency, consistency between
bulk and single-event responses, exact replay, correction behavior, disappearance, participant
changes, reschedules, and replacement IDs.

Association to the authoritative canonical event requires exact authoritative identity,
participants, scheduled-start lineage, event eligibility, and absence of conflicts. Team labels,
cities, abbreviations, provider commence times, or approximate matching cannot independently
establish identity. No fuzzy or approximate match may be accepted automatically.

Written rights to persist the provider alias and its canonical association are required. A
missing, ambiguous, many-to-one, one-to-many, or conflicting mapping blocks implementation or
requires explicit manual review under a later approved procedure.

## 15. Provider market, bookmaker, and outcome identifier gate

Future licensed evidence must establish the presence, scope, meaning, uniqueness, and stability of:

- Provider event IDs.
- Provider market IDs.
- Bookmaker keys and titles.
- Optional event, market, and outcome source IDs.
- Provider outcome IDs.
- Team aliases or participant identifiers.

A market key is not automatically a durable `provider_market_id`. An outcome name is not
automatically a durable `provider_outcome_id`. Optional source IDs must be tested for entitlement,
presence, scope, current-versus-historical behavior, replay, correction, reschedule, and replacement
behavior. Identifier persistence rights must be established in writing.

Missing identifiers, alias collisions, unexplained changes, conflicting keys or titles, or
non-deterministic mapping fail closed.

## 16. Exactly-two-outcome and same-context snapshot gate

An eligible candidate snapshot must contain exactly two unique outcomes and both must map exactly
to the participating home and away teams. It must contain no draw, duplicate team, missing side,
extra side, nonparticipant, or one-sided price.

Both prices must describe the same event, provider pipeline, sportsbook, market, rules, scheduled
start, market status, and atomic observation or demonstrably atomic update context. Data must not be
combined across current bulk and single-event responses, historical responses, requested dates,
returned snapshots, wrapper timestamps, bookmaker updates, market updates, or incompatible receipt
contexts.

Any uncertainty about atomicity, partial updates, stale sides, or outcome identity rejects the
snapshot. No reconstruction, interpolation, consensus, or inferred opposing price is allowed.

## 17. Full-game and all-required-overtime gate

The public `h2h` label is insufficient. Future evidence must establish that each accepted
sportsbook observation is the official full-game team-to-win market and includes all overtime
required to determine the official winner under the frozen V1 semantics.

Regulation-only, quarter, half, period, derivative, alternate, multi-leg, exchange-lay, futures,
or other incompatible contracts fail closed. Sportsbook-specific rules for overtime, voids,
postponement, suspension, abandonment, cancellation, reschedule, correction, and no-action
treatment must be versioned and retained through `rules_ref` with written rights.

No market may enter research or paper evaluation without this proof.

## 18. Pre-event and event-start-boundary gate

An accepted observation time must be strictly earlier than the authoritative scheduled start known
at that time. A quote exactly at scheduled start or after scheduled start is rejected. A delayed
actual tipoff does not extend eligibility.

Live, in-play, suspended, closed, or otherwise non-pre-event source classification is rejected even
if another timestamp appears earlier than scheduled start. The classification, authoritative
schedule observation, price observation, and local receipt must all be preserved.

Later schedule corrections must not retroactively turn an ineligible quote into an eligible quote
or rewrite the schedule known when the quote was observed. Schedule changes and eligibility
decisions remain append-only.

## 19. Timestamp and observation-lineage gate

Future evidence must record and evaluate separately:

- Requested historical `date`.
- Returned wrapper `timestamp`, `previous_timestamp`, and `next_timestamp`.
- Bookmaker update time.
- Market update time.
- Any other provider payload timestamp.
- HTTP `Date`.
- `ETag`, `Last-Modified`, cache-control, cache-age, and related cache signals when present.
- Local UTC `received_at`.
- Public-document retrieval time.
- Manifest slot.
- Opaque raw-evidence reference.

No public timestamp is accepted as `observed_at`. Future proof must establish meaning, timezone,
precision, observation scope, atomicity, ordering, cache interaction, replay behavior, correction
ordering, and relationship to local receipt and authoritative scheduled start.

Timestamp disagreement or inability to identify one truthful source observation time rejects the
record.

## 20. Historical snapshot, replay, gap, and correction gate

Future licensed evidence must test closest-snapshot-at-or-before behavior, requested-versus-returned
timestamps, previous/next navigation, cadence, monotonicity, duplicate replay, byte identity,
semantic identity, missing snapshots, gaps larger than documented cadence, stale bookmaker or
market data, partially updated contexts, event disappearance, reschedules, corrections, corrected
historical data, and stable versus replaced identifiers.

The exact replay slot must remain a planned experiment, not a retry. Later prices, timestamps,
schedule information, aliases, or corrections must not overwrite earlier observations. Material
changes must create linked append-only evidence with their own observation and receipt lineage.

Historical availability advertised publicly does not prove completeness, bookmaker continuity,
correction completeness, backfill rights, or licensed retention.

## 21. Canonical sportsbook and cross-provider duplicate gate

A future canonical sportsbook registry must be provider-neutral and independent of The Odds API,
SportsDataIO, or any other aggregator. Each accepted observation must retain the provider pipeline,
provider bookmaker key and title, and canonical underlying sportsbook identity.

The registry must address aliases, rebrands, skins, exchanges, state-specific variants, duplicate
keys, shared odds, delisted books, and ambiguous mappings. Mapping must be deterministic and
versioned. Ambiguous aliases fail closed.

When The Odds API and SportsDataIO carry the same underlying sportsbook, both source observations
may be preserved, but they represent one underlying sportsbook source and must not be counted as
two independent sources. Provider or price disagreement must remain visible. This decision
introduces no automatic numerical conflict threshold.

## 22. Quota cost, rate limit, retry, outage, and recovery gate

Future evidence must establish the exact account quota, reset window, request-credit formulas,
bookmaker-group behavior, historical costs, source-ID costs, endpoint-specific and shared limits,
requests per second, burst behavior, response headers, overage behavior, and the quota treatment of
failed, empty, unauthorized, redirected, rate-limited, timed-out, and server-error requests.

It must also establish `429` semantics, timeout and `5xx` behavior, maintenance and status
signaling, service-level commitments and exclusions, permitted retries, backoff and jitter rules,
recovery, backfill rights, and missed-snapshot and missed-correction recovery.

Stage 6C planning controls override generic public retry guidance: concurrency is exactly one and
the provider retry budget is zero. There is no automatic backoff request, hidden SDK or client
retry, redirect retry, substitute request, exploratory recovery request, or endpoint expansion. An
error or outage is evidence, not permission to retry.

## 23. Storage, retention, archival, backup, deletion, derived-data, display, redistribution, and post-termination gate

Before acquisition, written rights and obligations must resolve:

- Raw-response acquisition and encrypted temporary storage.
- Normalized record and provider-identifier persistence.
- Point-in-time event, sportsbook, market, outcome, price, timestamp, and correction storage.
- Retention duration and correction-history retention.
- Archival and backup rights, restrictions, locations, encryption, and deletion propagation.
- Ordinary deletion, cryptographic erasure, verification, and destruction certification.
- Derived-data and de-vigged-data creation and retention.
- Model-input and model-output treatment.
- Internal and external display and attribution.
- Redistribution, support disclosure, schema-documentation, and fixture rights.
- Post-termination access, retention, deletion, and certification.

Public terms identify restrictions and questions only. They do not authorize ALARIUM's intended
use. No evidence may be acquired before retention and deletion rights are approved.

## 24. Exact bounded future request-manifest decision

Stage 6C approves only the design of a possible future manifest. It does not authorize execution.
The later normative provider plan must define exactly 24 numbered slots comprising:

- Three current slots.
- Three historical event-discovery slots.
- Eighteen historical odds-validation slots.

Immutable planning controls are:

- Maximum request count: 24.
- Concurrency: exactly one.
- Provider retry budget: zero.
- Sport: `basketball_nba` only.
- Market: `h2h` only.
- Timestamp format: ISO.
- Odds format: decimal.
- An exact HQ-approved allowlist of one to three bookmaker keys before execution.
- Optional source identifiers only if commercially entitled and separately authorized.
- No `regions` fallback.
- No market expansion, endpoint substitution, exploratory request, substitute request, automatic
  retry, hidden SDK or HTTP-client retry, or redirect outside an approved official API host.
- Every attempted request consumes its assigned numbered slot regardless of response or error.
- Blocked and unused slots remain unused and cannot be replaced.
- Slot 12 is an intentional exact replay experiment, not a retry.
- Dependent slots stop after missing authoritative identity, missing entitlement, missing
  bookmaker allowlist, prerequisite failure, request failure, scope drift, or disclosure risk.

Under current public candidate formulas, the maximum is 185 usage credits: zero for current event
discovery, two credits for two current odds requests, up to three credits for three historical
event-discovery requests, 30 credits for three historical sport-odds requests, and 150 credits for
15 historical single-event odds requests.

That calculation assumes one `h2h` market, one bookmaker-group equivalent created by the approved
one-to-three-bookmaker list, nonempty responses, no separately charged optional source IDs, and
continued applicability of the public formulas. It is not entitlement evidence, a quota
reservation, a charging guarantee, or execution authorization. Account-specific quota, formula,
header, error, empty-response, redirect, and rate-limit behavior remain open.

## 25. Evidence dispositions and expired-evidence handling

The provider-specific planning ledger may distinguish `public candidate established`, `open`,
`failed`, `expired`, and `not applicable`:

- `public candidate established` means only that an official unauthenticated page describes a
  candidate capability. It is not a provider-gate pass.
- `open` means the required fact or right has not been proven.
- `failed` means available evidence contradicts the requirement.
- `expired` means prior evidence is no longer current enough to support a decision.
- `not applicable` is limited to a genuinely inapplicable provider question, such as a local
  receipt timestamp not supplied by the raw provider schema.

The committed safe-summary schema in the provider-preflight policy remains unchanged and permits
`passed`, `failed`, `open`, and `not applicable`, with a separate expiration or revalidation date.
It does not directly permit `public candidate established` or `expired`. Until that policy is
separately changed, expired provider evidence must fail closed and be represented in a committed
safe summary as `open`, with the narrow fact that prior evidence expired. A public-candidate ledger
label cannot mark a provider-specific gate passed.

## 26. Provider-preflight entry, stop, and exit boundaries

Active preflight requires separate HQ authorization of the provider, operation, authorized person,
workstation, time window, account, product, plan, entitlement, exact request manifest, exact
bookmaker allowlist, credential and approved secret-store entry, commercial rights, confidential
workspace, retention and deletion controls, quota, logging and disclosure controls, incident
response, and reviewer.

Any missing, ambiguous, conflicting, stale, or expired prerequisite blocks entry. No credential may
be issued, retrieved, injected, printed, or tested before the entry gate passes.

Any future scope drift, unexpected request, retry, redirect, credential exposure, quota ambiguity,
workspace failure, evidence-retention conflict, or disclosure risk stops the affected slot and all
dependent slots. No substitute or exploratory request is allowed.

Exit requires redaction-reviewed safe summaries; explicit passed, failed, open, expired, and
not-applicable planning results subject to the committed-schema compatibility rule; revalidation
dates; compliant retention or verified deletion; credential removal, rotation, or revocation as
required; safe incident recording; manifest reconciliation; and explicit confirmation that the
findings do not authorize implementation.

## 27. Remaining provider and adapter gates

Planning controls may be documented by Stage 6C. No provider-specific factual gate passes. Open
gates include account, plan, subscription, entitlement, permitted use, credential, endpoint
availability, parameters, payload, fields, event and team identity, NBA Regular Season and Cup
classification, provider event and market identity, bookmaker identity, outcome identity,
exactly-two-outcome atomicity, full-game scope, overtime, rules, pre-event status, timestamps,
historical coverage, replay, gaps, corrections, sportsbook deduplication, price semantics, quota,
rate limits, retries, outages, recovery, storage, retention, archival, backup, deletion, derived
data, display, redistribution, post-termination handling, threat review, dependency review,
fixture approval, and adapter authorization.

No SDK, HTTP client, parser, dependency, provider module, fixture, source-contract change,
persistence change, matching logic, reconciliation logic, or adapter exists. Any implementation
requires a later separate HQ decision after authorized evidence is reviewed. A successful
provider-specific gate would not by itself make The Odds API preflight-ready or adapter-ready.

## 28. Consequences

Stage 6C provides a bounded, auditable, fail-closed authorization package for future consideration.
It makes the candidate role, endpoint scope, field evidence, identity requirements, semantic
requirements, timestamp lineage, historical tests, sportsbook deduplication, rights questions,
quota controls, manifest ceiling, and implementation boundary explicit.

The cost is deliberate conservatism: public candidate capabilities cannot be used until written
commercial rights and authorized licensed evidence resolve every applicable gate. Missing evidence
blocks progress rather than being inferred from marketing, apparent payload shape, or technical
feasibility.

The source-role selections, provider-neutral contracts, canonical semantics, append-only behavior,
persistence, database behavior, runtime, paper execution, and live-execution boundary do not
change.

## 29. Explicit exclusions

Stage 6C does not create, obtain, perform, validate, implement, or authorize:

- Provider contact, account creation, trial access, terms acceptance, subscription, entitlement,
  plan selection, or product activation.
- Credential creation, retrieval, injection, printing, testing, or secret-store entry.
- Provider authentication, an API request, interactive-console use, or execution of a public
  example request.
- Access to licensed, authenticated, confidential, or customer-only documentation.
- Acquisition, copying, saving, or reproduction of a sample, raw response, payload, proprietary
  schema, confidential commercial evidence, or provider-specific fixture.
- Population of `run/provider_preflight/` or any other confidential-evidence workspace.
- An SDK, HTTP client, parser, dependency, provider module, adapter, or runtime integration.
- A provider-neutral source-contract change, NBA semantic change, persistence or database change,
  event matching, reconciliation, model or strategy work, or price-source implementation.
- SportsDataIO planning or implementation.
- Sportradar manifest execution or Sportradar adapter implementation.
- Paper-execution expansion, paper-order generation, real-money behavior, or live behavior.

## 30. Current conclusion

The Odds API remains a conditional Price Source A candidate only. It remains unauthorized and has
not entered or passed active preflight. Every provider-specific commercial, licensed, payload,
identity, semantic, timestamp, historical, quota, retention, security, dependency, fixture, and
adapter gate remains open.

The 24-slot future manifest is not authorized for execution. Its provider retry budget remains
zero. No provider request, response, payload, credential, confidential evidence, fixture,
dependency, module, or adapter exists.

Sportradar remains the conditional authoritative event and outcome candidate, remains
unauthorized, and its manifest remains unexecuted. SportsDataIO remains the conditional independent
Price Source B candidate and has not entered preflight.

Execution remains paper-only. `ALARIUM_LIVE_ENABLED=false`. A separate HQ authorization is required
before active provider preflight, and another later separate authorization is required before any
adapter implementation.
