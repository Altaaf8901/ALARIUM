# The Odds API v4 preflight plan

## 1. Status and authorization boundary

- **Status:** Proposed
- **Date:** 2026-07-22
- **Stage:** 6C — The Odds API v4 Price-Source A Preflight Authorization Package
- **Controlling decision:** [ADR-0010](../adr/0010-the-odds-api-preflight-authorization-plan.md)
- **Source-role decision:** [ADR-0007](../adr/0007-select-v1-source-roles.md)
- **General preflight decision:** [ADR-0008](../adr/0008-provider-preflight-readiness.md)
- **Authoritative-source plan:** [ADR-0009](../adr/0009-sportradar-preflight-authorization-plan.md)
- **General policy:** [Provider-preflight policy](provider_preflight_policy.md)
- **Current audit:** [NBA V1 source-role audit](nba_v1_source_audit.md)
- **Frozen semantics:** [NBA Regular Season moneyline specification](../markets/nba_regular_season_moneyline.md)
- **Contract documentation:** [Data contracts](../DATA_CONTRACTS.md)
- **Contract implementation:** [source_contracts.py](../../src/alarium/data/source_contracts.py)

This document is a planning and authorization package only. It does not authorize
provider contact or active preflight. It does not authorize account creation,
terms acceptance, subscription, entitlement, credentials, API requests, payload
acquisition, or implementation.

The Odds API remains unauthorized and has not entered or passed active preflight.
Every commercial and licensed gate remains open. The future request manifest
defined below remains unauthorized.

## 2. Inherited source-role and semantic decisions

ADR-0007 conditionally assigns The Odds API only to Price Source A, SportsDataIO
to the independent Price Source B role, and Sportradar NBA API v8 to the
authoritative event and outcome role. These are conditional audit roles, not
provider approvals.

The inherited decisions remain:

- A price-provider status, score, or result cannot settle an event.
- The Odds API cannot replace Sportradar and cannot also count as Price Source B.
- The same sportsbook carried by both aggregators is one underlying sportsbook
  source, although both provider observations remain preserved.
- Provider identifiers remain aliases. Canonical NBA identity requires
  separately authorized authoritative evidence.
- The public h2h label does not prove full-game scope, overtime inclusion,
  exactly two compatible outcomes, or sportsbook rules.
- Exactly two compatible participating-team prices must share one atomic source
  context.
- An accepted observation must be strictly earlier than the authoritative
  scheduled start known at that time.
- Schedule, quote, identifier, replay, and correction evidence is append-only.
- No automatic numerical disagreement threshold exists.
- Provider-neutral contracts and frozen NBA moneyline semantics are unchanged.
- Execution remains paper-only and ALARIUM_LIVE_ENABLED=false.

All provider-specific commercial, licensed, technical, semantic, security,
fixture, dependency, and adapter gates remain open.

## 3. Price Source A responsibilities and prohibited substitutions

The bounded Price Source A role is one independently contracted
price-aggregation pipeline and a possible source of sportsbook-specific NBA
pre-event h2h price observations. It is a candidate evidence source for
SourceEvent, SourceMoneylineSnapshot, SourceMoneylineOutcome, and
SourceMoneylineObservation.

The Odds API is not:

- The authoritative event source.
- The authoritative outcome or settlement source.
- A substitute for Sportradar.
- Price Source B.
- A consensus or de-vigging source.
- A canonical sportsbook registry.
- A second independent underlying source merely because another aggregator
  carries the same sportsbook.

Every retained observation must preserve The Odds API pipeline identity,
provider event identity, provider market identity, provider bookmaker key and
title, canonical underlying sportsbook identity, provider outcome identity,
authoritative canonical event association, observation and receipt lineage,
applicable rules reference, manifest slot, and opaque evidence reference.

Provider, bookmaker, snapshot, timestamp, identifier, schedule, rules, and price
disagreements and duplicate observations must be retained, not overwritten.

## 4. Evidence classes and fail-closed dispositions

The Stage 6A evidence classes apply:

1. Official public evidence.
2. Confidential commercial evidence.
3. Raw licensed technical evidence.
4. Sanitized committed evidence summary.
5. Credential and security material.
6. Hand-authored synthetic fixture.

The planning ledger permits public candidate established, open, failed,
expired, and not applicable.

- Public candidate established closes only a narrow official-public
  documentation question. It does not pass a provider-specific gate.
- Open means required evidence is missing or unresolved.
- Failed means reviewed evidence contradicts the requirement.
- Expired evidence fails closed.
- Not applicable is limited to genuinely inapplicable provider questions.

The committed safe-summary schema remains passed, failed, open, and not
applicable, with a separate revalidation or expiration date. Because that schema
does not directly permit expired or public candidate established, expired
evidence must be represented as open with the narrow fact that prior evidence
expired, and public-candidate evidence cannot be represented as a substantive
passed provider gate.

No provider-specific row in this plan is passed.

## 5. Official-public evidence methodology

The approved review used only official provider-owned, unauthenticated public
pages. It made no API request, used no credential or interactive console,
copied no payload or example value, and downloaded no sample. For every source,
the ledger records its public URL, the approved retrieval window, the relevant
subject, a narrow candidate fact, what that fact does not prove, its applicable
gate, disposition, and revalidation requirement.

The approved retrieval window was
2026-07-22T08:03:47Z–2026-07-22T08:07:07Z. Every public fact requires
revalidation before active preflight. No public provider field is accepted as
observed_at.

## 6. Official-public evidence ledger

### TOA-PUB-001

- **Official page:** V4 documentation
- **Canonical URL:** https://the-odds-api.com/liveapi/guides/v4/
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** v4 sports, event, odds, history, fields, options, and usage
- **Candidate fact:** The page describes basketball_nba; current events, sport
  odds, and event odds; historical counterparts; candidate response layers;
  includeSids; quota headers; and candidate formulas.
- **Does not prove:** Entitlement, actual response behavior, field presence,
  stable identifiers, NBA semantics, or rights.
- **Applicable gate:** Endpoint, field, parameter, identifier, and quota
  candidates.
- **Disposition:** Public candidate established for endpoint and field
  candidates; every substantive gate open.
- **Revalidation:** Revalidate the current page and exact relevant sections
  before active preflight.

### TOA-PUB-002

- **Official page:** API error codes
- **Canonical URL:** https://the-odds-api.com/liveapi/guides/v4/api-error-codes.html
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Authentication, quota, rate, history, event-ID, and source-ID
  error categories
- **Candidate fact:** The page describes authentication and quota errors, a 429
  category, historical-access errors, event-ID validation behavior, and
  optional source-ID categories.
- **Does not prove:** Actual account limits, retry permission, source-ID
  availability or stability, or error charging.
- **Applicable gate:** Error handling, quota, retry, event alias, and source-ID
  behavior.
- **Disposition:** Public candidate established for error and identifier
  candidates; substantive gates open.
- **Revalidation:** Revalidate categories and meanings before active preflight.

### TOA-PUB-003

- **Official page:** Historical odds data
- **Canonical URL:** https://the-odds-api.com/historical-odds-data/
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Point-in-time history, navigation, cadence, access, and NBA
  coverage
- **Candidate fact:** The page describes point-in-time snapshots,
  closest-at-or-before behavior, candidate historical cadence, paid access, and
  a public NBA coverage starting point.
- **Does not prove:** Completeness, uninterrupted cadence, corrections,
  bookmaker continuity, entitlement, or retention.
- **Applicable gate:** Historical availability, navigation, completeness,
  correction, and rights.
- **Disposition:** Public candidate established for historical capability;
  substantive gates open.
- **Revalidation:** Revalidate coverage, cadence, and access descriptions before
  active preflight.

### TOA-PUB-004

- **Official page:** Rate-limit guidance
- **Canonical URL:** https://the-odds-api.com/guide/rate-limit.html
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** General paid-plan request rate and possible 429 behavior
- **Candidate fact:** The page provides public general paid-plan
  requests-per-second guidance and possible 429 behavior.
- **Does not prove:** ALARIUM plan limits, SLA, endpoint limits, permitted
  retry, or recovery.
- **Applicable gate:** Account rate limit, 429, retry, outage, and recovery.
- **Disposition:** Public candidate established; account gate open.
- **Revalidation:** Revalidate public guidance and obtain account-specific
  written evidence before active preflight.

### TOA-PUB-005

- **Official page:** Terms and Conditions
- **Canonical URL:** https://the-odds-api.com/terms-and-conditions.html
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Aggregation, errors, verification, and data-use restrictions
- **Candidate fact:** The public terms describe independent aggregation,
  possible errors and delays, an independent-verification obligation, and
  restrictions on resale, repackaging, and raw-data redistribution.
- **Does not prove:** ALARIUM-specific betting analysis, storage, derived-data,
  display, fixture, or post-termination rights.
- **Applicable gate:** Permitted use, reliance, storage, display,
  redistribution, and post-termination.
- **Disposition:** Rights questions remain open.
- **Revalidation:** Obtain current written rights applicable to the exact legal
  customer, product, and use before active preflight.

### TOA-PUB-006

- **Official page:** Bookmaker APIs
- **Canonical URL:** https://the-odds-api.com/sports-odds-data/bookmaker-apis.html
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Bookmaker keys, titles, regions, continuity, and changes
- **Candidate fact:** The page describes bookmaker keys, titles, regions, and
  public warnings about disappearance, changes, delay, rebranding, or delisting.
- **Does not prove:** Canonical sportsbook identity, independence, continuous
  coverage, or licensed availability.
- **Applicable gate:** Sportsbook identity, alias mapping, history, coverage,
  and deduplication.
- **Disposition:** Public candidate established; sportsbook identity gate open.
- **Revalidation:** Revalidate the bookmaker catalog and licensed account
  coverage before active preflight.

### TOA-PUB-007

- **Official page:** Betting markets
- **Canonical URL:** https://the-odds-api.com/sports-odds-data/betting-markets.html
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** h2h and separately named period or alternate markets
- **Candidate fact:** The page describes h2h as head-to-head or moneyline and
  identifies period and alternate markets separately.
- **Does not prove:** NBA full-game scope, overtime inclusion, exactly two
  outcomes, rules, or atomicity.
- **Applicable gate:** Market type, scope, overtime, rules, and outcome
  atomicity.
- **Disposition:** Public candidate established; semantic gates open.
- **Revalidation:** Revalidate the market description and obtain
  sportsbook-specific licensed rules before active preflight.

### TOA-PUB-008

- **Official page:** Public usage plans
- **Canonical URL:** https://the-odds-api.com/
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Public current-access and paid historical-access descriptions
- **Candidate fact:** The page publicly describes current access and historical
  access on paid plans.
- **Does not prove:** A selected plan, subscription, NBA entitlement, approved
  use, or contractual rights.
- **Applicable gate:** Product, plan, subscription, entitlement, and permitted
  use.
- **Disposition:** Public candidate established; entitlement open.
- **Revalidation:** Obtain current account-specific written evidence before
  active preflight.

### TOA-PUB-009

- **Official page:** Update intervals
- **Canonical URL:** https://the-odds-api.com/sports-odds-data/update-intervals.html
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Candidate pre-match and in-play update intervals
- **Candidate fact:** The page describes candidate pre-match and in-play update
  intervals and possible cadence changes near event start.
- **Does not prove:** SLA, bookmaker-specific freshness, historical
  completeness, or atomic updates.
- **Applicable gate:** Freshness, cadence, stale data, partial updates, and SLA.
- **Disposition:** Public candidate established; reliability open.
- **Revalidation:** Revalidate public intervals and test licensed behavior only
  under later authorization.

### TOA-PUB-010

- **Official page:** Game-ID release information
- **Canonical URL:** https://the-odds-api.com/releases/game-id.html
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Provider game-ID construction and replacement
- **Candidate fact:** The page describes provider game IDs using sport,
  participants, and commence time and possible replacement after larger
  schedule changes.
- **Does not prove:** Canonical NBA identity, current v4 stability, exact
  replacement behavior, or persistence rights.
- **Applicable gate:** Provider alias meaning, stability, replacement,
  reschedule, and persistence.
- **Disposition:** Public candidate established; canonical identity gate open.
- **Revalidation:** Revalidate current identifier guidance and test current and
  historical licensed behavior before implementation.

### TOA-PUB-011

- **Official page:** Official status page
- **Canonical URL:** https://status.the-odds-api.com/
- **Retrieval window:** 2026-07-22T08:03:47Z–2026-07-22T08:07:07Z
- **Subject:** Public service-status surface
- **Candidate fact:** An official public service-status surface exists.
- **Retrieval condition:** Page data load reported an error during the approved
  retrieval.
- **Does not prove:** SLA, historical incident completeness, or
  account-specific outage state.
- **Applicable gate:** Outage signaling, incident history, SLA, and recovery.
- **Disposition:** Outage evidence remains open.
- **Revalidation:** Revalidate the status surface and obtain account-specific
  service evidence before active preflight.

## 7. Candidate product, plan, and entitlement boundary

The candidate boundary is The Odds API v4, NBA sportsbook-specific price
observations, basketball_nba, h2h, decimal odds, ISO timestamps, an exact
one-to-three-bookmaker allowlist, current and historical endpoint candidates,
and optional source identifiers only after entitlement and separate approval.

No account, plan, product tier, subscription, entitlement, quota, credential,
bookmaker list, or environment is selected. Public descriptions do not establish
account availability, endpoint availability, exact payloads, or licensed use.

## 8. Preconditions for any future active preflight

Before any active preflight, HQ must separately approve and current evidence
must identify:

- The authorized legal customer and contracting entity.
- The authorized person, workstation, operation, reviewer, and time window.
- The exact account, product, API version, plan, subscription, and entitlement.
- Exact current and historical endpoint access.
- The exact one-to-three-bookmaker allowlist and exact 24-slot manifest.
- A least-privilege credential in an approved managed secret-store entry.
- The confidential workspace and its encryption, access, copy, retention,
  backup, and deletion controls.
- Permitted use, storage, persistence, derived-data, display, fixture, and
  post-termination rights.
- Exact quota, charging, rate-limit, retry, outage, and recovery evidence.
- Logging, redaction, disclosure, incident-response, and review controls.

Any missing, ambiguous, conflicting, stale, or expired prerequisite blocks
entry.

## 9. Protected assets, workspace controls, and threats

Protected assets include credentials; account, plan, entitlement, quota, and
commercial data; raw and normalized licensed observations; schemas; historical
snapshots and corrections; provider and sportsbook identifiers; canonical
mappings; rules; timestamps; safe summaries; deletion records; and confidential
support correspondence.

Threats include credential exposure through commands, process listings, shell
history, logs, tests, tracebacks, screenshots, clipboards, CI, chats, issues,
artifacts, or Git; confidential evidence escaping through staging, symlinks,
archives, backups, cloud synchronization, indexes, or recovery files; hidden
retries or redirects; request and quota expansion; stale or partial data;
identifier collisions; mixed response contexts; incorrect event or sportsbook
association; retroactive overwrites; and use beyond licensed rights.

The ignored run/provider_preflight/ path remains absent. Before any raw evidence
is acquired, the approved workspace must provide encryption at rest,
need-to-know access, copy controls, no unauthorized backup, verified retention
and deletion, and containment procedures. Ignored does not mean encrypted,
access controlled, or licensed.

## 10. Minimum endpoint-candidate ledger

The following are non-executable path templates without a host, credential,
query string, or authorization value:

| Class | Candidate path template | Candidate purpose | Current disposition |
|---|---|---|---|
| Current events | /v4/sports/{sport}/events | Discover the current provider alias for C1 | Public candidate established; entitlement and behavior open |
| Current sport odds | /v4/sports/{sport}/odds | Inspect C1 in a bounded bulk context | Public candidate established; entitlement and behavior open |
| Current single-event odds | /v4/sports/{sport}/events/{event_id}/odds | Compare a C1 single-event context | Public candidate established; entitlement and behavior open |
| Historical events | /v4/historical/sports/{sport}/events | Discover exact provider aliases for H1, H2, and H3 | Public candidate established; entitlement and behavior open |
| Historical sport odds | /v4/historical/sports/{sport}/odds | Inspect bounded historical bulk contexts | Public candidate established; entitlement and behavior open |
| Historical single-event odds | /v4/historical/sports/{sport}/events/{event_id}/odds | Test point-in-time event contexts | Public candidate established; entitlement and behavior open |

## 11. Parameter-minimization rules

Future request scope is fixed to:

- sport basketball_nba;
- market h2h;
- dateFormat=iso;
- oddsFormat=decimal;
- an exact HQ-approved bookmakers allowlist of one to three keys;
- includeLinks=false;
- includeBetLimits=false;
- includeRotationNumbers=false; and
- includeSids=true only if commercially entitled and separately authorized.

There is no regions fallback, additional market, live-market expansion, endpoint
substitution, exploratory query, bookmaker expansion, or parameter addition
during execution. Optional source IDs remain blocked unless licensed, entitled,
and separately approved. A blocked request remains blocked.

## 12. `SourceEvent` field-evidence matrix

| Normalized field | Candidate public provider field or layer | Exact future licensed proof required | Timestamp or context requirement | Identifier-stability requirement | Rights requirement | Rejection or manual-review behavior | Current disposition |
|---|---|---|---|---|---|---|---|
| source_id | ALARIUM Price Source A pipeline identity | Exact identity tied to the authorized account and operation | Constant within one evidence operation | Stable local configuration and version | Right to identify the provider pipeline in normalized records | Reject missing or mismatched identity | Not applicable to raw schema; implementation open |
| provider_event_id | Candidate provider event ID | Presence and equality across event, bulk, single-event, history, replay, and correction contexts | Same returned context and requested historical point | Test uniqueness, replay, reschedule, disappearance, and replacement | Written right to persist alias and lineage | Reject missing/conflicting alias; manual review for explained replacement | Open |
| canonical_event_id | No provider field is sufficient | Exact association to separately authorized authoritative NBA identity | Authoritative identity and schedule known at observation time | Stable canonical association with append-only replacement lineage | Rights to persist provider-to-canonical association | Reject ambiguity; fuzzy matching may investigate only | Open |
| league | basketball_nba candidate | Exact NBA scope and exclusion of other basketball products | Same event context as price observation | Stable product classification across current and history | Right to retain normalized league evidence | Reject ambiguous or conflicting classification | Open |
| season_type | No sufficient public field | Authoritative Regular Season classification | Classification known at observation time | Stable authoritative lineage across corrections | Right to persist classification association | Fail closed on missing or conflict | Open |
| is_nba_cup | No sufficient public field | Authoritative non-Cup evidence for eligible events | Classification known at observation time | Append-only Cup classification changes | Right to persist classification association | Cup, missing, or conflicting evidence rejects | Open |
| event_status | Candidate event and odds context | Proven scheduled and strictly pre-event source status | Same atomic context as quote and start evidence | Test current/history, replay, and transition behavior | Right to retain status observation | Reject live, suspended, closed, unknown, or unsupported state | Open |
| home_team_id | Candidate home label or optional source ID | Exact authoritative home-team mapping | Same event and schedule context | Test alias, ID, replay, correction, and reschedule stability | Right to persist team alias mapping | Reject ambiguity, role reversal, or conflict | Open |
| away_team_id | Candidate away label or optional source ID | Exact authoritative away-team mapping | Same event and schedule context | Test alias, ID, replay, correction, and reschedule stability | Right to persist team alias mapping | Reject ambiguity, role reversal, or conflict | Open |
| scheduled_start_at | Candidate commence time | UTC meaning, precision, authoritative agreement, and reschedule lineage | Preserve provider and authoritative values known at observation time | Test changes, replacements, and historical replay | Right to retain schedule observations and corrections | Reject conflict or route documented correction to manual review | Open |
| observed_at | Wrapper, bookmaker, market, HTTP, and cache layers are candidates only | One licensed timestamp proven to mean the source observation for this exact event context | Strictly before authoritative scheduled start; scope and atomicity proven | Test precision, replay, ordering, cache, and corrections | Right to store point-in-time observation lineage | Reject when no truthful observation time is proven | Open |
| received_at | ALARIUM local UTC clock | Local implementation and clock-control evidence | Capture immediately upon receipt, separately from every provider timestamp | Local monotonicity and clock-quality controls | No provider raw-schema right; evidence retention rights still required | Reject missing, naive, or earlier-than-observed receipt | Not applicable to raw schema; implementation open |

No public timestamp is accepted as observed_at.

## 13. `SourceMoneylineSnapshot` field-evidence matrix

| Normalized field | Candidate public provider field or layer | Exact future licensed proof required | Timestamp or context requirement | Identifier-stability requirement | Rights requirement | Rejection or manual-review behavior | Current disposition |
|---|---|---|---|---|---|---|---|
| source_id | ALARIUM Price Source A pipeline identity | Equality with the associated SourceEvent and authorized operation | Same request and evidence context | Stable local version | Right to identify pipeline | Reject mismatch | Not applicable to raw schema; implementation open |
| provider_event_id | Candidate event ID | Exact equality with associated SourceEvent and source response | Same response or demonstrably atomic event context | Current/history, bulk/single, replay, correction stability | Right to persist alias | Reject mismatch or unexplained replacement | Open |
| provider_market_id | h2h key or optional market source ID | Durable market identity, scope, uniqueness, and licensed availability | Same bookmaker and update context as both outcomes | Test current/history, replay, corrections, and replacement | Right to persist market identity | Reject absent, ambiguous, or unstable identity | Open |
| canonical_event_id | Authoritative association, not a price-provider field | Exact equality with associated SourceEvent canonical identity | Same authoritative schedule observation | Stable mapping lineage | Right to persist association | Reject mismatch; no fuzzy acceptance | Open |
| market_type | h2h candidate | Proof it normalizes to team moneyline | Same sportsbook and market context | Stable semantic meaning over time | Right to store normalized classification | Reject incompatible or ambiguous contract | Open |
| market_scope | h2h plus sportsbook rules candidates | Proof of full-game team-to-win scope | Same context as prices and rules version | Stable or versioned rule meaning | Right to retain rules reference and classification | Reject regulation-only, period, derivative, alternate, or multi-leg scope | Open |
| market_status | Event, market, and update context | Strictly pre-event and not live, suspended, closed, or unknown | Proven at observation time and before scheduled start | Test transitions, replay, and correction | Right to retain status | Reject unsupported status | Open |
| includes_overtime | No sufficient public field | Written sportsbook-level proof that all required overtime is included | Applicable rules version effective at observation | Versioned rule continuity | Right to store rules and normalized flag | Reject false, missing, ambiguous, or conflicting proof | Open |
| scheduled_start_at | Candidate commence time plus authoritative schedule | Equality with associated SourceEvent and authoritative known start | Preserve schedule version known at observation | Append-only reschedule lineage | Right to retain schedule evidence | Reject mismatch | Open |
| observed_at | Wrapper, bookmaker, market, HTTP, and cache timestamps are candidates only | One truthful atomic observation timestamp for the full two-sided snapshot | Strictly before authoritative start and coherent with updates | Precision, ordering, replay, cache, correction stability | Right to retain timestamp lineage | Reject if no accepted timestamp exists | Open |
| received_at | ALARIUM local UTC clock | Local clock and capture implementation | Same receipt context as immutable evidence record | Local monotonicity and clock controls | No raw-schema right; retention still governed | Reject missing or invalid receipt | Not applicable to raw schema; implementation open |
| rules_ref | Sportsbook identity and written rules evidence | Versioned rules covering overtime and exceptional states | Rules effective for sportsbook, event, market, and observation time | Stable version and effective interval | Written right to retain reference or permitted summary | Reject missing, stale, or incompatible rules | Open |
| provenance | Request, headers, context, manifest, and opaque evidence layers | Immutable lineage without credential or payload disclosure | Preserve request, receipt, timestamps, slot, and evidence reference | Stable opaque identifiers and append-only links | Right to retain safe lineage | Reject incomplete provenance | Open |
| outcomes | Candidate outcome names, prices, and optional IDs | Exactly two compatible participating-team outcomes in one atomic context | Same event, book, market, rules, status, and observation | Outcome identity and replay stability | Right to retain outcomes and prices | Reject missing, extra, duplicate, draw, nonparticipant, or mixed context | Open |

## 14. `SourceMoneylineOutcome` field-evidence matrix

| Normalized field | Candidate public provider field or layer | Exact future licensed proof required | Timestamp or context requirement | Identifier-stability requirement | Rights requirement | Rejection or manual-review behavior | Current disposition |
|---|---|---|---|---|---|---|---|
| provider_outcome_id | Outcome name or optional outcome source ID | Durable outcome identity; a name alone is insufficient | Same atomic market context as both prices | Test presence, scope, replay, history, corrections, and replacement | Right to persist outcome alias or source ID | Reject missing, duplicate, ambiguous, or unstable identity | Open |
| team_id | Outcome name or optional participant/source ID | Exact mapping to one authoritative participating team | Same event, team, and market context | Test alias, role, replay, correction, and reschedule behavior | Right to persist mapping | Reject nonparticipant, ambiguous alias, or duplicate team | Open |
| decimal_odds | Candidate outcome price with decimal request format | Finite positive decimal semantics, precision, rounding, and conversion evidence | Same atomic context and timestamp as opposing price | Test exact replay and correction behavior | Right to store raw and normalized price | Reject malformed, non-finite, zero, negative, lossy, or ambiguous value | Open |

## 15. `SourceMoneylineObservation` coherence-evidence matrix

| Normalized invariant | Candidate public provider field or layer | Exact future licensed proof required | Timestamp or context requirement | Identifier-stability requirement | Rights requirement | Rejection or manual-review behavior | Current disposition |
|---|---|---|---|---|---|---|---|
| snapshot.source_id equals event.source_id | ALARIUM pipeline identity | One authorized pipeline identity for both records | Same evidence operation | Stable local version | Right to identify pipeline | Reject mismatch | Not applicable to raw schema; implementation open |
| snapshot.provider_event_id equals event.provider_event_id | Candidate event ID | Exact equality in one compatible provider context | No mixing bulk, single-event, historical, or receipt contexts | Stability across endpoints, replay, and corrections | Right to persist aliases | Reject mismatch | Open |
| snapshot.canonical_event_id equals event.canonical_event_id | Authoritative mapping | Exact common authoritative association | Same authoritative identity and schedule version | Append-only mapping lineage | Right to persist association | Reject mismatch or ambiguity | Open |
| snapshot.scheduled_start_at equals event.scheduled_start_at | Commence time and authoritative schedule | Exact equality after approved normalization | Same schedule observation known at quote time | Append-only reschedule lineage | Right to retain schedule history | Reject mismatch | Open |
| snapshot outcome team IDs equal event home/away team set | Team labels, optional IDs, and authoritative mapping | Exactly the two authoritative participants, no other team | Same atomic event, bookmaker, market, rules, status, and time context | Stable team and outcome mappings | Right to persist mappings | Reject any missing, extra, duplicate, draw, or nonparticipant outcome | Open |

All invariants require one compatible evidence context. Data must not be mixed
across provider pipelines, events, bookmakers, markets, rules, current bulk
responses, current single-event responses, historical bulk responses,
historical single-event responses, requested historical dates, returned
historical snapshots, wrapper timestamps, bookmaker updates, market updates, or
receipt contexts. Any failed invariant rejects the observation.

## 16. Canonical event association and provider event-ID validation

The provider event ID remains an alias. Acceptance requires exact separately
authorized authoritative event identity, matching authoritative participants,
scheduled-start lineage, Regular Season eligibility, Cup classification, and no
unresolved conflict.

Fuzzy matching may assist investigation only and cannot automatically accept a
mapping. Missing, many-to-one, one-to-many, replacement, or conflicting
identities fail closed. Future evidence must test presence, type, scope,
uniqueness, current and historical consistency, bulk and single-event
consistency, exact replay, corrections, reschedules, replacement,
disappearance, and persistence rights.

## 17. Market, bookmaker, source-ID, and outcome-ID validation

Validation must cover provider event ID, provider market ID, bookmaker key,
bookmaker title, optional event source ID, optional market source ID, optional
outcome source ID, provider outcome ID, and participant aliases.

For each identifier, future evidence must establish presence, type, scope,
uniqueness, current-versus-historical consistency, bulk-versus-single-event
consistency, exact replay, correction, reschedule, replacement, disappearance,
and persistence rights.

A market key is not automatically a durable provider_market_id. Optional source
IDs require entitlement and stability testing. Outcome names alone are not
durable outcome IDs. Bookmaker key and title behavior must be tested across
current and historical products and corrections. Any unexplained instability or
ambiguity fails closed.

## 18. Exactly-two-outcome and same-context validation

An eligible snapshot must contain exactly two unique participating-team
outcomes, no draw, no duplicate team, no missing or extra side, no
nonparticipant, and no one-sided quote.

Both prices must share the same event, pipeline, sportsbook, market, rules,
scheduled start, market status, and atomic observation or demonstrably atomic
update context. There is no reconstruction, interpolation, inferred opposing
price, cross-response pairing, stale-side pairing, consensus construction, or
mixing of timestamps.

Current bulk, current single-event, historical bulk, and historical
single-event responses are distinct contexts. Historical snapshots and
incompatible update or receipt contexts cannot be combined.

## 19. Full-game, overtime, rules-reference, and exceptional-rule validation

The h2h label alone is insufficient. Future licensed evidence must prove the
sportsbook-level full-game team-to-win scope and inclusion of all overtime
required by the frozen NBA semantics.

Regulation-only, quarter, half, period, derivative, alternate, multi-leg,
incompatible exchange, and futures contracts fail closed. Versioned rules must
cover overtime, voids, postponement, suspension, abandonment, cancellation,
reschedule, correction, and no-action treatment. The applicable rule version
must be retained through rules_ref with written rights.

## 20. Pre-event classification and scheduled-start boundary validation

The accepted observation time must be strictly earlier than the authoritative
scheduled start known at that time. Exactly-at-start and post-start quotes are
rejected. Delayed actual tipoff does not extend eligibility.

A live, in-play, suspended, closed, or otherwise non-pre-event source
classification is rejected even when another timestamp appears pre-start.
Later schedule changes cannot retroactively rewrite prior eligibility.
Authoritative schedule observations and eligibility decisions remain
append-only.

## 21. Observation, receipt, bookmaker-update, market-update, and wrapper timestamp validation

Future evidence must preserve and evaluate separately:

- requested historical date;
- returned wrapper timestamp, previous_timestamp, and next_timestamp;
- bookmaker update time;
- market update time;
- any other payload timestamp;
- HTTP Date, ETag, Last-Modified, cache-control, Age, and related cache signals;
- local UTC received_at;
- public-document retrieval time;
- manifest slot; and
- opaque raw-evidence reference.

No public timestamp is accepted as observed_at. Licensed evidence must establish
timestamp meaning, timezone, precision, observation scope, atomicity, ordering,
cache interaction, relationship to local receipt and authoritative start,
replay behavior, correction ordering, and stale-data behavior. Inability to
identify one truthful observation time rejects the record.

## 22. Historical snapshot navigation and cadence validation

Future validation must test closest-snapshot-at-or-before behavior,
requested-versus-returned timestamps, monotonic previous and next navigation,
documented and actual cadence, unavailable intervals, gaps, duplicate
timestamps, missing navigation fields, boundary timestamps, and history
availability by season and bookmaker.

Public historical descriptions do not prove completeness, correction coverage,
bookmaker continuity, exact cadence, backfill rights, or licensed retention.

## 23. Replay, duplicate, gap, stale-data, and correction validation

Future validation must cover exact replay, byte identity, semantic identity,
duplicate records, missing snapshots, gaps larger than candidate cadence, stale
bookmaker updates, stale market updates, partially updated bookmaker contexts,
event disappearance, bookmaker disappearance, reschedules, corrected history,
replaced identifiers, changed team labels, changed prices, changed rules, and
append-only correction linkage.

Slot 12 is an experiment, not a retry. Later observations and corrections never
overwrite earlier evidence. Each material change requires linked append-only
observation, receipt, context, and evidence lineage.

## 24. Canonical sportsbook registry requirements

A future canonical sportsbook registry must be provider-neutral and independent
of either aggregator. Each observation must retain provider pipeline, provider
bookmaker key, provider bookmaker title, canonical underlying sportsbook ID,
mapping version, mapping evidence, observation time, and an effective interval
where needed.

The registry must explicitly address aliases, rebrands, skins, exchanges,
state-specific and regional variants, duplicate keys, shared odds, acquired
brands, delisted books, revived keys, ambiguous mappings, and changes between
current and historical products. Ambiguous aliases fail closed.

## 25. Cross-provider duplicate-underlying-source handling

When The Odds API and SportsDataIO carry the same underlying sportsbook, both
observations are preserved with their independent pipeline provenance and any
disagreement, but the canonical underlying sportsbook counts only once for
source independence.

Aggregator duplication cannot become two independent underlying markets. No
automatic numerical conflict threshold is introduced.

## 26. Quote-price format and conversion evidence

Future evidence must establish decimal-format behavior, numeric type, precision,
rounding, finite and positive values, minimum and maximum behavior, suspended or
unavailable prices, corrections, historical replay, bookmaker-native versus
provider-normalized representation, whether conversion occurred, deterministic
conversion rules if ever required, and rights to store raw and normalized
prices.

A requested decimal format does not prove lossless source representation.
Invalid, non-finite, zero, negative, malformed, lossy, or ambiguous prices fail
closed.

## 27. Quota-cost and response-header evidence

Future evidence must resolve exact account quota, reset window, current and
historical endpoint costs, bookmaker-group and market-count costs, source-ID
cost, endpoint-specific and account-wide cost, and the cost of empty, failed,
unauthorized, redirected, 429, timed-out, and 5xx requests.

It must establish quota headers, their semantics and update behavior, overage
behavior, and exhausted-quota behavior. Public formulas are candidates only and
are not account entitlement, quota reservation, charging proof, or spending
authorization.

## 28. Rate-limit, 429, timeout, retry, and backoff requirements

Future evidence must resolve account-wide requests per second,
endpoint-specific and shared-product limits, burst behavior, 429 meaning,
timeouts, connection failures, 5xx and maintenance behavior, permitted and
prohibited retries, backoff, jitter, redirects, idempotency, and hidden SDK or
client retries.

Planning controls override generic guidance: concurrency is exactly one and the
provider retry budget is zero. There is no automatic retry, backoff request,
hidden retry, redirect retry, substitute request, exploratory recovery,
endpoint expansion, or bookmaker expansion. An error is evidence, not
permission to retry.

## 29. Outage, partial-coverage, recovery, and missed-interval handling

Future evidence must resolve official status signals, account-specific outage
behavior, partial bookmaker coverage, partially updated responses, delayed
responses, stale data, event or bookmaker disappearance, recovery, backfill
rights, missed-snapshot and missed-correction recovery, service-level
commitments and exclusions, and incident evidence retention.

Recovery cannot create an unnumbered request. Failed and blocked slots remain
failed or blocked, and dependent slots stop.

## 30. Commercial and licensed-rights question set

Current written evidence must answer every one of these questions before active
preflight:

- Who is the legal customer and contracting entity?
- What exact product, API version, account, plan, subscription, and entitlement
  apply?
- Which current and historical NBA endpoints, bookmakers, and optional source
  identifiers are entitled?
- Which environments, request volume, and quota are permitted?
- Are internal research, betting-related analysis, paper decision support, and
  sportsbook-specific analysis authorized?
- Are raw-response acquisition and encrypted temporary storage authorized?
- May normalized records and provider event, market, bookmaker, outcome,
  participant, and source identifiers be persisted?
- May historical point-in-time observations and correction history be retained,
  and for how long?
- What archival, ordinary backup, cloud backup, removable backup, deletion,
  deletion propagation, cryptographic-erasure, and destruction-certification
  rules apply?
- May derived and de-vigged data be created and retained?
- How may data be used as model input, and how are model outputs treated?
- What internal and external display, attribution, redistribution, and support
  disclosure are permitted?
- What schema-documentation and fixture rights exist?
- Are development, CI, and paper-environment uses permitted?
- What post-termination access, retention, deletion, and certification apply?

Public terms identify restrictions and unresolved questions only. Every
commercial and licensed-rights question remains open.

## 31. Raw and normalized storage, retention, archival, backup, and deletion

No raw evidence may be acquired until storage rights, retention duration,
backup policy, deletion method, confidential-workspace controls, authorized
person, and reviewer are confirmed.

Future written evidence must separately resolve raw acquisition, encrypted
temporary raw storage, normalized persistence, every provider identifier,
point-in-time history, correction history, retention duration, archives,
ordinary and cloud backups, removable media, deletion propagation,
cryptographic erasure, and destruction certification.

No default or indefinite retention and no default backup are permitted.
Approved copies must be access controlled, encrypted, time bounded, and
deletable. Uncertainty blocks acquisition.

## 32. Derived-data, model-use, display, redistribution, and post-termination rights

Written rights must resolve derived-data and de-vigged-data creation and
retention, model inputs and outputs, internal display, external display,
attribution, redistribution, support disclosure, schema documentation, fixture
creation, development and CI use, and post-termination access, retention,
deletion, and certification.

No storage, retention, backup, derived-data, display, redistribution, fixture,
or post-termination gate is passed.

## 33. Exact 24-slot future request manifest

This manifest is a non-executable future design. It is not authorized.

### Immutable controls

- sport: basketball_nba
- market: h2h
- dateFormat=iso
- oddsFormat=decimal
- includeSids=true only if entitled and separately authorized
- includeLinks=false
- includeBetLimits=false
- includeRotationNumbers=false
- exact HQ-approved bookmakers list of one to three keys
- no regions fallback, market expansion, endpoint substitution, exploratory
  request, or parameter addition
- concurrency exactly one and retry budget zero
- redirects outside an approved official API host stop the run
- every attempted request consumes its slot
- blocked or unused slots remain unused and cannot be replaced
- Slot 12 is a replay experiment, not a retry
- a missing exact bookmaker allowlist blocks active preflight

### Deterministic authoritative anchors

**C1** is the earliest future non-Cup NBA Regular Season event whose
authoritative identity is separately established and whose authoritative start
is at least 60 minutes after Slot 1 receipt. Sort by scheduled UTC, canonical
event ID, then provider event ID. If none qualifies, Slots 2 and 3 remain unused.

**H1** is the earliest eligible non-Cup event in the latest fully completed NBA
Regular Season for which licensed historical evidence is authorized.

**H2** is the latest eligible non-Cup event in the immediately preceding fully
completed NBA Regular Season for which licensed historical evidence is
authorized.

**H3** is the earliest authoritative NBA Cup-related event in the latest fully
completed season for which licensed historical evidence is authorized. It is a
negative-scope test and must never enter the eligible V1 market family.

Anchor selection requires separately authorized authoritative identity
evidence. Team labels and approximate times are insufficient.

### Numbered slots

In the table, common fixed scope means basketball_nba, h2h, ISO timestamps,
decimal odds, the exact approved bookmaker allowlist where odds are requested,
and the separately approved source-ID setting. All evidence retention is
subject to written rights and the approved confidential workspace.

| Slot | Endpoint class | Dependencies | Deterministic target and requested time | Fixed parameter scope | Validation purpose | Candidate cost | Evidence to retain | Stop and dependent-slot behavior | Current disposition |
|---:|---|---|---|---|---|---:|---|---|---|
| 1 | Current events | Authorized future-event pool and endpoint entitlement | Discover C1 alias in approved future window | basketball_nba; bounded time window; ISO | Exact current alias discovery and schedule comparison | 0 | Alias, participants, commence time, HTTP/cache/quota metadata, receipt, slot, opaque reference | No exact qualifying authoritative match leaves Slots 2–3 unused | Open; unauthorized |
| 2 | Current sport odds | Slot 1 C1 match; rules; entitlement; bookmaker allowlist | C1 only through eventIds | Common fixed scope | Current bulk context and complete bookmaker markets | 1 | Event, book, market, outcomes, prices, update layers, HTTP/cache/quota, receipt, slot, opaque reference | Missing C1, book list, rules, or entitlement blocks; Slot 3 stops on prerequisite failure | Open; unauthorized |
| 3 | Current single-event odds | Slots 1–2 scope and identity coherence | C1 | Scope identical to Slot 2 | Bulk-versus-single-event coherence | 1 | Same evidence classes as Slot 2 with distinct response context | Any scope or identity mismatch stops; no replacement | Open; unauthorized |
| 4 | Historical events | Authorized H1 anchor, history entitlement, rights | H1 at start minus 24 hours; narrow commence window | basketball_nba; ISO; exact approved window | Discover exact historical H1 alias | at most 1 | Requested date, returned navigation, alias, participants, start, HTTP/cache/quota, receipt, slot, opaque reference | No exact alias leaves Slots 7–12 unused | Open; unauthorized |
| 5 | Historical events | Authorized H2 anchor, history entitlement, rights | H2 at start minus 24 hours; narrow commence window | basketball_nba; ISO; exact approved window | Discover exact historical H2 alias | at most 1 | Same discovery evidence as Slot 4 | No exact alias leaves Slots 13–18 unused | Open; unauthorized |
| 6 | Historical events | Authorized H3 anchor, history entitlement, rights | H3 at start minus 24 hours; narrow commence window | basketball_nba; ISO; exact approved window | Discover exact Cup-related H3 alias | at most 1 | Same discovery evidence as Slot 4 plus Cup association | No exact alias leaves Slots 19–24 unused | Open; unauthorized |
| 7 | Historical sport odds | Slot 4 exact H1 alias and all global prerequisites | H1 minus 60 minutes, filtered to H1 | Common historical fixed scope | H1 historical bulk baseline | 10 | Full historical evidence set below | Missing target or context stops dependent H1 comparisons | Open; unauthorized |
| 8 | Historical single-event odds | Slot 4 exact H1 alias and all global prerequisites | H1 minus 60 minutes | Common historical fixed scope | H1 single-event baseline | 10 | Full historical evidence set below | Failure blocks exact replay comparison; no retry | Open; unauthorized |
| 9 | Historical single-event odds | Slot 4 exact H1 alias and all global prerequisites | H1 minus 1 second | Common historical fixed scope | Strict pre-start boundary | 10 | Full historical evidence set below | Missing or non-atomic target is evidence; no substitute | Open; unauthorized |
| 10 | Historical single-event odds | Slot 4 exact H1 alias and all global prerequisites | H1 plus 1 second | Common historical fixed scope | Post-start rejection behavior | 10 | Full historical evidence set below | Scope or identity failure stops; result never becomes eligible | Open; unauthorized |
| 11 | Historical single-event odds | Slot 4 exact H1 alias and all global prerequisites | H1 plus 10 minutes | Common historical fixed scope | In-play or post-start behavior | 10 | Full historical evidence set below | Scope or identity failure stops; result never becomes eligible | Open; unauthorized |
| 12 | Historical single-event odds exact replay | Slot 8 completed without disqualifying incident | Exact replay of Slot 8 request | Exactly Slot 8 scope | Byte and semantic identity, navigation, ID stability, quota evidence; not a retry | 10 | Full historical evidence plus comparison to Slot 8 | Any scope difference blocks; no third attempt | Open; unauthorized |
| 13 | Historical sport odds | Slot 5 exact H2 alias and all global prerequisites | H2 minus 60 minutes, filtered to H2 | Common historical fixed scope | H2 historical bulk baseline | 10 | Full historical evidence set below | Missing target or context stops dependent H2 comparisons | Open; unauthorized |
| 14 | Historical single-event odds | Slot 5 exact H2 alias and all global prerequisites | H2 minus 60 minutes | Common historical fixed scope | H2 single-event baseline | 10 | Full historical evidence set below | Failure is evidence; no retry or substitute | Open; unauthorized |
| 15 | Historical single-event odds | Slot 5 exact H2 alias and all global prerequisites | H2 minus 1 second | Common historical fixed scope | Strict pre-start boundary | 10 | Full historical evidence set below | Missing or non-atomic target is evidence; no substitute | Open; unauthorized |
| 16 | Historical single-event odds | Slot 5 exact H2 alias and all global prerequisites | H2 plus 1 second | Common historical fixed scope | Post-start rejection behavior | 10 | Full historical evidence set below | Result never becomes eligible; no substitute | Open; unauthorized |
| 17 | Historical single-event odds | Slot 5 exact H2 alias and all global prerequisites | H2 plus 10 minutes | Common historical fixed scope | In-play or post-start behavior | 10 | Full historical evidence set below | Result never becomes eligible; no substitute | Open; unauthorized |
| 18 | Historical single-event odds | Slot 5 exact H2 alias and all global prerequisites | H2 plus 24 hours | Common historical fixed scope | Correction or disappearance behavior | 10 | Full historical evidence set below plus correction linkage | Failure remains evidence; no recovery request | Open; unauthorized |
| 19 | Historical sport odds | Slot 6 exact H3 alias and all global prerequisites | H3 minus 60 minutes, filtered to H3 | Common historical fixed scope | Cup negative-scope bulk baseline | 10 | Full historical evidence set below plus Cup association | H3 remains ineligible; failure stops dependent comparisons | Open; unauthorized |
| 20 | Historical single-event odds | Slot 6 exact H3 alias and all global prerequisites | H3 minus 60 minutes | Common historical fixed scope | Cup negative-scope single-event baseline | 10 | Full historical evidence set below plus Cup association | H3 remains ineligible; no substitute | Open; unauthorized |
| 21 | Historical single-event odds | Slot 6 exact H3 alias and all global prerequisites | H3 minus 1 second | Common historical fixed scope | Cup strict-boundary negative test | 10 | Full historical evidence set below plus Cup association | H3 remains ineligible; no substitute | Open; unauthorized |
| 22 | Historical single-event odds | Slot 6 exact H3 alias and all global prerequisites | H3 plus 1 second | Common historical fixed scope | Cup post-start negative test | 10 | Full historical evidence set below plus Cup association | H3 remains ineligible; no substitute | Open; unauthorized |
| 23 | Historical single-event odds | Slot 6 exact H3 alias and all global prerequisites | H3 plus 10 minutes | Common historical fixed scope | Cup in-play or post-start negative test | 10 | Full historical evidence set below plus Cup association | H3 remains ineligible; no substitute | Open; unauthorized |
| 24 | Historical single-event odds | Slot 6 exact H3 alias and all global prerequisites | H3 plus 24 hours | Common historical fixed scope | Cup correction or disappearance behavior | 10 | Full historical evidence set below plus Cup and correction linkage | H3 remains ineligible; failure creates no recovery request | Open; unauthorized |

For every historical request, preserve separately the requested date, returned
timestamp, previous_timestamp, next_timestamp, target-event presence, provider
event ID, bookmaker keys and titles, market key, optional source IDs, bookmaker
and market update times, prices and outcome aliases, quota headers, HTTP and
cache metadata, local UTC receipt time, result category, manifest slot, and
opaque evidence reference.

### Conditional public-candidate quota arithmetic

| Request class | Arithmetic | Candidate credits |
|---|---:|---:|
| Current events | 1 × 0 | 0 |
| Current odds | 2 × 1 | 2 |
| Historical event discovery | 3 × 1 | 3 |
| Historical sport odds | 3 × 10 | 30 |
| Historical single-event odds | 15 × 10 | 150 |
| **Candidate maximum** |  | **185** |

The calculation assumes one h2h market; an exact one-to-three-bookmaker
allowlist counting as one candidate bookmaker-group or region-equivalent; all
nonempty historical slots executing; no documented optional-source-ID
surcharge; current public formulas; and applicability of those formulas to the
entitled account and endpoint combination.

The 185-credit candidate maximum is not entitlement evidence, a quota
reservation, a guarantee, an account allowance, authorization to spend credits,
proof of error or empty-response charging, proof of redirect or 429 charging,
or execution authorization. All account-specific charging remains open.

## 34. Concurrency-one and retry-zero execution controls

Future controls are concurrency exactly one and provider retry budget zero.
There is no automatic retry, backoff request, hidden SDK or HTTP-client retry,
redirect retry, substitute request, exploratory request, endpoint substitution,
bookmaker substitution, or market substitution.

Every attempt consumes its slot. Failed slots remain failed, blocked slots
remain blocked, and dependent slots stop when prerequisites fail. Slot 12
remains a planned replay experiment.

## 35. Evidence capture, redaction, safe summaries, and deletion records

Authorized evidence capture must preserve manifest slot, operation, endpoint
class, approved parameters, start and finish UTC, local receipt UTC, HTTP
status, public-safe result category, quota and rate-limit headers, HTTP and
cache metadata, opaque credential reference, opaque raw-evidence reference,
retention decision, deletion decision, and incident reference if needed.

No record may contain a credential, API key, authorization header, signed URL,
account identifier, confidential plan data, confidential price data, raw
payload fragment, proprietary schema fragment, confidential filename, personal
contact, or contract number.

Committed safe summaries must be atomic, narrow, redaction reviewed, linked
through opaque references, explicit about confirmed and unconfirmed facts,
explicit about open and failed gates, assigned a revalidation date, and free of
licensed payload content.

Deletion records may state only the opaque evidence reference, deletion method
category, verification status, reviewer, UTC time, remaining approved copies,
and unresolved exception. They contain no confidential data.

## 36. Entry prerequisites and fail-fast stop conditions

Entry requires every approval and evidence item in section 8. Missing, expired,
ambiguous, conflicting, or stale evidence blocks entry.

Stop conditions include entitlement ambiguity, credential exposure, an
unexpected request, unapproved parameter, redirect, retry, quota ambiguity,
unexpected cost, endpoint mismatch, bookmaker mismatch, market mismatch,
workspace or encryption failure, logging failure, disclosure risk, payload
outside scope, request outside its slot, provider incident, or rights conflict.

The affected and dependent slots stop. No repair, replacement, expansion, or
exploratory request is permitted during the operation.

## 37. Exit requirements

Exit requires exact manifest reconciliation; classification of every slot;
redaction-reviewed safe summaries; explicit open and failed gates;
revalidation dates; compliant retention or verified deletion; credential
removal, rotation, or revocation where required; incident containment and safe
recording; reviewer sign-off; and a statement that findings do not authorize
implementation.

Any unresolved rights, security, evidence, manifest, deletion, or incident issue
keeps the applicable gate open.

## 38. Adapter and dependency boundary

Preflight does not authorize an SDK, HTTP client, parser, dependency, provider
module, fixture, poller, scheduler, event matcher, reconciliation component,
persistence path, adapter, runtime ingestion, model use, paper-order
generation, or live behavior.

Passing a provider-specific gate would not make the provider adapter-ready.
Adapter implementation requires separate HQ authorization with an exact
starting checkpoint, separate branch and changed-path allowlist,
provider-specific threat model, dependency and supply-chain review,
authentication and network design, parsing and validation design, logging and
redaction controls, persistence and fixture decisions, normalization mapping,
rejection and manual-review behavior, tests, validation, and commit sequence.

## 39. Remaining open gates

No provider-specific gate passed. Open gates include:

- account, plan, subscription, entitlement, permitted use, credential, and
  endpoint access;
- parameters, payload shape, field presence, and actual response behavior;
- event identity, team identity, Regular Season classification, NBA Cup
  exclusion, and schedule continuity;
- market, bookmaker, outcome, participant, and optional source identifiers;
- exactly-two-outcome atomicity, full-game scope, overtime, rules, and
  pre-event status;
- observation, wrapper, bookmaker, market, HTTP, cache, and receipt timestamps;
- historical coverage, cadence, replay, gaps, stale and partial updates,
  disappearance, reschedules, identifier replacement, and corrections;
- canonical sportsbook mapping and cross-provider deduplication;
- decimal price semantics, conversion, precision, and correction;
- quota, charging, rate limits, retries, outages, recovery, backfill, and SLA;
- storage, retention, archival, backup, deletion, erasure, and certification;
- derived data, de-vigging, model use, display, attribution, redistribution,
  support disclosure, and post-termination handling;
- workspace, credential, logging, disclosure, and incident security;
- fixture approval, dependency and supply-chain review, and adapter
  authorization.

Every one is open, blocking, and unexercised.

## 40. Explicit exclusions and current conclusion

Stage 6C does not create, obtain, perform, validate, implement, or authorize:

- provider contact; an account or trial; terms acceptance; subscription;
  entitlement; plan or product selection;
- a credential, secret-store entry, authentication, API request, interactive
  console, or execution of a public example;
- licensed, authenticated, confidential, or customer-only documentation;
- a sample, response, payload, proprietary schema, confidential commercial
  evidence, confidential workspace content, or fixture;
- population of run/provider_preflight/;
- an SDK, HTTP client, parser, dependency, provider module, poller, scheduler,
  matcher, reconciliation component, persistence path, or adapter;
- a provider-neutral contract change, NBA semantic change, persistence or
  database change, event matching, reconciliation, strategy or model work, or
  price-source implementation;
- Sportradar manifest execution or SportsDataIO planning or implementation;
- paper-execution expansion, paper-order generation, real-money behavior, or
  live behavior.

The Odds API remains conditional Price Source A only. It remains unauthorized
and has not entered or passed active preflight. No provider-specific gate
passed, and every commercial and licensed gate remains open.

The exact 24-slot manifest is not authorized for execution. Provider concurrency
remains one and provider retry budget remains zero. Sportradar remains
unauthorized and its manifest remains unexecuted. SportsDataIO remains
conditional Price Source B and has not entered preflight.

No provider interaction or implementation occurred. Execution remains
paper-only and ALARIUM_LIVE_ENABLED=false. Separate HQ approval is required
before active preflight, and another separate HQ approval is required before
adapter implementation.
