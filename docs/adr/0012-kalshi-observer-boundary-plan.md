# ADR-0012: Define the Kalshi observer and executor trust boundary

## 1. Title, status, date, stage, and normative links

- **Status:** Proposed
- **Date:** 2026-07-27
- **Stage:** 6E — Kalshi Observer and Executor Trust-Boundary Authorization Plan
- **Architecture:** [Architecture](../ARCHITECTURE.md)
- **Security policy:** [Security policy](../../SECURITY.md)
- **Risk policy:** [Risk policy](../RISK_POLICY.md)
- **Compliance gate:** [Venue and compliance gate](../COMPLIANCE_GATE.md)
- **Validation protocol:** [Validation protocol](../VALIDATION_PROTOCOL.md)
- **Roadmap:** [Roadmap](../ROADMAP.md)
- **Paper-foundation closure:** [ADR-0004](0004-v0-paper-foundation-closure.md)
- **V1 market selection:** [ADR-0005](0005-select-nba-regular-season-moneyline.md)
- **Frozen V1 semantics:** [ADR-0006](0006-freeze-nba-moneyline-semantics.md)
- **Conditional source roles:** [ADR-0007](0007-select-v1-source-roles.md)
- **Provider-preflight readiness:** [ADR-0008](0008-provider-preflight-readiness.md)
- **Sportradar planning:** [ADR-0009](0009-sportradar-preflight-authorization-plan.md)
- **The Odds API planning:** [ADR-0010](0010-the-odds-api-preflight-authorization-plan.md)
- **SportsDataIO planning:** [ADR-0011](0011-sportsdataio-preflight-authorization-plan.md)
- **Provider-preflight policy:**
  [Provider-preflight policy](../sources/provider_preflight_policy.md)
- **Data-contract documentation:** [Data contracts](../DATA_CONTRACTS.md)
- **Provider-neutral source contracts:**
  [`source_contracts.py`](../../src/alarium/data/source_contracts.py)

The future normative observer plan is reserved at
`docs/venues/kalshi_read_only_observer_plan.md`; it does not yet exist and is not approved by this
ADR.

This ADR authorizes documentation and architecture only. It does not authorize Kalshi access,
account activity, authenticated or unauthenticated transport, service creation, implementation,
paper-execution expansion, live behavior, or real-money behavior.

## 2. Context and inherited paper-only boundary

ALARIUM currently begins as a modular monolith. Its modules separate stable domain records,
external-input validation, market semantics, forecasting, strategy assessment, portfolio risk,
paper execution, settlement, service orchestration, and API transport while retaining one simple
deployment boundary. External input is untrusted, accepted records are append-oriented, and the
execution firewall and risk engine have unconditional veto power.

The checked-in execution defaults are paper mode, live execution disabled, manual approval
required for a restricted live mode, and empty jurisdiction and venue allowlists. Forecasting
code receives no live credential. The security policy requires least privilege, separate
forecasting and execution credential boundaries, independent kill switches, allowlists, redacted
authorization logs, and an ADR and threat model before any live adapter.

The current `PaperExecutor` is an in-process deterministic fill simulator. The current
`OrderRequest` records an internal paper decision's requested stake and odds. Neither type
contains Kalshi authentication, signing, transport, API-method, endpoint, idempotency,
venue-order, or account semantics. They are not a venue executor protocol and must not become one
by incremental extension.

Stages 6A through 6D documented fail-closed provider-preflight procedure and the three selected
NBA source-role planning packages. Sportradar, The Odds API, and SportsDataIO remain unauthorized;
their three exact 24-slot manifests remain unexecuted. Those source plans do not authorize a
Kalshi account, venue data, venue execution, or any adapter.

Kalshi observation and any future Kalshi execution cross stronger trust boundaries than the
existing paper workflow. Observation can introduce venue-controlled contract text, lifecycle
states, prices, sequence state, and optional account-sensitive data. Execution can introduce
credentials, request signing, irreversible mutations, financial exposure, and regulatory or
venue obligations. These authorities must remain permanently separated from ALARIUM core and
from each other.

## 3. Stage 6E scope and non-authorization statement

Stage 6E defines a trust-boundary authorization plan only. It creates, obtains, accepts,
performs, validates, implements, or authorizes no:

- Kalshi account, demo account, production account, or subaccount.
- Terms, Developer Agreement, commercial agreement, entitlement, or intended-use permission.
- API key, private key, credential, secret-store entry, signature, or authentication.
- REST request, redirect, response, WebSocket connection, subscription, message, or account read.
- Position, order, fill, balance, settlement, transfer, deposit, withdrawal, or account data.
- Raw or normalized payload, example payload, schema artifact, fixture, or retained response.
- SDK, HTTP client, WebSocket client, generated client, dependency, provider module, or adapter.
- Service, sibling repository, process identity, observer, executor, deployment, or network rule.
- Source code, test, database change, persistence change, observation contract, or proposal
  protocol implementation.
- Venue order, order creation, cancellation, amendment, decrease, batch operation, or account
  administration.
- Simulation-engine work, paper-order expansion, live behavior, or real-money behavior.

Public technical accessibility is not legal, commercial, entitlement, storage, or intended-use
permission. Missing or conflicting evidence is blocking.

## 4. Decision

Adopt a permanent three-service trust model:

1. **ALARIUM core** owns analysis and paper-only economic intent. It receives only normalized,
   validated observations and never receives Kalshi credentials, signing material, venue
   transport authority, or mutation authority.
2. **A future Kalshi read-only observer** is a separate service and process identity. It may later
   acquire only exact read surfaces authorized for its environment, method, path, parameters,
   channel, credential, cadence, and retention policy. It has no mutation or recommendation
   authority.
3. **A future Kalshi executor** is a separate service and process identity with a separate
   credential and secret store. It may later execute only exact mutation classes separately
   authorized after independent risk, approval, idempotency, kill-switch, and immutable-ledger
   controls pass.

The initial observer-to-core direction is one-way. A future core-to-executor proposal is economic
intent, not a venue request. Manual approval remains outside ALARIUM's model authority, and the
executor retains an independent veto.

This architecture assignment does not assert that all assigned core capabilities already exist.
It establishes ownership for current and future work. Stage 6E closes no observer, executor,
account, credential, transport, implementation, deployment, compliance, or live authorization
gate.

## 5. ALARIUM core authority

ALARIUM core is the permanent owner of:

- Probability generation.
- Simulation.
- Calibration.
- Market evaluation.
- Expected-value analysis.
- Strategy evaluation.
- Portfolio construction.
- Ticket and portfolio optimization.
- Recommendations.
- Replay and grading.
- Paper-only economic proposals.

Some of these are current foundation capabilities, while others are future ownership assignments.
This ADR does not claim that ticket optimization, a simulation engine, a venue-independent
proposal envelope, or every listed analytical capability is already implemented.

The core may consume an accepted normalized observation, retain its lineage in ALARIUM's
append-only records, and produce paper-only analysis. It may not choose new observer hosts,
methods, endpoints, channels, credentials, or recovery actions dynamically.

## 6. ALARIUM core prohibitions

ALARIUM core never owns or receives:

- A Kalshi credential, private key, signing key, authorization header, signature, or key
  inventory.
- Kalshi request-signing logic.
- Venue HTTP or WebSocket transport.
- Endpoint, method, channel, redirect, retry, reconnect, or recovery authority.
- Order creation, cancellation, amendment, decrease, batch mutation, transfer, or account
  administration.
- Live or real-money authority.
- Observer-to-executor or public-to-authenticated credential fallback.
- Authority to bypass the execution firewall, risk limits, manual approval, venue or
  jurisdiction allowlists, proposal expiry, idempotency, an independent kill switch, or an
  immutable ledger.

Model confidence, forecast output, strategy preference, or operator preference cannot expand
these boundaries or override a fail-closed rejection.

## 7. Existing paper execution boundary

`PaperExecutor` remains an in-core deterministic simulator. It accepts an internal
`OrderRequest` and a `PriceQuote`, verifies their identifiers, limits a simulated fill to
displayed size, applies configured simulated slippage, and returns an internal
`ExecutionReceipt`.

The existing `OrderRequest` is an appendable internal paper record. It is not:

- A Kalshi request body.
- A signed or unsigned venue message.
- A transport object.
- An endpoint or HTTP-method authorization.
- An idempotency protocol.
- An instruction to a future executor.

The current `PaperTradingPipeline`, execution firewall, `PaperExecutor`, ledger interfaces, and
configuration defaults remain unchanged. Stage 6E introduces no runtime behavior and does not
convert paper records into venue protocols.

## 8. Future Kalshi observer authority

Subject to later gate-by-gate authorization, a future observer may own:

- Approved public series, event, and market discovery.
- Approved public snapshots and historical reads.
- Exact series, event, market, and contract wording, thresholds, and rules metadata.
- Approved price and order-book depth acquisition.
- Market lifecycle and status acquisition.
- Public determination and settlement metadata.
- Normalization, transport validation, provenance, content digests, and append-only observation
  records.
- Optional later authenticated read surfaces.
- Optional later authenticated WebSocket market-data streams.
- Optional later minimized account-sensitive reads.

Every capability is bounded by explicit environment, hostname, transport, method, endpoint,
parameters, channel, credential, cadence, pagination, rate, retention, and recovery controls. No
such capability is implemented or authorized by this ADR.

## 9. Future observer prohibitions

The future observer never owns:

- A mutating endpoint or method.
- Order creation, cancellation, amendment, decrease, batch mutation, transfer, or account
  administration.
- Economic forecasting, simulation, strategy, optimization, or recommendation authority.
- An executor credential, executor secret store, or shared credential.
- Execution approval or authority to act on a recommendation.
- Authority to raise limits, bypass a kill switch, or override an executor rejection.
- Dynamic authority expansion from ALARIUM model output.
- Silent fallback from public to authenticated access.
- Silent fallback from an observer credential to an executor credential.
- Hidden retries, reconnects, redirects, pagination, subscriptions, or recovery.

If a read cannot be completed within its exact approved surface, the observer stops and records a
rejection rather than widening authority.

## 10. Future Kalshi executor authority

A future executor is a separate service and process identity. Only after separate authorization,
it may own an exact allowlist of venue mutations, initially in an exact approved environment. An
authorization for one order mutation cannot authorize another mutation or any account
administration.

The executor independently enforces:

- Maximum contract count, maximum notional, position exposure, and event exposure.
- Daily-loss limits and correlation limits.
- Proposal creation and expiration times.
- Current executable price, displayed depth, limit price, and maximum slippage.
- Permitted time-in-force classes.
- Proposal authenticity and idempotency.
- External manual approval.
- Environment, venue, market, contract, method, and path allowlists.
- An independent kill switch.
- Immutable proposal, rejection, submission, acknowledgement, fill, cancellation, amendment,
  error, and settlement records.

These are future authority assignments, not implemented controls. The executor must reject any
proposal it cannot independently validate.

## 11. Future executor prohibitions

The future executor never owns:

- Forecasting, probability generation, simulation, calibration, expected-value analysis, model
  selection, strategy, portfolio optimization, or recommendations.
- Authority to change its own risk limits from model output.
- Authority to waive proposal expiration, manual approval, idempotency, ledger availability, or
  a kill switch.
- Observer credentials, observer secret stores, or public-data acquisition authority by default.
- Broad account-administration authority.
- Transfers, deposits, withdrawals, key administration, or subaccount creation under a generic
  order authorization.
- Authority to infer a missing contract, rules version, price, depth, lifecycle state, or
  approval.

## 12. Capability taxonomy

Only these seven classifications are valid:

| Capability class | Definition | Stage 6E effect |
|---|---|---|
| `PUBLIC_READ` | Candidate read documented as not requiring customer authentication. | Planning candidate only; no request authorized. |
| `AUTHENTICATED_READ` | Signed read not inherently tied to private portfolio state. | Blocked pending exact credential and endpoint authorization. |
| `STREAM_READ` | Authenticated WebSocket establishment and approved read-only channels. | Blocked pending handshake, channel, sequence, and reconnect authorization. |
| `ACCOUNT_SENSITIVE_READ` | Signed read or channel containing positions, orders, fills, settlements, balances, or other customer state. | Blocked pending minimization, scope, retention, and account authorization. |
| `MUTATING_EXECUTION` | Request that creates, changes, decreases, cancels, or batches venue orders. | Executor-only candidate; entirely unauthorized. |
| `PROHIBITED` | Surface outside the approved observer/executor purpose or carrying unacceptable authority. | Must not be called or implemented. |
| `UNVERIFIED` | Official evidence is conflicting, incomplete, or insufficient to classify safely. | Blocking; no provisional access or fallback. |

Classification describes a candidate trust level, not entitlement, legal permission, runtime
verification, schema compatibility, credential-scope enforcement, or implementation approval.

## 13. Official-public evidence baseline

The Stage 6E review used official, public, unauthenticated documentation only. It reviewed:

- Market-data and API quick-start material.
- Series, event, market, trade, candlestick, status, and historical-data references.
- Historical cutoff and current-versus-historical tiers.
- Demo and production environments.
- Authentication and request-signing rules.
- Public descriptions of API-key scopes.
- WebSocket authentication, connection behavior, channels, subscriptions, snapshots, deltas,
  and sequences.
- Position, order, fill, portfolio-settlement, and member-settlement read references.
- Create, cancel, amend, decrease, and batch order references.
- Rate-limit and account-limit references.
- Market lifecycle, determination, and settlement references.
- REST/OpenAPI, WebSocket/AsyncAPI, API changelog, and Developer Agreement references.

Public pages establish candidate endpoint, method, field, authentication, and lifecycle
descriptions only. They do not establish:

- An ALARIUM account, account eligibility, entitlement, credential, or scope.
- Acceptance of terms or the Developer Agreement.
- Legal, commercial, intended-use, storage, retention, redistribution, or derived-use rights.
- Runtime reachability, response behavior, schema compatibility, timestamp meaning, sequence
  correctness, or historical completeness.
- Provider enforcement of a documented key scope.
- Observer, executor, dependency, transport, persistence, or deployment authorization.

No API request, authenticated documentation, interactive console, WebSocket connection, account
read, payload, fixture, or generated client was used or retained.

## 14. Official-public conflicts and unresolved evidence

Official public documentation conflicts on the single-market REST order-book surface. The
order-book guide says that obtaining one market's order book requires no authentication, while
the generated endpoint reference presents signing headers as required. Until the conflict is
resolved with separately authorized, current, authoritative evidence, that entire surface is
`UNVERIFIED` and blocked. Neither statement may be selected merely because it is more convenient.

Public descriptions of read and write API-key scopes do not prove that:

- An observer-only key can be issued to ALARIUM.
- The read scope excludes all mutations and account administration.
- The scope applies uniformly to REST and WebSocket surfaces.
- Provider enforcement matches the public description.
- The resulting credential is sufficiently minimized for the approved observer purpose.

The absence of sufficiently restricted and verified scope enforcement blocks authenticated
observer functionality. It does not justify use of an executor credential.

Demo and production use distinct hosts and credentials and must remain separate. Public
documentation, endpoint classes, schemas, field names, timestamps, lifecycle states, OpenAPI,
AsyncAPI, and authentication rules change actively. Every future authorization therefore needs a
dated evidence set and revalidation trigger.

## 15. Service ownership matrix

The table assigns permanent ownership; “core” does not imply that an assigned future analytical
capability already exists.

| Responsibility | ALARIUM core | Future observer | Future executor |
|---|---|---|---|
| Forecasting and probability generation | Owns | Prohibited | Prohibited |
| Simulation | Owns | Prohibited | Prohibited |
| Calibration | Owns | Prohibited | Prohibited |
| Expected-value analysis | Owns | Prohibited | Prohibited |
| Strategy assessment | Owns | Prohibited | Prohibited |
| Portfolio construction and optimization | Owns | Prohibited | Revalidates limits only |
| Recommendations | Owns | Prohibited | Prohibited |
| Public venue acquisition | No transport authority | Candidate owner after approval | Prohibited by default |
| Authenticated read acquisition | No transport authority | Candidate owner after separate approval | Only execution-state reads explicitly required later |
| Normalization | Validates ingress form | Owns venue-to-normalized mapping | Owns execution-specific response mapping |
| Contract and rules capture | Consumes versioned digest | Owns approved acquisition and hashing | Revalidates exact digest |
| Credentials and signing | Never | Observer credential only, if approved | Executor credential only, if approved |
| Venue transport | Never | Read-only allowlist only | Exact mutation allowlist only |
| Order authority | Never | Never | Candidate owner after separate authorization |
| Independent risk checks | Produces policy inputs; existing firewall vetoes paper work | Never | Must independently veto |
| Manual approval | Cannot self-approve | Never | Consumes external approval evidence |
| Kill switches | Existing in-core paper risk control | Stops observation only | Independent execution kill switch |
| Observation ledger | Consumes accepted lineage | Owns append-only acquisition record | Read-only references as needed |
| Execution ledger | Retains current paper records | Never | Owns future immutable venue-execution record |
| Replay and grading | Owns analysis | Supplies immutable observation history | Supplies immutable execution history |

No ownership row transfers credentials or authority between services.

## 16. Authentication and credential matrix

| Context | Credential | Candidate scope | Secret store and owner | Stage 6E disposition |
|---|---|---|---|---|
| ALARIUM core | None | None | None; credential injection is prohibited | Permanently no Kalshi credential |
| Public REST observer | None | Exact approved public reads | Observer configuration only; no secret | Implementation gate open |
| Authenticated REST observer | Distinct observer key only | Exact approved signed reads | Observer-only managed store and owner | Blocked pending enforcement evidence |
| Authenticated WebSocket observer | Distinct observer key only | Handshake plus exact approved read channels | Observer-only managed store and owner | Blocked pending stream authorization |
| Account-sensitive observer | Separately minimized observer key | Exact approved minimum account reads | Separate minimized store, owner, retention, and incident plan | Blocked; public-only is default |
| Demo executor | Distinct demo executor key | Exact later-approved demo mutations | Demo executor store and execution owner | Blocked |
| Production executor | Distinct production executor key | Exact later-approved production mutations | Production executor store and execution owner | Blocked |

Mandatory credential invariants are:

- Observer and executor credentials are distinct.
- Demo and production credentials are distinct.
- Credentials, signing material, authorization headers, and key inventories never enter ALARIUM
  core, observations, proposals, logs, fixtures, or Git.
- Observer and executor use separate managed secret stores, owners, issue/rotation/revocation
  procedures, process identities, and incident plans.
- There is no public-to-authenticated, observer-to-executor, demo-to-production, or
  missing-scope fallback.
- Missing evidence that an observer credential is sufficiently restricted and enforced blocks
  all affected authenticated reads and streams.

## 17. HTTP-method, endpoint-class, and channel matrix

Every row is a documentation candidate, not access authorization.

| Surface | Method or stream | Authentication evidence | Class | Future owner | Stage 6E disposition |
|---|---|---|---|---|---|
| Series list/detail | `GET` | Public candidate | `PUBLIC_READ` | Observer | Blocked pending implementation gate |
| Event list/detail | `GET` | Public candidate | `PUBLIC_READ` | Observer | Blocked pending implementation gate |
| Market list/detail | `GET` | Public candidate | `PUBLIC_READ` | Observer | Blocked pending implementation gate |
| Trades and candlesticks | `GET` | Public candidate | `PUBLIC_READ` | Observer | Blocked pending scope and semantics |
| Exchange status | `GET` | Public candidate | `PUBLIC_READ` | Observer | Blocked pending scope and semantics |
| Historical cutoff | `GET` | Public candidate | `PUBLIC_READ` | Observer | Blocked pending tier policy |
| Historical markets and trades | `GET` | Public candidate | `PUBLIC_READ` | Observer | Blocked pending cutoff and retention evidence |
| Single-market order book | `GET` | Official pages conflict | `UNVERIFIED` | Observer only if resolved | Blocked; no request or fallback |
| Signed non-account REST reads | `GET` | Signing required | `AUTHENTICATED_READ` | Observer | Blocked pending endpoint and credential approval |
| WebSocket handshake | Upgrade/signing | Authentication required | `STREAM_READ` | Observer | Blocked pending credential and connection approval |
| Market ticker, public trades, and lifecycle channels | WebSocket read | Authenticated session | `STREAM_READ` | Observer | Blocked pending channel approval |
| Order-book snapshot/delta channel | WebSocket read | Authenticated session | `STREAM_READ` | Observer | Blocked pending sequence policy |
| Private position, order, and fill channels | WebSocket read | Authenticated private session | `ACCOUNT_SENSITIVE_READ` | Observer only if minimized | Blocked |
| Positions REST | `GET` | Signed account request | `ACCOUNT_SENSITIVE_READ` | Observer only if minimized | Blocked |
| Orders and fills REST | `GET` | Signed account request | `ACCOUNT_SENSITIVE_READ` | Observer only if minimized | Blocked |
| Member or portfolio settlement REST | `GET` | Signed account request | `ACCOUNT_SENSITIVE_READ` | Observer only if minimized | Blocked |
| Create order | `POST` | Signed mutation | `MUTATING_EXECUTION` | Executor | Blocked |
| Cancel order | `DELETE` | Signed mutation | `MUTATING_EXECUTION` | Executor | Blocked |
| Amend or decrease order | `POST` | Signed mutation | `MUTATING_EXECUTION` | Executor | Blocked as separate mutation classes |
| Batch create or cancel | Batch mutation | Signed mutation | `MUTATING_EXECUTION` | Executor | Blocked as separate batch classes |
| API-key administration | Account mutation | Signed privileged action | `PROHIBITED` | External authorized administrator only | Outside service authority |
| Subaccount creation and transfers | Account mutation | Signed privileged action | `PROHIBITED` | External authorized administrator only | Outside generic order authority |
| Deposits, withdrawals, and unrelated account administration | Account mutation | Signed privileged action | `PROHIBITED` | No ALARIUM service | Prohibited |

A future authorization for “orders” authorizes nothing. Each create, cancel, amend, decrease,
batch, and required execution-state read class needs an exact method-and-path decision. It never
includes keys, subaccounts, transfers, deposits, withdrawals, or other account administration.

## 18. Environment, hostname, and transport boundary

Demo and production are separate security environments. Each later capability must fix:

- Exact environment and approved hostname.
- DNS and TLS validation expectations.
- Exact REST method, path template, parameter allowlist, and body class.
- Exact WebSocket hostname, handshake form, and channel allowlist.
- Exact redirect policy and whether any redirect consumes or invalidates an operation.
- Exact timeout, size, compression, content type, and certificate behavior.
- Exact credential selected for that environment and capability.

There is no unapproved redirect, method escalation, hostname substitution, production fallback,
public-to-authenticated fallback, observer-to-executor credential fallback, or demo-to-production
fallback. An unexpected host, method, path, redirect, channel, authentication challenge, or
environment fails closed before data is accepted.

## 19. Observer-owned configuration

Observer-owned, reviewable configuration—not ALARIUM model output—must control:

- Environment and approved hostnames.
- Series, event, market, and contract allowlists.
- Endpoint, method, parameter, filter, and response-size allowlists.
- WebSocket channel and subscription allowlists.
- Acquisition cadence and time windows.
- Pagination limits and cursor policy.
- Current-versus-historical tier and cutoff policy.
- Credential selection.
- Rate, retry, reconnect, resubscription, and recovery budgets.
- Storage, raw-response, normalized-record, and retention policy.

ALARIUM may consume accepted observations but initially must not dynamically instruct the
observer to add a host, endpoint, method, parameter, series, event, market, channel, credential,
cadence, pagination step, retry, reconnect, or recovery action. A configuration change requires
the later approved observer control process and an auditable version.

## 20. Observer-to-ALARIUM one-way data flow

The initial allowed direction is:

```text
Kalshi approved read surface
  -> observer transport validation
  -> observer normalization
  -> append-only observation record
  -> ALARIUM ingress validation
  -> ALARIUM analysis, replay, grading, and paper workflows
```

The observation boundary carries normalized facts, lineage, digests, timestamps, flags, and
dispositions. It carries no credential, signature, authorization header, private key,
account-administration authority, order authority, request template, dynamic acquisition command,
or recovery authority.

Rejected, stale, incomplete, conflicted, or over-collected input remains an append-only rejection
or manual-review fact where it can be retained lawfully. It produces no executable quote or
proposal.

## 21. Normalized observation requirements

The future normalized envelope is a planning candidate, not an implemented source contract.
Common fields are:

| Field | Presence | Requirement |
|---|---|---|
| `observation_id` | Required | Globally unique immutable acquisition/normalization record ID |
| `venue` | Required | Exact normalized venue value |
| `environment` | Required | Demo or production; never inferred across hosts |
| `capability_class` | Required | One class from Section 12 |
| `transport` | Required | REST or WebSocket |
| `hostname_class` | Required | Approved environment-specific hostname class |
| `endpoint_or_channel_class` | Required | Exact allowlisted semantic class |
| `http_method` | Required for REST; absent for stream messages | Exact uppercase method |
| `series_ticker` | Conditional | Required when series lineage exists |
| `event_ticker` | Conditional | Required when event lineage exists |
| `market_ticker` | Required for market facts | Exact provider market alias |
| `lifecycle_status` | Required for market-bearing state | Original and normalized status lineage |
| `documented_api_version` | Required | Dated documentation/reference version |
| `schema_version` | Required | Validated envelope/schema version |
| `normalization_version` | Required | Deterministic normalizer version |
| `request_started_at` | Required for REST | Local aware UTC time before request |
| `response_completed_at` | Required for REST | Local aware UTC time at complete accepted body |
| `received_at` | Required | Local aware UTC first complete receipt for the accepted unit |
| Provider timestamp candidates | Conditional | Separately named, raw semantic labels retained |
| `observed_at` | Required for accepted time-sensitive use | Accepted truthful source time only |
| `observed_at_basis` | Required with `observed_at` | Named evidence basis and version |
| `subscription_id` | Required for streams | Subscription lineage, not a credential |
| `sequence_id` | Required when channel sequences | Provider sequence value |
| `previous_sequence_id` | Required for deltas | Expected predecessor lineage |
| `snapshot_id` | Required for books/snapshots | Full-state lineage anchor |
| Pagination cursor lineage | Required for paginated REST | Page number, input/output cursor digests, bounds |
| Historical cutoff lineage | Required for historical tier | Cutoff value, retrieval tier, evidence version |
| `payload_digest` | Required when raw hashing is lawful | Digest only; not authorization to retain raw data |
| `normalized_digest` | Required | Deterministic normalized content digest |
| `contract_rules_digest` | Required for contract-bearing facts | Material contract/rules version |
| `stale_flag` | Required | Explicit boolean and reason |
| `gap_flag` | Required for sequenced state | Explicit boolean and gap lineage |
| `replay_flag` | Required | Distinguishes live acquisition from replay/backfill |
| `correction_flag` | Required | Explicit correction lineage |
| `metadata_change_flag` | Required | Marks material or reviewed metadata change |
| `provenance` | Required | Surface, acquisition, normalization, and evidence lineage |
| `disposition` | Required | Accepted, rejected, or manual review |
| `rejection_reason` | Required on rejection | Stable fail-closed reason |
| `manual_review_reason` | Required on manual review | Stable review reason |

Credentials, private keys, signatures, authorization headers, cookies, payment data, personal
identity, unnecessary account identifiers, and raw account-administration data are excluded.
Presence of excluded material invalidates the record and triggers containment.

## 22. `observed_at` and `received_at`

`received_at` is the local aware UTC time when the observer first possesses the complete unit
accepted for normalization. It is not a venue-generated observation time.

For REST:

- `request_started_at` and `response_completed_at` define the local sampling interval.
- `received_at` is no earlier than complete receipt.
- Provider fields, HTTP `Date`, cache headers, last-modified fields, and generated-at values remain
  separately named candidates with their documented semantics.
- A response time, cache time, update time, trade time, close time, or request start is not
  automatically the source observation time.

For WebSocket:

- `received_at` is local complete message receipt.
- A provider message timestamp may become a candidate only with exact channel and field semantics.
- Snapshot and delta timestamps cannot be silently substituted for one another.
- Subscription, sequence, and snapshot lineage remains separate from time lineage.

`observed_at_basis` must identify the accepted timestamp field, documentation version, transport,
timezone, precision, clock assumptions, and any bounding rule. A provider timestamp becomes
accepted `observed_at` only after current official semantics, runtime presence, timezone,
precision, monotonic behavior, correction behavior, and relationship to the represented state
are separately authorized and verified.

Clock disagreement, impossible order, future time, ambiguous precision, cache ambiguity, or an
unestablished truthful source time produces rejection or manual review. Local receipt may bound a
REST sample but must never be relabeled as a venue observation timestamp.

For any market whose scheduled-start boundary applies, `observed_at` must be strictly before the
authoritative scheduled start known at observation time. Exactly-at-start and post-start
observations are rejected. A later schedule change or delayed real-world start cannot rewrite
earlier eligibility.

## 23. REST acquisition, pagination, cutoff, and tier behavior

Each REST acquisition requires:

- A unique acquisition ID independent of content equality.
- Fixed environment, host, method, path, parameter, filter, and time-window configuration.
- Explicit request-start, complete-receipt, status, content-type, size, and schema validation.
- Bounded pagination with input/output cursor lineage and a fixed maximum page count.
- A record for duplicates rather than silent deduplication of acquisition history.
- Detection that data changed between pages; inconsistent page sets are rejected or reviewed.
- Explicit current or historical retrieval tier.
- Retained historical-cutoff evidence and the documentation version used to classify the tier.
- Complete response and required-field checks.
- No unapproved redirect, automatic pagination, hidden retry, or endpoint substitution.
- No mixing of current and historical pages, schemas, identifiers, timestamp meanings, or records
  into one atomic observation unless compatibility is separately proven.

Cursor repetition, cursor omission, unexpected next-page behavior, partial bodies, schema
conflict, cutoff ambiguity, tier ambiguity, or data movement that breaks snapshot coherence fails
closed.

## 24. Stream snapshot, sequence, replay, gap, staleness, and recovery

Every future stream requires a separately authorized signed handshake and exact channel
subscription. Stream state follows these rules:

| Condition | Required behavior |
|---|---|
| Initial subscription | Record environment, connection, subscription, channel, and requested market lineage |
| Before full snapshot | No usable state, quote, depth, or proposal |
| Full snapshot | Validate complete schema, identity, rules, sequence basis, and digest before activation |
| Contiguous delta | Apply once to the matching active snapshot and subscription lineage |
| Duplicate delta | Record duplicate; never apply twice |
| Out-of-order delta | Reject and invalidate affected derived state |
| Sequence gap | Mark gap and stale; invalidate the book immediately |
| Malformed delta | Reject and invalidate the affected book |
| Reconnect | Prior state remains stale; no implicit continuity |
| Resubscription | New subscription lineage; old state cannot be reused silently |
| Replacement snapshot | Validate as a new full-state anchor before accepting later deltas |
| Replay or backfill | Explicit replay flag and independent lineage; never masquerades as live state |
| Recovery | No automatic recovery during Stage 6E |

Reconnect, resubscription, replacement-snapshot, replay, and missed-message recovery budgets and
stop conditions remain open gates. An unresolved gap produces no executable quote, proposal, or
continued state.

## 25. Order-book derivation and validation

Future book handling must preserve provider-native facts and deterministic derivations:

- Native YES bid levels and native NO bid levels remain separately labeled.
- A derived YES ask may be calculated only as the exact Decimal complement of a matching native
  NO bid price under the verified contract price scale.
- A derived NO ask may be calculated only as the exact Decimal complement of a matching native
  YES bid price under the verified contract price scale.
- Every level is labeled native or derived with snapshot, subscription, sequence, side, price,
  and quantity provenance.
- Prices must satisfy the verified tick and range rules. Binary complements use `Decimal`, never
  binary floating point.
- Quantities at an identical valid price may be aggregated only within the same atomic snapshot
  and sequence state.
- Zero-quantity levels are removed deterministically.
- Negative quantities, unknown sides, invalid ticks, invalid ranges, duplicate application, and
  arithmetic inconsistencies reject the book.
- Missing depth is never inferred.
- Last trade, midpoint, stale price, or indicative value is never substituted for executable
  displayed liquidity.
- Levels from different REST responses, snapshots, subscriptions, sequences, environments, or
  tiers are never assembled into one book.
- A sequence gap or malformed delta invalidates the full affected book until a separately
  authorized, validated replacement snapshot.

An invalid or incomplete book produces no executable quote or proposal.

## 26. Contract, lifecycle, determination, settlement, and rules versioning

The observer must eventually form append-only versions and content digests for the material
contract surface:

- Series identity.
- Event identity.
- Market identity and provider aliases.
- Exact YES and NO wording.
- Strike type, values, comparison operators, units, and thresholds.
- Primary and secondary rules.
- Determination and settlement sources.
- Open, close, expiration, early-close, and settlement-timer conditions.
- Price-level structure, valid price range, and tick structure.
- Lifecycle status and transitions.
- Provisional, determination, dispute, amendment, correction, and finalization states.
- Result, settlement value, and settlement time.
- Material metadata changes.

Every version retains effective and receipt lineage. A material identity, wording, threshold,
rules, source, timing, price-structure, lifecycle, determination, dispute, amendment, result, or
settlement change after a forecast or proposal invalidates that forecast or proposal for
execution. It is not overwritten or silently reconciled.

## 27. Account-data minimization

Public-only observation is the permanent default. Any future account-sensitive authorization
must separately prove need, scope enforcement, lawful use, retention, redaction, and isolation.
Only the minimum normalized facts may cross the approved boundary:

- Market and event identity needed to bind the account state.
- Signed position quantity and exposure.
- Resting-order exposure.
- Cost basis only when required for risk or reconciliation.
- Realized profit and loss.
- Fees.
- Settlement result and settlement time.
- Subaccount distinction only when operationally necessary.
- Local receipt time and the separately named provider update time.

The following are excluded or require a wholly separate authorization:

- Deposits and withdrawals.
- Bank, card, payment, or funding data.
- Personal identity or eligibility data.
- Communications and support records.
- API-key inventories and key-administration data.
- Private-key or signing material.
- Unnecessary account IDs.
- Indefinite raw account-history retention.
- Raw account-payload replication into ALARIUM core.

Overcollection causes rejection, containment, deletion under the approved policy, and incident
review. An account read never authorizes a mutation.

## 28. ALARIUM-to-executor economic proposal boundary

A future proposal is economic intent, not a Kalshi order, request body, transport command, or
authorization. Candidate proposal fields are:

| Field | Purpose |
|---|---|
| `proposal_id` and `proposal_digest` | Immutable identity and integrity |
| `created_at` and `expires_at` | Aware UTC lifetime |
| `environment` and `venue` | Exact intended security boundary |
| `market_ticker` and canonical contract ID | Provider alias plus ALARIUM identity |
| `contract_rules_digest` | Exact material rules version |
| Intended economic side | Venue-neutral economic intent |
| Maximum contract count and notional | Hard upper bounds, not targets |
| Limit-price boundary | Worst permitted price |
| Maximum slippage | Independent execution bound |
| Permitted time-in-force classes | Exact candidate classes only |
| Observation IDs | Accepted market-evidence lineage |
| Forecast digest | Immutable analytical input |
| Model and feature versions | Reproducibility lineage |
| Risk-policy version | Policy input, not an override |
| Portfolio-state digest | Point-in-time exposure context |
| Correlation group | Independent correlation control input |
| Manual-approval requirement and reference | External approval requirement and evidence pointer |
| Idempotency seed | Stable duplicate-prevention input |

The proposal excludes credentials, private keys, signing material, authorization headers, raw
venue API requests, provider account identifiers, pre-submission venue order IDs, endpoint
fallbacks, and commands to bypass limits, approval, idempotency, the ledger, or the kill switch.

The format is not implemented. Its future schema, authenticity mechanism, transport, signing
owner, retention, and rejection record require separate authorization.

## 29. Independent executor revalidation

The future executor independently verifies every proposal:

| Check | Fail-closed requirement |
|---|---|
| Proposal identity, authenticity, and digest | Reject missing, altered, unsigned-by-approved-source, or unverifiable intent |
| Creation and expiration | Reject expired, future-created, or invalid lifetime |
| Manual approval | Reject absent, expired, mismatched, or non-independent approval |
| Environment and venue | Reject outside exact allowlists |
| Market and contract identity | Reject missing, ambiguous, changed, or mismatched identity |
| Contract/rules digest | Reject any material change |
| Lifecycle status | Reject unsupported, provisional, disputed, closed, expired, or otherwise ineligible state |
| Current price and depth | Reject absent, stale, gapped, malformed, or insufficient executable liquidity |
| Limit price and slippage | Reject any boundary breach |
| Position and event exposure | Reject cap breach or unknown state |
| Daily loss | Reject limit breach or unavailable state |
| Correlation | Reject cap breach or unknown group state |
| Kill switch | Reject when active or unverifiable |
| Idempotency | Reject duplicate or conflicting use |
| Immutable ledger | Reject when a proposal, rejection, submission, and result cannot be recorded |

ALARIUM cannot override an executor rejection. Failure remains a recorded outcome, not a prompt
for broader authority or an automatic retry.

## 30. Rate-limit, retry, outage, reconnect, and recovery questions

All of these remain open:

- Exact account and environment rate tier.
- Separation of read, write, batch, history, and stream budgets.
- Endpoint, channel, subscription, pagination, batch, and historical costs.
- Burst behavior and account-wide versus endpoint-specific accounting.
- `429` meaning, headers, reset behavior, and whether an attempt consumed quota.
- Whether any retry is permitted, and exact retry count, timing, backoff, and jitter.
- Reconnect and resubscription limits.
- Hidden SDK, generated-client, transport, redirect, and authentication retries.
- Timeout, redirect, partial-response, and failed-handshake accounting.
- Maintenance, incident, degraded-service, and outage signaling.
- Status-page or other outage evidence and its authority.
- Missed message, gap, correction, determination, settlement, and historical-backfill recovery.

Stage 6E authorizes no retry, reconnect, resubscription, replay, backfill, or recovery
implementation. There is no hidden retry, unapproved redirect, method escalation, credential
fallback, retry after schema conflict, or continuation after an unresolved sequence gap. Any
later plan must set finite budgets, prerequisites, evidence, stop conditions, and immutable
attempt accounting.

## 31. Schema, OpenAPI, AsyncAPI, and changelog revalidation

Before any affected future authorization and on every material change trigger, revalidate:

- REST reference and OpenAPI specification.
- WebSocket reference and AsyncAPI specification when available.
- Authentication, request signing, key permissions, and scope documentation.
- Demo and production environments, hosts, and credentials.
- Endpoint, method, parameter, status, and error references.
- Channel, subscription, snapshot, delta, and sequence references.
- Lifecycle, determination, dispute, and settlement references.
- Historical cutoff, pagination, current tier, and historical tier.
- Rate-limit, account-limit, retry, outage, and recovery documentation.
- API changelog.
- Developer Agreement reference and separately authorized compliance review.

A breaking, removed, renamed, deprecated, ambiguous, conflicting, or undocumented field,
endpoint, method, parameter, channel, timestamp, authentication rule, scope, lifecycle state,
price rule, sequence rule, or error behavior suspends the affected capability. Generated
OpenAPI/AsyncAPI or client artifacts may not be downloaded or committed without separate
authorization.

## 32. Secret ownership, rotation, revocation, logging, and incident response

Any future credential requires:

- A service-specific and environment-specific managed secret store.
- A named credential owner and separate approving owner.
- Exact capability, host, environment, and scope.
- Auditable issuance and process-local injection.
- Rotation and expiry procedures.
- Immediate revocation capability.
- Redaction of keys, signatures, headers, cookies, account identifiers, and sensitive values from
  logs, errors, traces, metrics, records, chat, screenshots, tests, and Git.
- Service termination and containment on suspected exposure.
- Safe evidence retention without secret or raw sensitive content.
- Incident review, root-cause record, scope reassessment, and explicit reauthorization.

Observer and executor credentials and stores remain separate; demo and production credentials
remain separate. A suspected exposure stops the affected service immediately. Investigation does
not justify leaving a possibly compromised credential active or falling back to another
credential.

## 33. Fail-closed conditions

At minimum, the affected capability stops and records a rejection or review disposition on:

- Repository checkpoint, branch, allowlist, or unauthorized-path mismatch.
- Official-document conflict or stale required evidence.
- Unknown authentication requirement or credential-scope enforcement.
- Missing, shared, wrong-environment, or broader-than-approved credential.
- Unexpected host, method, path, parameter, redirect, authentication challenge, or channel.
- Unknown, changed, removed, renamed, deprecated, ambiguous, or incompatible schema.
- Contract, wording, threshold, lifecycle, determination, settlement, or rules change.
- Series, event, market, contract, account-scope, or environment identity conflict.
- Unsupported, provisional, disputed, amended, corrected, closed, or unknown lifecycle state.
- Missing accepted `observed_at`, clock disagreement, future time, stale observation, or an
  observation exactly at or after its applicable start boundary.
- Missing initial snapshot, sequence gap, duplicate application, out-of-order delta, malformed
  delta, or stale pre-reconnect state.
- Invalid side, tick, price range, complement arithmetic, quantity, depth, or cross-state book
  construction.
- Incomplete response, pagination loop, pagination ambiguity, historical-cutoff ambiguity,
  retrieval-tier ambiguity, or current/historical mixing.
- Account-data overcollection or unexpected private data.
- Rate-limit, quota, retry, redirect, reconnect, outage, or recovery ambiguity.
- Missing, altered, unauthentic, expired, duplicate, or idempotency-conflicting proposal.
- Missing or mismatched manual approval.
- Position, event, notional, price, slippage, daily-loss, or correlation limit breach.
- Kill-switch activation or unavailable independent risk state.
- Ledger unavailability or inability to record an immutable observation, rejection, proposal,
  receipt, mutation attempt, result, or settlement.

Failing closed authorizes no fallback, substitute data, inferred value, alternate credential,
alternate endpoint, automatic retry, or authority expansion.

## 34. Exact future authorization gates

All 24 gates are **OPEN**:

| No. | Gate | Evidence needed | Responsible reviewer class | Fail-closed consequence |
|---:|---|---|---|---|
| 1 | Public REST observer implementation | Exact public surfaces, lawful use, schemas, timestamps, limits, retention, threat model, and implementation allowlist | HQ architecture, security, compliance, and engineering | No public REST code or request |
| 2 | Observer service/repository creation | Approved ownership, repository/service boundary, deployment model, threat model, and changed-path scope | HQ architecture and security | No service, process, or repository |
| 3 | Observer network and hostname allowlist | Exact demo/production hosts, DNS/TLS/redirect controls, egress policy, and environment separation | HQ security and infrastructure | No network access |
| 4 | Observer endpoint and method allowlist | Exact methods, paths, parameters, filters, pagination, cadence, and response bounds | HQ architecture, security, and data reviewers | No endpoint call |
| 5 | REST order-book authentication resolution | Reconciled current official evidence establishing exact authentication and signing requirements | HQ security and data reviewers | Order-book REST remains `UNVERIFIED` and blocked |
| 6 | Authenticated REST observer | Restricted credential evidence, exact signed-read allowlist, secret handling, and runtime proof | HQ security, compliance, and architecture | No signed REST read |
| 7 | Authenticated WebSocket observer | Credential, handshake, host, channel, subscription, transport, and retention evidence | HQ security, architecture, and data reviewers | No WebSocket connection |
| 8 | Stream sequence and reconnect policy | Snapshot/delta semantics, sequence tests, finite reconnect/recovery budgets, and stop conditions | HQ data, architecture, and reliability reviewers | No stream state or recovery |
| 9 | Read-only credential enforcement evidence | Provider/account-specific proof that scope is sufficiently restricted and enforced across approved surfaces | HQ security and compliance | No authenticated observer capability |
| 10 | Account-sensitive read authorization | Necessity, minimum fields, account scope, retention, redaction, access, and incident controls | HQ security, compliance, risk, and privacy | No account-sensitive read |
| 11 | Observer normalization implementation | Approved envelope, schema mapping, timestamp rules, digests, rejection codes, and tests | HQ data and engineering | No normalization code |
| 12 | Raw-response acquisition and retention policy | Licensed rights, acquisition purpose, access, encryption, duration, backup, deletion, disclosure, and post-termination rules | HQ compliance, security, and data governance | No raw response acquisition or retention |
| 13 | Observer deployment | Gates 2–12 as applicable, environment hardening, monitoring, incident runbook, and rollback | HQ operations, security, and architecture | No deployment |
| 14 | Executor threat model | Assets, actors, abuse cases, mutations, account impact, failure modes, and mitigations | HQ security, risk, compliance, and architecture | No executor design or code |
| 15 | Executor credential and secret-store design | Separate environment-specific credentials, scopes, owners, stores, rotation, revocation, and compromise response | HQ security and compliance | No executor credential |
| 16 | Demo executor implementation | Approved threat model, demo credential, exact mutations, risk controls, ledger, tests, and rollback | HQ engineering, risk, security, and compliance | No demo mutation code or request |
| 17 | Exact mutation path and method allowlist | Per-operation method/path/body/status/error evidence and explicit exclusions | HQ security, risk, compliance, and architecture | No create, cancel, amend, decrease, or batch mutation |
| 18 | Idempotency implementation | Stable keys, duplicate/conflict semantics, retries, storage, concurrency, and tests | HQ engineering, risk, and architecture | No mutation submission |
| 19 | Immutable execution-ledger implementation | Append-only proposal, approval, rejection, attempt, acknowledgement, fill, cancel, amend, error, and settlement records with availability controls | HQ data, security, risk, and engineering | No mutation submission |
| 20 | Manual-approval implementation | Independent approver identity, proposal binding, expiry, revocation, audit, and bypass prevention | HQ risk, compliance, security, and operations | Every proposal rejected |
| 21 | Compliance and Developer Agreement review | Current terms, intended workflow, jurisdiction, eligibility, automation, data, retention, redistribution, and recordkeeping approval | Authorized legal/compliance reviewer and HQ | No account access, observer deployment, or execution |
| 22 | Production executor implementation | All prerequisite design/demo evidence, production isolation, limits, monitoring, runbook, and rollback | HQ engineering, risk, security, compliance, and operations | No production executor |
| 23 | Restricted production authorization | Current compliance approval, limited bankroll, exact allowlists, independent kill switch, manual approval, reconciliation, and incident readiness | HQ executive, risk, compliance, and security | Production remains disabled |
| 24 | Live or real-money authorization | Separate explicit final authorization with all controls proven and current | HQ executive, risk, compliance, security, and operations | `ALARIUM_LIVE_ENABLED=false`; no live or real-money behavior |

Closing one gate closes no other gate. Evidence for a later gate cannot retroactively authorize an
earlier action.

## 35. Consequences

Permanent separation sharply reduces credential exposure and confused-deputy risk. The observer
cannot act on a recommendation. The core cannot sign or transport a venue request. The executor
cannot generate a forecast or weaken its controls. Separate process identities, credentials,
allowlists, ledgers, approval, and vetoes make authority explicit and auditable.

The cost is additional service, schema, configuration, deployment, incident, and review work.
Data becomes available only after normalization and fail-closed validation. Execution requires an
independent proposal boundary and redundant checks. Ambiguous public documentation, scope
enforcement, timestamps, sequences, rules, account data, rates, or recovery may delay later work.
That conservatism is deliberate.

This decision preserves all current source contracts, NBA market semantics, provider-role
selections, provider-preflight plans, append-only records, paper execution, execution-firewall
authority, risk limits, and live-disabled defaults.

## 36. Explicit exclusions

This ADR does not create, perform, obtain, accept, validate, implement, enable, or authorize:

- A Kalshi account, subaccount, demo access, production access, entitlement, subscription, terms
  acceptance, Developer Agreement acceptance, or commercial/legal approval.
- An API key, private key, credential, secret store, authentication flow, signature, or scope
  enforcement finding.
- A REST request, response, redirect, interactive-console action, WebSocket connection,
  subscription, message, account read, mutation, or runtime verification.
- A position, order, fill, balance, settlement, transfer, deposit, withdrawal, key-administration,
  or other account operation.
- A raw response, payload, schema download, example payload, generated OpenAPI/AsyncAPI client,
  fixture, snapshot, delta, or retained account history.
- An SDK, HTTP client, WebSocket library, generated client, parser, dependency, provider module,
  adapter, network rule, or hostname allowlist.
- An observer or executor service, sibling repository, process identity, deployment, database,
  persistence path, source contract, observation envelope, proposal protocol, execution ledger,
  or test.
- Observer normalization, public acquisition, authenticated acquisition, streaming, sequence
  recovery, pagination, retry, reconnect, replay, backfill, or incident recovery.
- Executor threat-model acceptance, credential design, demo execution, production execution,
  order creation, cancellation, amendment, decrease, batch mutation, idempotency, manual approval,
  or live settlement.
- A change to `OrderRequest`, `PaperExecutor`, `PaperTradingPipeline`, the execution firewall,
  configuration defaults, source contracts, NBA semantics, provider roles, or provider plans.
- Simulation-engine work, ticket-optimization implementation, model training, paper-execution
  expansion, restricted deployment, real-money behavior, or live behavior.
- Provider contact or execution of any Sportradar, The Odds API, or SportsDataIO preflight
  manifest.

No public technical description is treated as account access, legal permission, commercial
permission, entitlement, licensed retention, scope-enforcement proof, or runtime evidence.

## 37. Current conclusion

Stage 6E documents architecture and authorization boundaries only. No Kalshi account, terms
acceptance, credential, request, response, WebSocket connection, account read, payload, fixture,
dependency, observer, executor, adapter, order, or implementation occurred.

All 24 future observer and executor gates remain open. The order-book authentication conflict and
observer credential-scope enforcement remain blocking and `UNVERIFIED`.

Sportradar remains the unauthorized conditional authoritative event and outcome source. The Odds
API remains the unauthorized conditional Price Source A. SportsDataIO remains the unauthorized
conditional independent Price Source B. All three exact 24-slot provider manifests remain
completely unexecuted.

ALARIUM remains paper-only. The existing `PaperExecutor` remains an in-core simulator, not a
Kalshi executor. `ALARIUM_LIVE_ENABLED=false`. Separate explicit HQ authorization is required for
every later observer, account-sensitive, authenticated, streaming, executor, compliance,
deployment, restricted-production, live, or real-money phase.
