# NBA V1 source-role audit

- **Status:** Conditional source-role selection
- **Date:** 2026-07-14
- **Decision record:** [ADR-0007](../adr/0007-select-v1-source-roles.md)
- **Normative market specification:**
  [NBA Regular Season full-game moneyline](../markets/nba_regular_season_moneyline.md)
- **Normalized contract reference:** [Data contracts](../DATA_CONTRACTS.md)

## 1. Decision summary

Stage 5 conditionally assigns the following provider roles for later licensed preflight:

- **Price source A:** The Odds API.
- **Price source B:** SportsDataIO Betting Odds API and historical odds offering.
- **Authoritative event and outcome source:** Sportradar NBA API v8.

Sportradar's NBA league reference game identifier is the candidate canonical official NBA game
identifier. The Sportradar GUID is a provider identifier and is not the candidate canonical key.

These are source-role selections only. No provider has passed implementation authorization.
Public documentation does not replace subscription review, licensed sample access, technical
validation, threat modeling, or separate implementation approval.

Direct automated use of NBA.com, undocumented NBA website endpoints, and NBA.com scraping is not
approved. The current published NBA.com terms impose material restrictions on NBA statistics and
gambling-related or commercial use. Direct integration remains blocked without explicit permission
or a separately approved legal and licensing determination.

## 2. Evidence classifications

This audit uses four evidence classifications:

- **Verified:** Supported by reviewed official public provider documentation.
- **Sample validation required:** Must be established from authorized licensed responses or an
  approved provider sandbox.
- **Commercial confirmation required:** Must be confirmed in the applicable order form,
  subscription terms, data license, or written provider authorization.
- **Implementation blocker:** Missing, conflicting, or ambiguous evidence that prohibits adapter
  work.

A public schema name or marketing statement is not proof that a specific account, plan, endpoint,
season, sportsbook, timestamp, or historical interval is available.

## 3. Provider-role matrix

| Role | Conditional provider | Publicly documented basis | Stage 5 disposition |
| --- | --- | --- | --- |
| Price source A | The Odds API | NBA sport key, head-to-head market family, bookmaker prices, and paid historical snapshots | Selected for preflight; blocked from implementation |
| Price source B | SportsDataIO Betting Odds API and historical odds | Authenticated betting products, sportsbook and moneyline schema elements, and historical infrastructure | Selected for preflight; blocked from implementation |
| Authoritative event and outcome | Sportradar NBA API v8 | NBA schedules, game identifiers, league reference IDs, season metadata, tournament indicators, statuses, and scores | Selected for preflight; blocked from implementation |
| Direct NBA.com use | None | Published use restrictions create unresolved legal and licensing risk | Not selected; direct automation and scraping blocked |

## 4. Contract-capability matrix

The Stage 4 models remain the accepted normalized boundary. Provider fields must be mapped into
those models outside the contracts, and only after all required evidence is available.

| Contract or protocol | The Odds API | SportsDataIO | Sportradar NBA API v8 |
| --- | --- | --- | --- |
| `SourceEvent` | Partial candidate capability: provider event ID, NBA key, teams, and commence time are documented. Canonical NBA identity, season type, NBA Cup status, and accepted status semantics are unresolved. | Partial candidate capability: betting-event or game identifiers, participants, start information, and related metadata are documented. Exact endpoint payload and canonical NBA identity mapping are unresolved. | Strong candidate event capability: schedule metadata, teams, season type, tournament indicator, status, and league reference ID are documented. Exact league-reference semantics and stability require sample validation. |
| `SourceMoneylineSnapshot` | Partial candidate capability: `h2h`, bookmaker observations, prices, and historical snapshot timestamps are documented. Full-game scope, overtime, rules evidence, exact observation semantics, and durable outcome identity remain unresolved. | Partial candidate capability: moneyline, full-game metadata, sportsbook identity, outcome prices, and created or updated fields appear in official dictionaries. Exact NBA payload, point-in-time semantics, historical granularity, and rules evidence remain unresolved. | Not selected for this contract. The authoritative provider must not substitute for a price source. |
| `SourceMoneylineObservation` | Blocked until event identity, two-sided snapshot completeness, schedule agreement, timestamp semantics, and contract rules are proven together. | Blocked until event identity, two-sided snapshot completeness, schedule agreement, timestamp semantics, and contract rules are proven together. | Not selected for this contract. |
| `OfficialGameOutcome` | Not accepted as authoritative. Any score or result information from a price provider cannot automatically settle an event. | Not accepted as authoritative. Any score or result information from a price provider cannot automatically settle an event. | Candidate capability: game status, participants, scores, season metadata, tournament indicator, and league reference ID are documented. Final-status normalization, correction detection, observation timestamps, and licensed usage remain blockers. |
| `MarketPriceSource` | Conditional candidate only. Endpoint, account, history, identity, rules, retention, and security gates remain open. | Conditional candidate only. Endpoint, account, history, identity, rules, retention, and security gates remain open. | Not selected and must not satisfy a price-source role. |
| `OfficialOutcomeSource` | Not selected. | Not selected. | Conditional candidate only. Canonical-key behavior, terminal status, corrections, timestamps, rights, and security gates remain open. |

## 5. The Odds API capability audit

### 5.1 Verified from official public documentation

- NBA is represented by the `basketball_nba` sport key.
- The `h2h` market is the documented head-to-head or moneyline market family.
- Odds responses document provider event IDs, commence times, home and away teams, bookmakers,
  outcomes, and prices.
- Historical odds are point-in-time snapshots associated with a requested timestamp.
- Historical access is paid-plan functionality.
- Historical responses document a snapshot timestamp and adjacent snapshot navigation.
- The provider aggregates sportsbook data and warns that data can contain errors or delays.
- Published terms restrict resale, repackaging, and redistribution of standalone raw data.
- API credentials are private and must not be exposed.

### 5.2 Missing or ambiguous contract evidence

Public documentation does not establish all fields required by `SourceEvent`:

- No documented authoritative official NBA game identifier is established.
- Provider event IDs are aliases, not accepted canonical NBA game identifiers.
- Team names and commence times alone cannot create an accepted canonical mapping.
- Official NBA Regular Season classification is not proven.
- NBA Cup exclusion is not proven.
- Exact schedule-change and event-continuity behavior is not proven.
- Exact provider event status normalization into the scheduled-only contract is unresolved.

Public documentation does not establish all fields required by `SourceMoneylineSnapshot`:

- The `h2h` label alone does not prove the frozen full-game contract.
- Explicit inclusion of all required overtime is not proven for every represented sportsbook.
- Applicable void, postponement, abandonment, and exceptional-status rules are not supplied as
  normalized rules evidence.
- A durable provider market identifier suitable for `provider_market_id` is not yet proven.
- Durable provider outcome identifiers and their plan-dependent availability are unresolved.
- The correct source for `observed_at` is unresolved where snapshot, bookmaker, market, and
  ingestion timestamps differ.
- The documented response shape does not by itself prove that every accepted NBA observation
  contains exactly two compatible team outcomes.
- Pregame versus live or suspended-state evidence must be validated for the selected endpoints and
  account.
- Historical corrections, replay behavior, and snapshot precision require validation.

### 5.3 Licensed sample-access validation required

Before coding, authorized samples must demonstrate:

- The exact NBA endpoints, parameters, markets, regions, bookmakers, and response schemas.
- The subscribed plan's historical availability for the required research interval.
- Actual snapshot cadence and timestamp precision across that interval.
- Which timestamp can truthfully populate `observed_at`.
- Which local timestamp populates `received_at`.
- Stable provider event, market, bookmaker, and outcome aliases.
- Complete two-sided pre-event NBA moneyline observations.
- Behavior around reschedules, postponements, market suspension, and event start.
- Whether provider source IDs survive historical replay and later correction.
- Data-quality behavior for duplicate, missing, stale, or contradictory observations.

### 5.4 Commercial confirmation required

The applicable subscription and written terms must explicitly resolve:

- Internal analytical use.
- Point-in-time persistence.
- Retention duration.
- Archival and backup copies.
- Derived-data creation.
- Raw-response storage.
- Access by development, CI, and production-like paper environments.
- Redistribution and display restrictions.
- Use in betting analytics and research.
- Post-termination deletion or retention obligations.

Raw provider data must not be redistributed or committed to Git.

### 5.5 Implementation blockers

Any unresolved item above blocks a The Odds API adapter. In particular, no adapter may begin
without canonical identity evidence, explicit full-game and overtime rules evidence, approved
timestamps, historical access, bookmaker mapping, persistence rights, credentials design, and
separate implementation approval.

## 6. SportsDataIO capability audit

### 6.1 Verified from official public documentation

- Access is authenticated using an API key and is subscription-dependent.
- SportsDataIO offers betting data products and historical odds infrastructure.
- Official documentation states that older odds are handled through historical infrastructure.
- Official NBA data dictionaries expose betting-related concepts including betting events,
  markets, outcomes, sportsbook identity, moneyline values, game identifiers, teams, start
  information, and created or updated fields.
- Data dictionaries include full-game and moneyline terminology.
- Published website terms prohibit unauthorized robot, spider, scraper, or similar automated
  access.
- Any candidate integration must use an authorized API and applicable license, not generic website
  scraping.

### 6.2 Missing or ambiguous contract evidence

Public documentation and marketing material alone do not establish:

- The exact subscribed NBA betting endpoints available to ALARIUM.
- The exact current and historical payloads returned by those endpoints.
- A source timestamp with semantics sufficient for `observed_at`.
- The granularity and continuity of historical NBA snapshots.
- Whether a historical record represents an atomic two-sided point-in-time snapshot.
- Stable sportsbook identifiers across current and historical products.
- Stable market and outcome identifiers across replay and correction.
- Full-game and all-required-overtime rules for each accepted sportsbook market.
- Void, postponement, abandonment, correction, and exceptional-status rules.
- An authoritative official NBA game identifier.
- A deterministic mapping from SportsDataIO identifiers to the candidate canonical Sportradar
  league reference identifier.
- NBA Regular Season and NBA Cup classification sufficient for the frozen V1 scope.
- Retention, persistence, backup, and betting-analytics rights.
- Sufficient sportsbook, date, and market coverage.

No coverage claim may be accepted from marketing text alone.

### 6.3 Licensed sample-access validation required

Authorized samples must demonstrate:

- Exact endpoints, versions, query parameters, and authentication behavior.
- Exact NBA event, market, outcome, sportsbook, and price fields.
- Pregame versus live classification.
- Source timestamp meaning, timezone, precision, and correction behavior.
- Historical snapshot cadence, availability, and replay behavior.
- Complete home and away moneyline observations from one compatible context.
- Stable provider IDs for events, markets, outcomes, teams, and sportsbooks.
- Behavior around reschedules, postponements, suspensions, and event start.
- Rules lineage that can support `rules_ref`.
- Deterministic association with the authoritative canonical event.
- Missing, duplicate, stale, one-sided, and contradictory record behavior.

### 6.4 Commercial confirmation required

The applicable order form and license must explicitly resolve:

- Authorized API products and environments.
- Historical access and backfill rights.
- Internal analytical use.
- Point-in-time persistence and retention.
- Raw-response storage and archival.
- Derived-data rights.
- Redistribution and display limits.
- Betting-analytics use.
- Access after subscription termination.
- Synthetic fixture and schema-documentation permissions.

### 6.5 Implementation blockers

Any unresolved item above blocks a SportsDataIO adapter. Generic website scraping is prohibited
for this project. Only an authorized API integration may be considered after exact payload,
timestamp, rules, coverage, identity, licensing, security, and separate approval gates pass.

## 7. Sportradar NBA API v8 capability audit

### 7.1 Verified from official public documentation

- Sportradar states that it is the official data provider of NBA statistics.
- NBA API v8 access is authenticated.
- NBA feeds document schedules, game records, Sportradar GUIDs, league reference game identifiers,
  teams, scheduled times, season types, tournament indicators, game statuses, and scores.
- The documented game record distinguishes the Sportradar GUID from a league reference identifier.
- The schedule schema documents an in-season-tournament indicator.
- Documented season metadata distinguishes regular-season and tournament-related classifications.
- Documented game statuses include terminal and abnormal states.
- Sportradar documentation distinguishes a completed game from a closed game whose statistics have
  been validated.
- Provider timestamps are documented in UTC or ISO-8601 contexts.

### 7.2 Candidate canonical identity

The candidate canonical ALARIUM event key is the Sportradar NBA league reference game identifier,
not the Sportradar GUID.

This is conditional because public schema documentation alone does not establish:

- That the league reference value is always the official NBA game identifier required by the
  frozen specification.
- Its uniqueness across all relevant seasons and competitions.
- Its stability across corrections, reschedules, venue changes, or provider migrations.
- Whether it is always present for every eligible game.
- Whether historical and current endpoints use identical semantics.
- Whether the license permits its persisted use as ALARIUM's canonical key.

The Sportradar GUID remains a provider alias required to call provider endpoints where applicable.
A future identity map may preserve both values, but Stage 5 implements no map.

### 7.3 `SourceEvent` mapping preflight

Public documentation provides candidate inputs for:

- `provider_event_id` from the Sportradar game GUID.
- `canonical_event_id` from the league reference game identifier, conditionally.
- Home and away team identities.
- Scheduled start.
- Season type.
- NBA Cup or in-season-tournament evidence.
- Provider game status.

Sample validation must still prove:

- Exact endpoint and field availability under the licensed account.
- Accepted mapping to `regular_season`.
- Reliable exclusion of every NBA Cup-labelled event in V1.
- Status normalization to the scheduled-only `SourceEvent` contract.
- Timestamp and correction semantics.
- Schedule continuity through postponement or reschedule.
- Stable canonical and team identity across all selected seasons.

### 7.4 `OfficialGameOutcome` mapping preflight

Automatic resolution must require all of the following:

- The accepted canonical league reference game identifier.
- An accepted final or closed provider status.
- Official home and away team identities.
- Official final scores.
- A unique winner consistent with those scores.
- No material correction.
- Continued NBA Regular Season and non-NBA-Cup eligibility.
- Sufficient source observation and receipt timestamps.

A `complete` status must not automatically be treated as equivalent to the accepted closed or final
state merely because play has ended. Exact status normalization requires sample evidence and an
approved policy.

The following remain unresolved:

- Exact terminal-status mapping into `OfficialGameStatus.FINAL`.
- How material official corrections are detected and timestamped.
- Whether change-log or push products are required to detect corrections safely.
- Which provider field can populate `observed_at`.
- How delayed validation, score corrections, forfeits, suspensions, and no-contest cases appear.
- The permitted persistence and archival treatment of outcome records.

### 7.5 Commercial confirmation required

The applicable Sportradar agreement must explicitly authorize:

- NBA API v8 access and required endpoints.
- Internal research and betting-analytics use.
- Persistent canonical identifiers.
- Point-in-time event and outcome storage.
- Retention, archival, and backup.
- Correction history.
- Derived records and audit evidence.
- Development, CI, and paper environments.
- Display and redistribution limits.
- Post-termination handling.

### 7.6 Implementation blockers

Any unresolved item above blocks a Sportradar adapter. Authentication, canonical-reference
semantics, final-status normalization, correction handling, timestamps, persistence rights,
betting-analytics rights, credential design, threat review, and separate implementation approval
must all pass before coding.

## 8. Source-independence policy

Source independence means all of the following:

- The two price roles use separately contracted provider pipelines.
- A single provider cannot satisfy both price roles.
- Separate vendor pipelines do not imply independent underlying markets.
- A sportsbook quote represented through both aggregators is the same underlying market source.
- The same sportsbook quote must not be counted twice.
- Future reconciliation must maintain canonical sportsbook identities across providers.
- Cross-provider observations from the same sportsbook must be deduplicated or treated as
  corroborating transport observations, not independent prices.
- Provider-specific sportsbook names or IDs are aliases until mapped to a canonical sportsbook.
- The authoritative outcome provider cannot substitute for a price source.
- A price provider's event status, score, or result feed cannot automatically settle an event.
- Source disagreement must be preserved as evidence rather than overwritten.
- Missing source B does not transform source A into consensus.
- A fallback pipeline using the same provider does not satisfy independence.

Stage 5 defines no arbitrary numerical disagreement or outlier threshold. Threshold design belongs
to the later reconciliation and data-quality stage and requires empirical evidence.

## 9. Licensing and redistribution constraints

### 9.1 The Odds API

- Raw data must not be resold, repackaged, or redistributed as a standalone product.
- Raw provider data must not be committed to Git.
- Exact internal persistence, historical retention, archival, derived-data, and analytical-use
  permissions require confirmation against the purchased subscription and applicable terms.
- API credentials must remain private.

### 9.2 SportsDataIO

- Access must use an authorized API product and subscription.
- Unauthorized website scraping or generic automated extraction is not an approved integration
  path.
- Exact persistence, retention, historical use, derived-data, display, redistribution, and
  betting-analytics rights require written license confirmation.
- Marketing material cannot establish licensed coverage.

### 9.3 Sportradar

- Access is authenticated and commercially licensed.
- Exact persistence, archival, correction-history, derived-data, canonical-ID, display,
  redistribution, and betting-analytics rights require confirmation in the applicable agreement.
- Official-provider status does not itself grant ALARIUM a right to ingest or retain data.

### 9.4 NBA.com

- Direct automated use, undocumented endpoint use, and scraping are not approved.
- Published restrictions on NBA statistics, gambling-related activity, commercial use, and
  database use create a material unresolved licensing issue.
- No direct adapter may be considered without explicit permission or a separately approved legal
  and licensing determination.

## 10. Canonical-identity strategy

The candidate canonical event key is the Sportradar NBA league reference game identifier.

A future implementation may accept a provider-to-canonical mapping only when all required evidence
agrees:

- Candidate official league reference game identifier.
- Official home-team identity.
- Official away-team identity.
- Official season type.
- NBA Cup exclusion.
- Official scheduled start.
- Event continuity and status sufficient for the requested operation.

The Odds API and SportsDataIO event IDs remain provider aliases. Team names, abbreviations, cities,
and commence times alone are insufficient to create an accepted canonical match.

If a price provider does not expose the authoritative identifier directly, a later matching design
must obtain deterministic corroboration through licensed evidence or send the case to manual
review. Fuzzy matching may assist investigation but cannot automatically accept a mapping.

No event-matching implementation is included in Stage 5.

## 11. Fail-closed conflict and outage behavior

| Condition | Required behavior |
| --- | --- |
| Missing authoritative game identity | Reject |
| Ambiguous provider-to-canonical match | Reject or require manual review |
| Conflicting home and away participants | Reject |
| Conflicting scheduled start information | Revalidate event identity and quote eligibility |
| Missing season type | Reject |
| Missing NBA Cup evidence | Reject |
| Missing full-game rules evidence | Reject |
| Missing overtime evidence | Reject |
| One-sided or mixed-context snapshot | Reject |
| Duplicate underlying sportsbook quote across aggregators | Do not double-count |
| Material cross-source disagreement | Quarantine for later reconciliation |
| Abnormal official status | Require manual review |
| Material official correction | Require manual review |
| Missing licensing authorization | Do not implement an adapter |
| Provider outage | Preserve the outage; do not silently substitute another role |
| Missing second price source | Do not claim consensus |
| Price-provider score conflicts with authority | Preserve the conflict; do not settle from the price feed |
| Authoritative source unavailable | Do not automatically settle |

No source value is overwritten merely to force agreement. Original provider observations and
conflicts must remain available as append-only evidence.

Stage 5 deliberately establishes no numerical definition of “material” disagreement.

## 12. Credential and raw-payload policy

Stage 6A defines provider-preflight readiness procedures only. The general procedure policy in
[ADR-0008](../adr/0008-provider-preflight-readiness.md) and the
[provider-preflight policy](provider_preflight_policy.md) is approved, but provider-specific
evidence remains open and adapter implementation remains blocked. No selected provider has passed
provider preflight.

Stage 6A activated no provider account; obtained no trial, subscription, or product entitlement;
created no credential or provider secret-store entry; made no provider request; acquired no
licensed response; created no fixture; and introduced no SDK, HTTP client, provider module,
parser, network dependency, other implementation dependency, or adapter.

The approved general policy establishes:

- Managed credential storage outside Git, least-privilege scoping, ephemeral injection, rotation,
  revocation, redaction, and incident response. No credential exists, and no provider secret-store
  entry was created or tested. Provider-specific credential issuance, product and environment
  scope, injection, rotation exercise, and revocation exercise remain open.
- Hand-authored, minimal, clearly synthetic fixtures that are provider-neutral by default, with
  review that prohibits fixtures derived from licensed responses. No fixture was created.
  Provider-specific schema-disclosure and fixture rights remain unconfirmed, and any
  provider-specific fixture requires separate adapter-phase approval.
- Raw-response authorization, access, encryption, retention-decision, backup, deletion,
  cryptographic-erasure, and disclosure controls. No raw response was requested or acquired.
  Provider-specific storage, retention, archival, backup, derived-data, redistribution, deletion,
  and post-termination rights remain open, and secure-workspace readiness has not been exercised
  with provider evidence.
- A general provider-preflight readiness threat model. No implementation dependency was
  introduced. Provider-specific authentication, network, rate-limit, retry, SDK or HTTP
  dependency, parser, logging, supply-chain, failure-boundary, and adapter threat review remains
  open.

Each policy area remains a fail-closed adapter blocker until its provider-specific evidence and
separate adapter approval are complete.

## 13. Adapter authorization checklist

Listing a gate does not satisfy it. A procedure-policy approval does not satisfy provider-specific
evidence. Every applicable provider gate remains fail-closed, and adapter implementation remains
blocked until the required evidence and separate approval are recorded.

| Gate | Required evidence | Stage 6A readiness status |
| --- | --- | --- |
| Approved subscription or trial access | Account and product entitlement for each selected role | Open; blocks implementation |
| Credential-storage design outside Git | Managed outside-Git storage, least privilege, ephemeral injection, rotation, revocation, redaction, and incident-response design | Policy approved; provider-specific credential evidence open; blocks implementation |
| Exact endpoint and payload evidence | Licensed request and response schemas for required operations | Open; blocks implementation |
| Point-in-time timestamp semantics | Proven source observation time, receipt time, precision, and correction behavior | Open; blocks implementation |
| Historical coverage and granularity | Required NBA dates, cadence, gaps, and replay behavior | Open; blocks implementation |
| Canonical NBA game-ID mapping | Proven Sportradar league-reference semantics and deterministic price-source aliases | Open; blocks implementation |
| NBA Regular Season classification | Reliable season-type normalization | Open; blocks implementation |
| NBA Cup classification | Reliable exclusion evidence for every accepted event | Open; blocks implementation |
| Full-game contract evidence | Provider and sportsbook rules establishing full-game scope | Open; blocks implementation |
| Overtime contract evidence | Provider and sportsbook rules establishing all required overtime | Open; blocks implementation |
| Bookmaker identity mapping | Canonical sportsbook registry and cross-provider alias evidence | Open; blocks implementation |
| Rate limits and retry behavior | Contracted limits, headers, backoff, replay, and idempotency design | Open; blocks implementation |
| Retention and persistence rights | Written internal storage, retention, archival, and deletion permissions | Open; blocks implementation |
| Redistribution restrictions | Written limits for display, logs, tests, support, and derived data | Open; blocks implementation |
| Synthetic fixture policy | Hand-authored, minimal, clearly synthetic, provider-neutral-by-default construction and review policy; licensed-response derivation prohibited | Policy approved; provider-specific schema-disclosure and fixture-rights evidence open; blocks implementation |
| Raw-response handling policy | Authorization, access, encryption, retention-decision, backup, deletion, cryptographic-erasure, and disclosure policy | Policy approved; provider-specific rights and evidence open; not exercised; blocks implementation |
| Threat-model and dependency review | General provider-preflight threat model and provider-specific implementation review requirements | Policy approved; provider-specific dependency and threat review open; blocks implementation |
| Separate adapter approval | Explicitly approved implementation scope and changed paths | Open; blocks implementation |

The four policy-approved rows record procedure readiness only. All provider-specific gates remain
open and blocking, including:

- Account activation, trial, subscription, and product entitlement.
- Endpoint, payload, and authentication evidence.
- Timestamp semantics; historical coverage, cadence, gaps, replay, and corrections.
- Canonical NBA identity and provider aliases; NBA Regular Season classification; and NBA Cup
  exclusion.
- Full-game, overtime, and exceptional-status rules.
- Sportsbook identity, cross-provider aliases, and duplicate-underlying-source handling.
- Rate limits, retries, backoff, outages, replay, and idempotency.
- Provider-specific persistence, retention, archival, backup, derived-data, redistribution,
  display, deletion, and post-termination rights.
- Provider-specific raw-response handling evidence and provider-specific dependency and threat
  review.
- Separate adapter approval.

Unknowns must remain blockers. Commercial access does not prove semantic compatibility. Technical
feasibility does not authorize implementation.

## 14. Explicit unresolved questions

### 14.1 The Odds API

- Which paid plan and endpoints provide the required current and historical NBA coverage?
- What historical periods and actual snapshot intervals are available to the licensed account?
- Which provider timestamp truthfully represents source observation time?
- Are durable market and outcome identifiers available for the selected plan and endpoints?
- How are pre-event, live, suspended, closed, corrected, and rescheduled records represented?
- What official rules prove full-game scope and all-required-overtime inclusion per sportsbook?
- What retention, backup, derived-data, and internal betting-analytics uses are licensed?
- How are sportsbook identities maintained across regions and historical records?

### 14.2 SportsDataIO

- Which exact NBA betting and historical endpoints are licensed?
- What exact payloads are returned for current and historical pregame moneylines?
- Which timestamp represents the sportsbook observation rather than provider processing time?
- What is the historical snapshot cadence and gap behavior?
- Are sportsbook, market, outcome, team, and event IDs stable across products and corrections?
- What rules evidence proves full-game scope, overtime inclusion, and exceptional-status treatment?
- How can SportsDataIO events be deterministically associated with the candidate canonical event?
- What persistence, retention, derived-data, fixture, and betting-analytics rights are granted?

### 14.3 Sportradar

- Is the NBA league reference game identifier the official NBA game ID required by the frozen
  specification?
- Is that reference unique, stable, always present, and historically consistent?
- What status or combination of fields is sufficient for accepted final or closed normalization?
- How are official score corrections, winner corrections, forfeits, suspensions, and no contests
  communicated?
- Which timestamp represents the authoritative observation or correction time?
- Are change-log or push products required for reliable correction detection?
- What canonical-ID, persistence, archival, derived-data, and betting-analytics uses are licensed?

### 14.4 Cross-provider design

- What canonical team registry and alias evidence will be used?
- What canonical sportsbook registry and alias evidence will be used?
- What deterministic evidence can connect price-source aliases to the authoritative game?
- How will reschedules and provider ID replacement preserve event continuity?
- How will duplicate sportsbook observations be identified across aggregators?
- How will disagreements be quarantined without inventing thresholds?
- How will outages, retries, replay, and partial historical gaps remain visible?

## 15. Explicit Stage 5 exclusions

Stage 5 does not add or authorize:

- Provider Python modules.
- Provider adapters.
- HTTP clients.
- SDKs.
- Dependencies.
- Environment variables.
- API keys or credentials.
- Raw provider payloads.
- Provider fixtures.
- Pollers or schedulers.
- Database tables or migrations.
- Persistence code.
- Event-matching code.
- Reconciliation code.
- Numerical disagreement thresholds.
- De-vig calculations.
- Model training.
- Strategy logic.
- Paper orders.
- Live execution.
- Multi-market scope.
- Multi-league scope.
- NBA.com automation or scraping.

The Stage 4 contracts and frozen NBA moneyline semantics remain unchanged.

## 16. Official evidence reviewed

The following official public documentation was reviewed on 2026-07-14. These references establish
only the limited public claims identified above.

### The Odds API

- <https://the-odds-api.com/liveapi/guides/v4/>
- <https://the-odds-api.com/historical-odds-data/>
- <https://the-odds-api.com/terms-and-conditions.html>

### SportsDataIO

- <https://sportsdata.io/developers/api-documentation/nba>
- <https://sportsdata.io/developers/data-dictionary/nba>
- <https://sportsdata.io/live-odds-api>
- <https://sportsdata.io/vault>
- <https://sportsdata.io/terms-of-service>

### Sportradar

- <https://developer.sportradar.com/basketball/reference/nba-overview>
- <https://developer.sportradar.com/basketball/reference/nba-schedule>
- <https://developer.sportradar.com/basketball/reference/nba-game-summary>
- <https://developer.sportradar.com/basketball/reference/nba-faq>
- <https://developer.sportradar.com/terms-and-conditions>

### NBA.com

- <https://www.nba.com/termsofuse>
