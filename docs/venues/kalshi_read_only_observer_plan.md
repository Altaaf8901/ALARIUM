# Kalshi Read-Only Observer Authorization Plan

**Status:** Proposed
**Date:** 2026-07-27
**Stage:** 6E — Kalshi Observer and Executor Trust-Boundary Authorization Plan
**Controlling decision:** [ADR-0012](../adr/0012-kalshi-observer-boundary-plan.md)

## 1. Purpose, status, date, and normative links

This plan operationalizes the future observer boundary defined by
[ADR-0012](../adr/0012-kalshi-observer-boundary-plan.md). It is normative for later
Kalshi-observer authorization questions, but it authorizes documentation and planning only. It
does not authorize an implementation, provider interaction, network connection, account,
credential, request, response, or payload.

The following existing documents remain controlling:

- [Architecture](../ARCHITECTURE.md)
- [Security policy](../../SECURITY.md)
- [Risk policy](../RISK_POLICY.md)
- [Venue and compliance gate](../COMPLIANCE_GATE.md)
- [Validation protocol](../VALIDATION_PROTOCOL.md)
- [Roadmap](../ROADMAP.md)
- [Data contracts](../DATA_CONTRACTS.md)
- [NBA Regular Season moneyline semantics](../markets/nba_regular_season_moneyline.md)
- [Provider-preflight policy](../sources/provider_preflight_policy.md)
- [Provider-neutral source contracts](../../src/alarium/data/source_contracts.py)

Public documentation establishes only candidate descriptions. Technical accessibility is not
account eligibility, entitlement, intended-use permission, legal or commercial permission,
storage or retention permission, runtime verification, or implementation authorization.

## 2. Stage 6E non-authorization statement

This document creates, obtains, performs, validates, implements, enables, or authorizes no:

- Kalshi account, demo account, production account, subaccount, or terms acceptance.
- API key, private key, credential, secret-store entry, authentication, signature, or signing
  flow.
- REST request, redirect, response, WebSocket connection, subscription, or message.
- Account-data, position, order, fill, balance, or member-settlement read.
- Raw or normalized payload, retained response, fixture, schema artifact, snapshot, or delta.
- SDK, HTTP client, WebSocket dependency, generated client, parser, provider module, or adapter.
- Observer process, sibling repository, service identity, deployment, network rule, or storage
  path.
- Polling, streaming, pagination, normalization, order-book reconstruction, retry, reconnect,
  replay, backfill, or recovery implementation.
- Source code, test, persistence or database change, source-contract change, matching, or
  reconciliation.
- Simulation-engine implementation or executor implementation.
- Order creation, cancellation, amendment, decrease, batch mutation, transfer, or account
  administration.
- Paper-execution expansion, live behavior, or real-money behavior.

No reviewed public page was exercised against a Kalshi endpoint. No interactive console,
authenticated documentation, account state, generated specification, response example, or
provider artifact was used as runtime evidence.

## 3. Observer role and permanent trust boundary

The future observer is a separate service and process identity. Its only possible future purpose
is to acquire, transport-validate, normalize, and record exact read capabilities that HQ has
separately authorized for an exact environment, hostname, method, path, parameter set, channel,
credential, cadence, retention policy, and recovery budget.

The observer does not forecast, simulate, calibrate, evaluate strategy, generate
recommendations, construct portfolios, optimize tickets, approve execution, mutate Kalshi
state, or possess an executor credential. It cannot act on an ALARIUM recommendation. It fails
closed whenever its approved read boundary cannot be proven.

The default boundary is public-only observation. Authenticated REST, authenticated WebSocket,
and minimized account-sensitive reads are separate future capabilities, not fallbacks.

## 4. Relationship to ALARIUM core

The initial direction is one-way:

Kalshi approved read surface
→ observer transport validation
→ observer normalization
→ append-only observation record
→ ALARIUM ingress validation
→ forecasting, analysis, replay, grading, and paper-only proposals

ALARIUM core receives no Kalshi credential, signature, authorization header, venue transport
authority, or mutation authority. It does not dynamically instruct the observer to expand
hosts, endpoint classes, methods, parameters, channels, credentials, pagination, historical
tiers, rate budgets, retries, reconnects, or recovery behavior.

Observer configuration is reviewed operational authority. Model output, strategy preference,
forecast confidence, or operator convenience cannot alter it.

## 5. Relationship to the future executor

The observer supplies no executable command, manual approval, executor credential, mutation
request, or permission to act. It cannot convert a recommendation into an order and cannot
invoke a mutating endpoint.

A future executor may consume immutable observation references or normalized state only through
a separately approved ingress. The executor must independently reacquire or revalidate every
execution-critical fact, including identity, rules digest, lifecycle, freshness, price, depth,
sequence integrity, environment, and credential boundary. An observer record never authorizes
execution.

Observer and executor credentials, secret stores, process identities, network allowlists,
ledgers, and incident procedures remain distinct.

## 6. Official-public evidence method

The Stage 6E evidence review used only official, public, unauthenticated pages on
`docs.kalshi.com` and the official public Developer Agreement artifact. Pages were read as
documentation, not exercised as API surfaces.

For each item, the ledger records the page title, domain, retrieval date, displayed
documentation or changelog date when available, narrow fact, ADR-0012 capability class,
limitations, conflicts, disposition, and revalidation trigger. The baseline review occurred on
2026-07-27; selected facts were rechecked on 2026-07-28.

The review performed no API runtime validation, account-specific validation, authenticated
evidence collection, payload copying, generated-specification download, or SDK installation.
Public documentation establishes candidate descriptions only. It does not prove entitlement,
credential-scope enforcement, schema stability, response behavior, timestamp truth,
completeness, storage rights, legal approval, or implementation safety.

## 7. Official-public evidence ledger

### KOBS-01

- **Official page title:** Welcome to Kalshi’s API Documentation
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** API documentation and reference surfaces
- **Narrow public fact established:** The public documentation index links market data,
  authentication, WebSocket, OpenAPI, AsyncAPI, rate-limit, changelog, and Developer Agreement
  material.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** An index proves neither endpoint access nor permission.
- **Conflicts:** None within this page; subordinate pages can conflict.
- **Current disposition:** Open documentation index only.
- **Revalidation trigger:** Any Stage 6E authorization review or documentation-home change.

### KOBS-02

- **Official page title:** Quick Start: Market Data
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Unauthenticated market-data candidates
- **Narrow public fact established:** The guide describes series, event, market, and order-book
  examples as public market-data reads without API-key headers.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** No runtime, entitlement, retention, or schema finding was made.
- **Conflicts:** Its order-book claim conflicts with the generated order-book reference.
- **Current disposition:** Public candidate established except the order-book surface.
- **Revalidation trigger:** Endpoint, authentication, host, guide, or changelog change.

### KOBS-03

- **Official page title:** Get Series List
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Series discovery
- **Narrow public fact established:** A public `GET` class is documented for filtered series
  discovery and series metadata.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Fields, filters, pagination, and update semantics remain unverified at runtime.
- **Conflicts:** None identified.
- **Current disposition:** Public candidate established; unimplemented.
- **Revalidation trigger:** Series schema, filter, authentication, or host change.

### KOBS-04

- **Official page title:** Get Series
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Single-series metadata
- **Narrow public fact established:** A public `GET` class is documented for a series ticker,
  including candidate settlement-source and contract metadata.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Contract text, update timing, and completeness are not runtime verified.
- **Conflicts:** None identified.
- **Current disposition:** Public candidate established; unimplemented.
- **Revalidation trigger:** Series response, settlement-source, contract-link, or auth change.

### KOBS-05

- **Official page title:** Get Events
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Event discovery
- **Narrow public fact established:** A public paginated `GET` class is documented for events,
  with filters and optional nested markets.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Event inclusion, nested-market tiering, cursor behavior, and update fields are
  documentation candidates only.
- **Conflicts:** Public changelog records active changes to event behavior.
- **Current disposition:** Public candidate established; unimplemented.
- **Revalidation trigger:** Event filters, pagination, multivariate handling, schema, or auth
  change.

### KOBS-06

- **Official page title:** Get Event
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Single-event metadata
- **Narrow public fact established:** A public `GET` class is documented for event identity,
  metadata, and optionally associated markets.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** No guarantee of immediate availability, nested completeness, or identity
  compatibility was established.
- **Conflicts:** None identified.
- **Current disposition:** Public candidate established; unimplemented.
- **Revalidation trigger:** Event identity, nesting, metadata, schema, or auth change.

### KOBS-07

- **Official page title:** Get Markets / Get Market
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Market discovery and detail
- **Narrow public fact established:** Public list and detail `GET` classes are documented for
  market identity, rules, status, prices, timing, and settlement metadata.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** No field, price, timestamp, lifecycle, rules, or settlement compatibility is
  runtime verified.
- **Conflicts:** The changelog shows active field and status changes.
- **Current disposition:** Public candidate established; unimplemented.
- **Revalidation trigger:** Market schema, price structure, status, rules, timestamps, or auth
  change.

### KOBS-08

- **Official page title:** Get Market Candlesticks / Get Event Candlesticks
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Aggregated interval data
- **Narrow public fact established:** Public `GET` classes are documented for interval
  aggregates, with historical-tier routing for older markets.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Candlesticks are aggregates, not atomic quotes or executable depth.
- **Conflicts:** None identified; current/historical routing remains a gate.
- **Current disposition:** Research candidate only; unimplemented.
- **Revalidation trigger:** Interval, field, cutoff, tier, or authentication change.

### KOBS-09

- **Official page title:** Get Trades
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Public matched trades
- **Narrow public fact established:** A public paginated `GET` class is documented for matched
  market transactions, with time and market filters.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Trades are not resting liquidity; pagination and timestamp truth are
  unverified.
- **Conflicts:** Older trades are routed to a separate historical tier.
- **Current disposition:** Public research candidate; unimplemented.
- **Revalidation trigger:** Trade schema, direction, timestamp, cutoff, pagination, or auth
  change.

### KOBS-10

- **Official page title:** Get Exchange Status
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Exchange and trading availability
- **Narrow public fact established:** A public `GET` class is documented for exchange activity,
  trading activity, and an estimated resume time.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Status does not authorize retries, additional calls, or execution.
- **Conflicts:** Resume timing is described as an estimate.
- **Current disposition:** Public operational-evidence candidate; unimplemented.
- **Revalidation trigger:** Status schema, outage semantics, host, or auth change.

### KOBS-11

- **Official page title:** Historical Data
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Live and historical data separation
- **Narrow public fact established:** Market, candlestick, trade, and account-order/fill data
  may be partitioned between current and historical endpoint classes, while series and events
  remain on their original classes.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Account history remains sensitive; continuity and completeness are not
  proven.
- **Conflicts:** None identified.
- **Current disposition:** Public tiering candidate; account portions excluded.
- **Revalidation trigger:** Cutoff policy, endpoint partition, retention window, or schema change.

### KOBS-12

- **Official page title:** Get Historical Cutoff Timestamps
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Historical routing cutoffs
- **Narrow public fact established:** A public `GET` class is documented for cutoffs that
  distinguish current and historical market, trade, and account-history classes.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Cutoff interpretation, clock basis, and atomic use are unverified.
- **Conflicts:** Account-order and fill cutoffs do not authorize account reads.
- **Current disposition:** Public routing-evidence candidate; unimplemented.
- **Revalidation trigger:** Cutoff field, clock, tier, endpoint, or authentication change.

### KOBS-13

- **Official page title:** Create API Key
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Scope release recorded in changelog as 2025-12-18
- **Observer capability or question:** Public description of API-key scopes
- **Narrow public fact established:** The generated reference describes `read` and `write`
  scope labels and states that unspecified scopes default to broader access.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** It does not prove observer-only issuance, sufficiency, uniform coverage, or
  provider enforcement.
- **Conflicts:** Scope labels do not resolve endpoint- or channel-level authorization.
- **Current disposition:** Open evidence question; no key or authenticated read.
- **Revalidation trigger:** Scope model, default, enforcement, account, endpoint, or channel
  change.

### KOBS-14

- **Official page title:** Get API Keys / Create API Key
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Key inventory and key administration
- **Narrow public fact established:** Signed account surfaces are documented for listing and
  creating API keys.
- **ADR-0012 capability class:** `PROHIBITED`
- **Limitations:** No account or credential exists; key inventory is sensitive administration.
- **Conflicts:** None identified.
- **Current disposition:** Prohibited for the observer and Stage 6E.
- **Revalidation trigger:** Only a separately approved secret-management or account-admin phase.

### KOBS-15

- **Official page title:** API Environments and Endpoints
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Dedicated-host release recorded as 2026-05-07
- **Observer capability or question:** Production/demo host separation
- **Narrow public fact established:** Production and demo REST and WebSocket hosts are distinct,
  and their credentials are not shared.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** No hostname is approved for ALARIUM and no TLS or redirect behavior was
  tested.
- **Conflicts:** Legacy alternative hosts are also documented, creating an allowlist decision.
- **Current disposition:** Open environment and hostname gate.
- **Revalidation trigger:** Host, credential-separation, signing, legacy-host, or environment
  change.

### KOBS-16

- **Official page title:** API Keys / Quick Start: Authenticated Requests
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Signed REST authentication
- **Narrow public fact established:** Public guides describe key identifiers, private signing
  material, timestamps, and request-path signing for authenticated requests.
- **ADR-0012 capability class:** `AUTHENTICATED_READ`
- **Limitations:** No credential, signature, account, scope, or runtime behavior was validated.
- **Conflicts:** Authentication mechanics do not establish which reads an observer may use.
- **Current disposition:** Blocked pending credential, scope, endpoint, and security gates.
- **Revalidation trigger:** Signing algorithm, headers, path rules, clock bounds, or key model
  change.

### KOBS-17

- **Official page title:** Quick Start: WebSockets
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Dedicated-host release recorded as 2026-05-07
- **Observer capability or question:** WebSocket environments and authentication
- **Narrow public fact established:** The public guide lists distinct production and demo
  WebSocket URLs and requires authentication to establish a session, including for public
  market-data channels.
- **ADR-0012 capability class:** `STREAM_READ`
- **Limitations:** No connection, handshake, credential, channel, or reconnect behavior was
  tested.
- **Conflicts:** Legacy shared hosts remain documented and require an explicit allowlist choice.
- **Current disposition:** Blocked; no WebSocket connection authorized.
- **Revalidation trigger:** WebSocket URL, handshake, authentication, channel, or host change.

### KOBS-18

- **Official page title:** WebSocket Connection
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Session, subscription, and sequence control
- **Narrow public fact established:** The reference documents authenticated session
  establishment, subscription identifiers, acknowledgements, and sequenced messages.
- **ADR-0012 capability class:** `STREAM_READ`
- **Limitations:** Sequence continuity, failure behavior, limits, and recovery were not tested.
- **Conflicts:** None identified.
- **Current disposition:** Blocked pending handshake, sequence, rate, and recovery gates.
- **Revalidation trigger:** Connection, command, acknowledgement, sequence, or auth change.

### KOBS-19

- **Official page title:** Orderbook Updates
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Fixed-point updates recorded in changelog through
  2026-03-12
- **Observer capability or question:** Order-book snapshot and delta stream
- **Narrow public fact established:** The authenticated channel is documented to send a full
  snapshot followed by sequenced deltas with fixed-point price and quantity fields.
- **ADR-0012 capability class:** `STREAM_READ`
- **Limitations:** No ordering, replay, gap, price-scale, or recovery behavior was tested.
- **Conflicts:** Direction and price-scale behavior is actively changing in public documentation.
- **Current disposition:** Blocked pending stream and order-book gates.
- **Revalidation trigger:** Snapshot, delta, sequence, side, precision, subscription, or
  authentication change.

### KOBS-20

- **Official page title:** Market Ticker
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** High-precision time change recorded in 2026
- **Observer capability or question:** Market ticker stream
- **Narrow public fact established:** A ticker channel is documented after an authenticated
  WebSocket handshake for market prices, sizes, volume, open interest, and time candidates.
- **ADR-0012 capability class:** `STREAM_READ`
- **Limitations:** Ticker fields are not necessarily executable depth or accepted timestamps.
- **Conflicts:** Experimental channel variants and fields have changed in the changelog.
- **Current disposition:** Blocked; monitoring candidate only.
- **Revalidation trigger:** Channel, field, precision, timestamp, subscription, or auth change.

### KOBS-21

- **Official page title:** Public Trades
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Direction-field changes recorded in 2026
- **Observer capability or question:** Public trade stream
- **Narrow public fact established:** A trade channel is documented after an authenticated
  WebSocket handshake and emits public matched-trade information.
- **ADR-0012 capability class:** `STREAM_READ`
- **Limitations:** Trades are not resting liquidity; timestamps and direction fields change.
- **Conflicts:** Legacy and normalized direction fields coexist during migration.
- **Current disposition:** Blocked; research candidate only.
- **Revalidation trigger:** Channel, direction, time, price, precision, or auth change.

### KOBS-22

- **Official page title:** User Fills / User Orders / Market Positions
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Field changes recorded through 2026-03-25
- **Observer capability or question:** Private account WebSocket channels
- **Narrow public fact established:** Authenticated channels are documented for a member’s
  fills, orders, and market positions.
- **ADR-0012 capability class:** `ACCOUNT_SENSITIVE_READ`
- **Limitations:** No necessity, minimum schema, retention, scope enforcement, or account was
  established.
- **Conflicts:** Field and subaccount behavior changes in the changelog.
- **Current disposition:** Prohibited by default; separate account-sensitive gate required.
- **Revalidation trigger:** Any account-read proposal or private-channel/schema change.

### KOBS-23

- **Official page title:** Get Positions / Get Orders / Get Fills / Get Settlements
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Portfolio changes recorded through 2026-03-25
- **Observer capability or question:** Account-sensitive REST reads
- **Narrow public fact established:** Signed `GET` classes are documented for positions,
  member orders, member fills, and member settlement history.
- **ADR-0012 capability class:** `ACCOUNT_SENSITIVE_READ`
- **Limitations:** No account, need, field minimum, retention right, or read-scope enforcement
  was established.
- **Conflicts:** Current/historical routing and portfolio fields change actively.
- **Current disposition:** Prohibited by default; separately gated.
- **Revalidation trigger:** Any account-read proposal, scope, tier, field, cutoff, or retention
  change.

### KOBS-24

- **Official page title:** Orderbook Responses
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Single-market REST order-book authentication and
  representation
- **Narrow public fact established:** The guide says no authentication is required and describes
  native YES and NO bid arrays with derived opposing asks.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** No request, representation, precision, quantity, or runtime behavior was
  validated.
- **Conflicts:** The generated endpoint reference marks signing headers required.
- **Current disposition:** Blocked; conflict unresolved.
- **Revalidation trigger:** Reconciled official authentication evidence and HQ review.

### KOBS-25

- **Official page title:** Get Market Orderbook
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Generated single-market order-book reference
- **Narrow public fact established:** The generated reference describes the order-book `GET`
  class, bid-only representation, depth parameter, and required signing headers.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** Generated reference presentation is not runtime proof.
- **Conflicts:** Its required-authentication presentation conflicts with the order-book guide.
- **Current disposition:** Blocked; no public or authenticated fallback.
- **Revalidation trigger:** Reconciled official authentication evidence and HQ review.

### KOBS-26

- **Official page title:** Create Order (V2) / Cancel Order (V2) / Amend Order (V2) / Decrease
  Order (V2)
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** V2 migration notices displayed in 2026
- **Observer capability or question:** Single-order mutations
- **Narrow public fact established:** Separately signed create, cancel, amend, and decrease
  surfaces are documented as mutations.
- **ADR-0012 capability class:** `MUTATING_EXECUTION`
- **Limitations:** No method, path, request, account, executor, or runtime authorization exists.
- **Conflicts:** Legacy and V2 paths are changing.
- **Current disposition:** Prohibited to the observer; executor gates remain open.
- **Revalidation trigger:** A later exact mutation authorization and current reference review.

### KOBS-27

- **Official page title:** Batch Create Orders (V2) / Batch Cancel Orders (V2)
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Batch changes displayed through 2026
- **Observer capability or question:** Batch mutations
- **Narrow public fact established:** Signed batch-create and batch-cancel surfaces are
  documented, with per-item rate accounting.
- **ADR-0012 capability class:** `MUTATING_EXECUTION`
- **Limitations:** Batch semantics, partial outcomes, idempotency, limits, and errors are
  unverified.
- **Conflicts:** Availability and V2 shapes change in the changelog.
- **Current disposition:** Prohibited to the observer; separately gated for a future executor.
- **Revalidation trigger:** Later batch-specific authorization and current reference review.

### KOBS-28

- **Official page title:** Create Subaccount / Transfer Between Subaccounts / Get Subaccount
  Transfers
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Subaccount endpoints documented in 2026
- **Observer capability or question:** Subaccount and transfer administration
- **Narrow public fact established:** Signed surfaces are documented for subaccount creation,
  transfers, and transfer history.
- **ADR-0012 capability class:** `PROHIBITED`
- **Limitations:** Account administration is outside observer purpose and outside generic order
  authority.
- **Conflicts:** None identified.
- **Current disposition:** Prohibited.
- **Revalidation trigger:** Only a wholly separate account-administration authorization.

### KOBS-29

- **Official page title:** Rate Limits and Tiers
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Not displayed
- **Observer capability or question:** Token budgets, tiers, and `429` behavior
- **Narrow public fact established:** Public documentation describes tier-specific token
  budgets, separate read/write accounting, per-operation costs, burst behavior, and `429`
  responses without standard retry headers.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** ALARIUM has no account tier; exact costs and permitted recovery remain open.
- **Conflicts:** The page recommends backoff, but Stage 6E authorizes no retry.
- **Current disposition:** Open rate and recovery evidence; no implementation.
- **Revalidation trigger:** Account tier, cost, budget, header, burst, or retry-guidance change.

### KOBS-30

- **Official page title:** Market Lifecycle
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Lifecycle changes recorded through 2026-05-05
- **Observer capability or question:** Lifecycle, determination, settlement, and maintenance
- **Narrow public fact established:** The page distinguishes market statuses, transitions,
  lifecycle messages, determination, dispute, amendment, finalization, settlement timing, and
  exchange pause behavior.
- **ADR-0012 capability class:** `PUBLIC_READ`
- **Limitations:** Stream delivery needs authentication; status does not establish ALARIUM
  eligibility or authoritative outcome acceptance.
- **Conflicts:** REST and WebSocket terms are not identical and lifecycle events change.
- **Current disposition:** Public metadata candidate; stream portion blocked.
- **Revalidation trigger:** Status, transition, event, timing, result, or settlement change.

### KOBS-31

- **Official page title:** API Changelog
- **Official domain:** `docs.kalshi.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Current visible entries through 2026-05-07
- **Observer capability or question:** Active version and SDK/specification changes
- **Narrow public fact established:** The changelog records breaking, upcoming, released, host,
  field, lifecycle, precision, historical, WebSocket, OpenAPI, and SDK-related changes.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** It is not a complete compatibility guarantee and may not backfill all history.
- **Conflicts:** Current references and migration windows can coexist.
- **Current disposition:** Mandatory revalidation source; no generated artifact authorized.
- **Revalidation trigger:** Every authorization, release, deprecation, or unexplained schema
  difference.

### KOBS-32

- **Official page title:** Kalshi Developer Agreement v1.1
- **Official domain:** `kalshi-public-docs.s3.amazonaws.com`
- **Retrieval date:** 2026-07-27; rechecked 2026-07-28
- **Displayed documentation/changelog date:** Version 1.1; effective date not established by
  this review
- **Observer capability or question:** Intended use, access, storage, sharing, and agreement
  obligations
- **Narrow public fact established:** The public agreement states that API use is governed by
  binding terms and includes restrictions relevant to collecting, caching, aggregating,
  storing, and sharing API data.
- **ADR-0012 capability class:** `UNVERIFIED`
- **Limitations:** No terms were accepted and no legal conclusion or workflow approval was made.
- **Conflicts:** Technical documentation does not supersede legal or commercial review.
- **Current disposition:** Compliance gate open; no API use or storage authorized.
- **Revalidation trigger:** Legal/compliance review, version change, intended workflow, storage,
  retention, redistribution, or account proposal.

## 8. Evidence dispositions and revalidation

Observer evidence uses these dispositions:

| Disposition | Meaning | Effect |
|---|---|---|
| `public candidate established` | Current official public text narrowly describes a candidate capability. | No implementation, access, permission, or runtime gate passes. |
| `open` | Required evidence or approval is incomplete. | Capability remains blocked. |
| `failed` | Evidence contradicts a requirement or a validation failed. | Stop; record failure; no repair or fallback without authority. |
| `expired` | Evidence exceeded its validity window or changed. | Treat as failed until revalidated. |
| `not applicable` | A requirement is demonstrably outside one exact candidate capability. | Does not waive it for another capability. |

These terms are compatible with the provider-preflight policy's safe-summary approach: a public
candidate is not a passed provider-specific or implementation gate. Evidence is append-only;
conflicting evidence is retained rather than overwritten. Expired, missing, ambiguous, or
conflicting evidence fails closed.

Revalidation occurs before every capability authorization, after any changelog or reference
change, at a defined evidence-expiry boundary, after an incident, and whenever observed behavior
would contradict the reviewed documentation. Revalidation itself does not authorize a request.

## 9. Capability taxonomy

Exactly these seven capability classes are valid:

| Capability class | Observer meaning | Stage 6E disposition |
|---|---|---|
| `PUBLIC_READ` | Candidate read documented as not requiring customer authentication. | Planning candidate only; no request or code authorized. |
| `AUTHENTICATED_READ` | Signed read not inherently tied to private portfolio state. | Blocked pending endpoint, credential, scope, and security authorization. |
| `STREAM_READ` | Authenticated WebSocket establishment plus exact approved read-only channels. | Blocked pending handshake, channel, sequence, rate, and recovery authorization. |
| `ACCOUNT_SENSITIVE_READ` | Signed read or stream containing positions, orders, fills, settlements, balances, or customer state. | Prohibited by default; separately gated. |
| `MUTATING_EXECUTION` | Request that creates, changes, decreases, cancels, or batches venue orders. | Executor-only candidate; prohibited to the observer. |
| `PROHIBITED` | Surface outside observer purpose or carrying unacceptable authority. | Must not be implemented, called, or used as fallback. |
| `UNVERIFIED` | Official evidence is conflicting, incomplete, stale, or insufficient for safe classification. | Blocking; no provisional access or fallback. |

Classification is not entitlement, scope-enforcement proof, legal approval, storage permission,
runtime verification, schema compatibility, or implementation authority.

## 10. Environment and hostname matrix

No hostname is approved by this plan. The entries below are evidence candidates for a later
network allowlist.

| Surface | Publicly documented host class | Credential expectation | Future owner | Current disposition | Fail-closed behavior |
|---|---|---|---|---|---|
| Production REST | Dedicated production REST host; legacy shared host also documented | None for exact approved public classes; signed credential otherwise | Observer for reads only | OPEN | Reject all traffic until one exact host, TLS rule, and endpoint set are approved |
| Production WebSocket | Dedicated production WebSocket host; legacy shared host also documented | Signed connection handshake | Observer for read channels only | OPEN | No connection |
| Demo REST | Dedicated demo REST host; legacy demo host also documented | Separate demo credential for signed classes | Observer or future executor only within separate authorization | OPEN | Reject cross-environment use |
| Demo WebSocket | Dedicated demo WebSocket host; legacy demo host also documented | Separate demo credential | Observer only after stream authorization | OPEN | No connection |
| Historical classes | Environment-specific REST namespace under an approved host | Class-specific; public candidates only where documented | Observer | OPEN | No current/historical fallback or mixing |
| Legacy or alternate hosts | Compatibility hosts named in public documentation | Same environment; exact credential rules unresolved | None until explicitly chosen | `UNVERIFIED` | Reject |
| Unexpected redirect target | Any host reached by redirect | Unknown | None | `PROHIBITED` | Do not follow; record rejection |
| Unknown hostname | Any unreviewed hostname | Unknown | None | `PROHIBITED` | Block DNS/connection attempt |

Demo and production credentials must be distinct. A public request must not silently become an
authenticated request; an observer credential must not fall back to an executor credential.
TLS identity, redirect policy, DNS behavior, certificate validation, proxy behavior, and exact
hostname allowlists remain future security evidence.

## 11. Public REST endpoint-class inventory

The following are non-executable classes and path templates. They are not request instructions or
allowlist entries. Every row remains unimplemented.

| Endpoint class | Method | Class | Public auth claim | Candidate normalized record | Pagination | Tier behavior | Disposition / fail closed |
|---|---|---|---|---|---|---|---|
| Series list | `GET` | `PUBLIC_READ` | Public | Series identity and versioned metadata | Filters; cursor behavior must be confirmed | Original class documented across age | Candidate; reject unknown filters or schema |
| Series detail | `GET` | `PUBLIC_READ` | Public | One series, rules references, settlement-source metadata | None expected; revalidate | Original class documented across age | Candidate; reject missing identity or rules |
| Event list | `GET` | `PUBLIC_READ` | Public | Event identity, series link, metadata | Cursor-bounded | Events remain on original class; nested markets may be tier-limited | Candidate; reject incomplete lineage |
| Event detail | `GET` | `PUBLIC_READ` | Public | One event and approved nested metadata | None expected; revalidate | Nested markets may differ by cutoff | Candidate; reject partial or ambiguous nesting |
| Market list | `GET` | `PUBLIC_READ` | Public | Market identity, contract, rules, lifecycle, public prices | Cursor-bounded | Older settled markets use historical class | Candidate; reject mixed tiers |
| Market detail | `GET` | `PUBLIC_READ` | Public | One market with exact rules and lifecycle version | None expected; revalidate | Older settled market routing must follow cutoff | Candidate; reject identity or rules ambiguity |
| Public trades | `GET` | `PUBLIC_READ` | Public | Matched-trade observation | Cursor-bounded | Older trades use historical class | Research candidate; never substitute for depth |
| Market candlesticks | `GET` | `PUBLIC_READ` | Public | Interval aggregate | Fixed range; no implicit traversal | Older market candles use historical class | Research candidate; never treat as atomic quote |
| Event candlesticks | `GET` | `PUBLIC_READ` | Public | Per-market interval aggregates for one event | Fixed range | Tier behavior must be revalidated | Research candidate; reject partial event result |
| Exchange status | `GET` | `PUBLIC_READ` | Public | Exchange/trading availability evidence | None expected | Current operational class | Candidate; outage never expands authority |
| Historical cutoff | `GET` | `PUBLIC_READ` | Public | Dated tier-routing evidence | None expected | Defines class boundary candidates | Candidate; ambiguity blocks both tiers |
| Historical markets | `GET` | `PUBLIC_READ` | Public | Historical market observation | Cursor-bounded | Historical only | Candidate; no current-tier mixing |
| Historical trades | `GET` | `PUBLIC_READ` | Public | Historical matched-trade observation | Cursor-bounded | Historical only | Candidate; no current-tier mixing |
| Historical candlesticks | `GET` | `PUBLIC_READ` | Public | Historical interval aggregate | Fixed range | Historical only | Candidate; no cross-tier reconstruction |
| Single-market order book | `GET` | `UNVERIFIED` | Conflicting | None until conflict closes | Depth bound documented; unverified | Current-class semantics unverified | Block completely |

Every future public authorization must state exact method, path class, allowed parameters,
required filters, bounds, cadence, status handling, response size, schema, timestamp treatment,
and retention. “Public” never permits automatic discovery of new paths or parameters.

## 12. Single-market REST order-book authentication conflict

The public Orderbook Responses guide says that the single-market REST order book requires no
authentication. The generated Get Market Orderbook reference displays the signing headers as
required. Both statements are retained as evidence.

The class is therefore `UNVERIFIED`, not provisionally public and not provisionally
authenticated. Stage 6E authorizes no request to resolve the conflict. There is no
public-to-authenticated fallback, no credential trial, and no alternate endpoint substitution.
No parser, normalizer, fixture, order-book reconstruction, or transport implementation may begin
for this class until current official evidence is reconciled and HQ separately authorizes the
resolved class.

The resolution gate must determine at least environment, hostname, method, path, parameters,
authentication, signing path, credential scope, rate cost, schema, precision, depth bounds,
retention, and error behavior. Silence or a successful response would not by itself resolve the
authorization question.

## 13. Authenticated REST-read inventory

Authenticated reads are distinct from account-sensitive reads. A documented `read` scope is not
proof that the credential can be sufficiently restricted or that enforcement is uniform.

| Signed read candidate | Purpose | Scope evidence required | Credential owner | Environment | Account-data risk | Disposition / fail closed |
|---|---|---|---|---|---|---|
| Single-market order book, only if the conflict resolves to signed access | Current native bid depth | Provider- and account-specific proof of exact read-only enforcement | Future observer | Exact demo or production environment | Expected non-account data; still unverified | `UNVERIFIED`; no request |
| Any other signed non-account `GET` identified by later revalidation | Exact future purpose must be stated | Endpoint-specific scope, method, path, response, and non-mutation evidence | Future observer | One environment only | Must prove no private account content | `UNVERIFIED`; absent exact evidence, reject |
| Positions, orders, fills, balances, member settlements | Not a non-account read | Account-sensitive minimization and scope evidence | Future observer only after separate gate | One environment only | High | Classified separately as `ACCOUNT_SENSITIVE_READ`; prohibited by default |
| Key inventory, account profile, funding, transfers, administration | Outside observer purpose | Not applicable | None | None | High | `PROHIBITED` |

The authenticated-read gate requires a distinct observer credential, separate managed secret
store, named owner, exact scope, issuance and revocation evidence, redaction controls, and
runtime proof. Absence of sufficiently restricted enforcement blocks the capability; it never
justifies use of an executor credential.

## 14. WebSocket authentication and session boundary

All reviewed WebSocket sessions require a signed connection handshake, including sessions used
only for public market-data channels. No WebSocket connection is authorized by this plan.

A future approved session record must include:

- Exact demo or production environment and approved environment-specific URL.
- Observer-only credential reference, never credential material.
- Process identity, session ID, connection-establishment start and completion times.
- Authentication outcome, negotiated protocol, TLS identity, and redacted request lineage.
- Approved channel and market scope, subscription acknowledgement, and schema version.
- Local clock evidence and any provider time candidate without conflating them.
- Connection-close reason and final disposition.

Authentication failure, host mismatch, wrong environment, clock disagreement, unexpected
redirect or proxy, unapproved channel, unknown acknowledgement, or missing immutable session
record rejects the session. Stage 6E authorizes no reconnect. Observer and executor credentials
must never be shared.

## 15. Public market-data channel inventory

“Public” below describes message content after the required authenticated handshake; it does not
mean an unauthenticated WebSocket.

| Channel class | Documented name | Class | Handshake | Message purpose | Sequence/timestamp candidates | Disposition / fail closed |
|---|---|---|---|---|---|---|
| Market ticker | `ticker` | `STREAM_READ` | Authenticated | Prices, top-of-book sizes, volume, open interest, time candidates | Subscription lineage; message time candidates; exact sequence must be revalidated | Blocked; ticker is not executable depth |
| Public trades | `trade` | `STREAM_READ` | Authenticated | Matched transactions | Subscription lineage and trade time candidates | Blocked; trades are not resting liquidity |
| Market lifecycle | `market_lifecycle_v2` | `STREAM_READ` | Authenticated | Creation, activation, deactivation, close-date, determination, settlement, metadata changes | Event and subscription lineage; sequence rules must be revalidated | Blocked; unknown state fails closed |
| Multivariate lifecycle | `multivariate_market_lifecycle` | `STREAM_READ` | Authenticated | Lifecycle messages for documented multivariate class | Event and subscription lineage | Blocked; outside initial market scope unless separately approved |
| Order-book updates | `orderbook_delta` with snapshot/delta message types | `STREAM_READ` | Authenticated | Native book snapshot followed by deltas | Subscription ID and documented sequence values required | Blocked; no state before validated snapshot |
| Any unreviewed channel | Unknown | `UNVERIFIED` | Unknown | Unknown | Unknown | Reject subscription |

No channel is implemented. Channel names, public/private labels, price-scale controls,
subscription parameters, sequence behavior, and schema must be revalidated against the current
WebSocket reference and AsyncAPI before authorization.

## 16. Private account-channel exclusions

Private account channels default to prohibited observation.

| Channel class | Documented name | Class | Sensitive content | Current disposition | Exact later gate |
|---|---|---|---|---|---|
| User fills | `fill` | `ACCOUNT_SENSITIVE_READ` | Member fills, order lineage, position effects, fees, subaccount data | Prohibited | Authenticated WebSocket plus account-sensitive minimization |
| User orders | `user_orders` | `ACCOUNT_SENSITIVE_READ` | Resting, filled, canceled, and updated member orders | Prohibited | Authenticated WebSocket plus account-sensitive minimization |
| Market positions | `market_positions` | `ACCOUNT_SENSITIVE_READ` | Member position, exposure, realized P&L, fees | Prohibited | Authenticated WebSocket plus account-sensitive minimization |
| Order-group updates | `order_group_updates` | `ACCOUNT_SENSITIVE_READ` | Member order-group limits and lifecycle | Prohibited | A later executor/account-state authorization, not observer default |
| Communications or other private channel | Any private class | `PROHIBITED` | Customer communications or account operations | Prohibited | A wholly separate, exact authorization |

Collection requires proof of necessity, exact minimum fields, provider-enforced read-only scope,
account and subaccount boundary, retention, redaction, access control, incident handling, and HQ
approval. Omission of a market filter must never silently broaden collection to all account
activity.

## 17. Observer-owned configuration and allowlists

Future observer configuration must be immutable for one acquisition run, versioned,
content-digested, independently reviewed, and referenced by every observation.

| Configuration area | Required control |
|---|---|
| Environment | Exactly one of an approved demo or production observer environment |
| REST hosts | Exact hostname allowlist; legacy alternatives excluded unless individually approved |
| WebSocket hosts | Exact hostname and URL allowlist by environment |
| Endpoint classes | Exact reviewed path classes only |
| HTTP methods | Exact method per class; reads never imply mutation |
| Parameters | Named allowlist, fixed defaults, value domains, and response-size bounds |
| Series allowlist | Explicit series identifiers; empty means no authority |
| Event/market scope | Explicit derivation rule or identifiers; no model-driven expansion |
| Channel allowlist | Exact names and subscription parameter schema |
| Cadence | Minimum interval, maximum attempts, schedule, and stop condition |
| Pagination | Maximum pages, records, elapsed time, cursor rules, and completion condition |
| Historical handling | Exact tier, cutoff evidence, and no-fallback rule |
| Credential reference | Service/environment-specific opaque reference; never secret material |
| Rate budget | Finite read budget below current documented/account limits |
| Retry budget | Zero until separately authorized |
| Reconnect budget | Zero until separately authorized |
| Recovery budget | Zero until separately authorized |
| Schema versions | Exact reviewed REST/stream schema fingerprints |
| Normalization version | Exact deterministic mapping and validation version |

Configuration changes require architecture, security, data, compliance, and operational review
as applicable. ALARIUM model output, proposals, recommendations, or runtime messages cannot alter
this authority.

## 18. Transport validation

Transport validation precedes parsing, normalization, or storage.

| Check | Required evidence | Rejection behavior |
|---|---|---|
| Hostname | Exact allowlisted environment-specific host | Reject before request or connection |
| TLS identity | Valid chain, hostname match, approved policy | Reject and record redacted evidence |
| Path class | Exact approved template and normalized path | Reject path construction |
| Method | Exact approved method | Reject method escalation |
| Parameters | Allowlisted names, types, values, encoding, and bounds | Reject acquisition |
| Status class | Exact expected success/error classes | Preserve outcome; do not retry |
| Content type | Exact approved media type and character encoding | Reject body |
| Body size | Finite compressed and uncompressed bounds | Terminate and reject |
| Compression | Approved algorithms and decompression bounds | Reject unknown or excessive content |
| Redirect | Disabled unless a later exact rule authorizes one target | Do not follow |
| Cache headers | Preserve separately as metadata candidates | Never treat as observation time |
| Provider request ID | Retain only safe redacted identifier if present | Missing value handled by class policy |
| Local timing | Monotonic duration plus aware UTC request start/completion/receipt | Reject impossible ordering |
| Schema | Exact approved schema/version and required fields | Reject entire acquisition |
| Rate metadata | Preserve safe headers separately | Never authorize retry or burst |
| Secrets | Redact before logs, errors, metrics, traces, or records | Stop on redaction failure |

An unexpected transport condition invalidates the acquisition. It does not trigger an alternate
host, credential, method, endpoint, redirect, retry, or schema.

## 19. Normalized observation envelope

The envelope is a future contract candidate, not an implemented source contract. “Required”
means required if that transport or state is later authorized.

| Field | Type or semantic form | Requirement / transports | Validation and rejection |
|---|---|---|---|
| `observation_id` | Globally unique immutable ID | Required; all | Reject missing, reused, or mutable identity |
| `venue` | Controlled enum value for Kalshi | Required; all | Reject unknown venue |
| `environment` | Approved demo/production enum | Required; all | Reject mismatch or cross-environment data |
| `capability_class` | One of the seven ADR classes | Required; all | Reject unknown or unauthorized class |
| `transport` | REST or WebSocket enum | Required; all | Reject mismatch |
| `hostname_class` | Versioned approved-host identifier | Required; all | Reject unknown host |
| `endpoint_or_channel_class` | Versioned allowlist key | Required; all | Reject unapproved class |
| `http_method` | Uppercase method | Required for REST; absent for stream | Reject missing REST method or stream contamination |
| `series_ticker` | Provider alias string | Conditional by record | Reject malformed alias; never canonicalize by itself |
| `event_ticker` | Provider alias string | Conditional by record | Reject malformed alias; preserve lineage |
| `market_ticker` | Provider alias string | Required for market-scoped records | Reject missing or ambiguous market |
| `lifecycle_status` | Versioned documented value | Conditional for market/lifecycle records | Unknown value blocks downstream use |
| `documented_api_version` | Reviewed documentation/reference identity | Required; all | Reject absent evidence version |
| `schema_version` | Exact schema fingerprint/version | Required; all | Reject unknown or changed schema |
| `normalization_version` | Deterministic mapping version | Required; normalized records | Reject unapproved mapper |
| `request_started_at` | Aware UTC local time | Required for REST | Reject missing or after completion |
| `response_completed_at` | Aware UTC local transport completion | Required for REST | Reject before request start |
| `received_at` | Aware UTC first complete local receipt | Required; all | Reject missing, naive, or impossible time |
| Provider timestamp candidates | Separately named aware values plus raw precision metadata | Conditional; all | Never merge or silently promote |
| `observed_at` | Accepted source-observation time | Required for quote/proposal eligibility | Missing truth blocks downstream use |
| `observed_at_basis` | Controlled evidence-basis enum | Required when `observed_at` exists | Reject unknown or unsupported basis |
| `subscription_id` | Immutable session subscription alias | Required for stream | Reject missing lineage |
| `sequence_id` | Exact documented sequence value | Conditional/required for sequenced stream | Reject nonconforming or gapped value |
| `previous_sequence_id` | Prior accepted sequence | Required for delta application | Reject discontinuity |
| `snapshot_id` | Immutable snapshot identity | Required for snapshots and derived stream state | Reject missing or mixed snapshot |
| Pagination lineage | Chain ID, page index, input/output cursor digests | Required for paginated REST | Reject loop, gap, or ambiguity |
| Historical cutoff lineage | Cutoff evidence ID, value, retrieval time, tier | Required for tiered REST | Reject stale or ambiguous cutoff |
| `payload_digest` | Cryptographic digest of exact received bytes | Required if raw acquisition later authorized | Reject missing integrity; digest is not retention permission |
| `normalized_digest` | Cryptographic digest of canonical normalized record | Required; all accepted records | Reject mismatch |
| `contract_rules_digest` | Digest of material contract/rules version | Required for contract-dependent use | Reject absent or changed rules |
| `stale_flag` | Boolean plus reason and threshold version | Required; all | True blocks quote/proposal use |
| `gap_flag` | Boolean plus gap evidence | Required for stream state | True invalidates dependent state |
| `replay_flag` | Boolean plus original lineage | Required for replay/backfill records | Reject undisclosed replay |
| `correction_flag` | Boolean plus prior-record link | Required for corrections | Never overwrite prior record |
| `metadata_change_flag` | Boolean plus old/new digest links | Required for material metadata change | Invalidate dependents pending review |
| `provenance` | Immutable acquisition/config/evidence references | Required; all | Reject incomplete lineage |
| `disposition` | Accepted, rejected, or manual-review enum | Required; all | Unknown state rejects |
| `rejection_reason` | Controlled code and safe detail | Required when rejected | Inability to record blocks acquisition |
| `manual_review_reason` | Controlled code and safe detail | Required when review is needed | Blocks downstream use until resolved |

Credentials, private keys, signatures, authorization headers, cookies, payment data, personal
identity, unnecessary account IDs, and raw sensitive account content are excluded from the
envelope. No field itself grants acquisition, storage, or execution authority.

## 20. `received_at`, sampling intervals, and provider timestamp candidates

`received_at` is the observer's aware UTC time at first complete local receipt of the response or
complete WebSocket message. It is local evidence, not a venue-generated observation timestamp.

| Time evidence | Retention rule | Permitted meaning |
|---|---|---|
| REST `request_started_at` | Record immediately before transport begins | Lower boundary of the local sampling interval |
| REST `response_completed_at` | Record at complete transport/body completion | Transport-completion evidence |
| REST `received_at` | Record at first complete locally usable receipt | Local receipt; never silently provider time |
| WebSocket complete-message receipt | Record after one full validated frame/message is available | Stream `received_at` candidate |
| Object creation time | Preserve under exact provider field name | Candidate object lifecycle time only |
| Object update time | Preserve under exact provider field name | Candidate metadata/update time only |
| Trade time | Preserve under exact provider field name and precision | Candidate matched-trade time only |
| Lifecycle time | Preserve by event type | Candidate lifecycle transition time only |
| Determination time | Preserve separately | Candidate result-determination time only |
| Settlement time | Preserve separately | Candidate public or member settlement time only |
| HTTP `Date` | Preserve as transport metadata if safe | Server-response metadata; not observation time |
| Cache metadata | Preserve age/date/validator separately | Cache evidence; not observation time |
| Historical cutoff | Preserve with retrieval time and tier | Routing evidence; not observation time |

The REST sampling interval is the closed local interval from request start through first complete
receipt. A response cannot be assumed atomic at either endpoint of that interval. Each provider
timestamp candidate retains its original name, value, timezone evidence, precision, object
scope, and schema version. Conflicting or absent timestamps are preserved as uncertainty rather
than collapsed.

## 21. `observed_at` acceptance

`observed_at` means the accepted source time for the complete fact being used, not when ALARIUM
received it and not whichever provider field is most convenient.

| Requirement | Acceptance rule | Failure behavior |
|---|---|---|
| Source semantics | The official schema and later runtime evidence must show that the timestamp applies to the complete observation | Keep as named candidate; no quote/proposal use |
| Basis | `observed_at_basis` names the exact accepted provider field or an approved bounded REST-sampling basis | Unknown basis rejects |
| Timezone | Aware UTC conversion with retained original offset/format | Naive or ambiguous time rejects |
| Precision | Preserve documented and delivered precision; do not invent finer precision | Precision uncertainty blocks strict timing use |
| Completeness | Every component used in one observation shares a valid atomic scope | Partial or mixed-time observation rejects |
| REST atomicity | A later plan must prove whether one response represents one atomic observation or a bounded interval | Until proven, retain request/receipt interval and block executable use |
| Stream atomicity | One validated message or snapshot/delta transaction has one documented sequence scope | Mixed messages or sequences reject |
| Cache relationship | Cache headers and age are separate evidence; accepted provider time must remain truthful after cache analysis | Unknown cache age blocks freshness use |
| Ordering | Provider time, local receipt, sequence, and corrections must be mutually consistent within explicit tolerances | Clock/order conflict requires manual review |
| Corrections | A corrected timestamp creates an append-only new version linked to the original | Never overwrite |
| Scheduled start | Observation must be strictly before the authoritative scheduled start known at observation time | Exactly-at-start and post-start observations reject |
| Missing truth | No candidate is silently promoted to create an `observed_at` | Downstream quote/proposal use prohibited |

An accepted provider timestamp requires dated public schema evidence, later separately authorized
runtime evidence, object-scope proof, clock and precision analysis, cache analysis, and explicit
HQ approval. Local `received_at` remains local receipt even if it is the only available time.

## 22. REST snapshot identity and duplicate handling

Each REST acquisition is append-only and independently identified.

| Condition | Required record | Disposition |
|---|---|---|
| New acquisition | Unique acquisition ID, config digest, request scope, timing, transport evidence, payload digest | Validate independently |
| Fixed request scope | Exact host class, method, path class, filters, parameter values, and tier | Reject any drift |
| Exact byte duplicate | New acquisition record plus link to prior matching payload digest | Preserve both attempts; do not duplicate normalized state silently |
| Semantic duplicate | New acquisition and normalized digest matching prior record | Preserve provenance and disposition |
| Changed response | New payload and normalized digests plus change classification | Append new version; evaluate metadata/rules impact |
| Partial response | Completeness failure, received bytes digest if retention is authorized, rejection reason | Reject entire acquisition |
| Correction | New record linked to corrected observation and source evidence | Never overwrite original |
| Unknown identity | Rejection with conflicting aliases and evidence | No canonical match |

A response never overwrites an earlier observation. Equality of content does not erase the fact
that another acquisition occurred. Retries, if ever authorized, also receive new attempt and
acquisition identities.

## 23. Pagination lineage and bounded traversal

Pagination is explicit work, not an invisible client feature.

| Element or condition | Required rule | Fail-closed result |
|---|---|---|
| Initial request | Empty/initial cursor state, fixed filters, chain ID, page index zero | Reject implicit cursor |
| Returned cursor | Preserve a digest or safe exact value under approved retention | Reject malformed value |
| Next-page request | Must reference prior accepted cursor and identical fixed scope | Reject scope change |
| Acquisition-chain ID | One immutable ID across all pages | Reject mixed chains |
| Page number | Monotonic bounded integer | Reject skip or duplicate application |
| Page bound | Exact maximum pages, records, bytes, and elapsed duration | Stop incomplete; no overflow |
| Empty page | Accept only under documented terminal semantics | Otherwise incomplete |
| Repeated cursor | Detect loop | Stop and reject chain |
| Missing cursor | Accept as completion only when schema documents it | Otherwise incomplete |
| Changing content between pages | Detect duplicate, missing, or inconsistent identities and update times | Reject atomic reconstruction; retain pages separately |
| Partial acquisition | Preserve acquired pages and rejection, subject to retention approval | Emit no complete snapshot |
| Completion | Documented terminal cursor plus all page/schema/count checks | Only then may a complete collection be proposed |

There is no implicit unbounded pagination, parallel page fan-out, hidden SDK traversal, or
automatic restart. A later authorization must bound every page as a separately counted request.

## 24. Current and historical tier separation

| Tier concern | Required evidence | Prohibited behavior |
|---|---|---|
| Current market tier | Current cutoff evidence, retrieval time, exact endpoint class, current schema | No assumption that all settled markets remain present |
| Historical market tier | Cutoff evidence and historical endpoint class | No fallback from current without explicit plan |
| Current trade tier | Trade cutoff evidence and exact filters | No crossing cutoff within one snapshot |
| Historical trade tier | Historical trade class and tier-specific schema | No merging without explicit lineage |
| Current/historical candlesticks | Market cutoff plus exact candle class | No cross-tier interval reconstruction |
| Account orders/fills cutoff | Sensitive cutoff metadata only | Does not authorize member-order or fill reads |
| Retrieval time | Aware UTC local time for cutoff and data acquisitions | No stale cutoff reuse beyond approved window |
| Tier schema | Separate schema fingerprints and normalizers | No assumption of field or identifier continuity |

Current and historical observations remain separately identified. No silent fallback,
cross-tier deduplication, cross-tier order book, or cross-tier atomic snapshot is allowed.
Cutoff ambiguity invalidates the affected acquisition.

## 25. WebSocket subscription and initial snapshot

A future authorized subscription requires:

- One immutable session ID and one environment/hostname identity.
- One subscription ID, exact channel name, exact market scope, parameter digest, and
  configuration version.
- A validated acknowledgement bound to the requested channel and scope.
- An exact schema version and contract/rules digest.
- A documented sequence baseline.
- For stateful order-book use, one complete validated full snapshot before any delta is applied.
- One immutable snapshot ID, payload digest, normalized digest, and local receipt time.

No usable order-book state exists before the full snapshot passes identity, schema, side, price,
quantity, sequence, rules, and completeness checks. Deltas received before the snapshot are
retained only as rejection evidence if authorized; they are never buffered into an inferred
book. A subscription acknowledgement is not a data snapshot.

## 26. Delta application, sequence integrity, and duplicate behavior

| Condition | Required handling | State effect |
|---|---|---|
| Contiguous sequence | Current sequence follows the exact documented prior sequence | Apply once atomically |
| Prior sequence | Must match last accepted state and subscription lineage | Mismatch invalidates state |
| Exactly-once application | Record message digest and applied transition | A second application is prohibited |
| Exact duplicate | Preserve duplicate evidence without reapplying | State unchanged |
| Same sequence, changed content | Integrity conflict | Invalidate state and require manual review |
| Out-of-order message | Do not reorder speculatively | Invalidate affected state |
| Missing sequence | Gap | Invalidate affected state |
| Malformed delta | Reject entire delta | Invalidate affected state unless official semantics prove isolation |
| Negative resulting quantity | Arithmetic/data failure | Invalidate book |
| Unknown side or price level | Schema/semantic failure | Invalidate book |
| Multiple changes in one message | Validate and apply as one atomic transition | Any component failure rejects all components |

Sequence arithmetic, wraparound, subscription-update behavior, message atomicity, and whether
every channel is sequenced remain future evidence. No automatic recovery follows invalidation.

## 27. Gaps, staleness, reconnects, and recovery

| Event | Required future behavior | Stage 6E status |
|---|---|---|
| Sequence gap | Mark gap, invalidate dependent state, record expected/received sequence | No recovery authorized |
| Disconnected session | Close lineage and mark all session-derived state stale | No reconnect authorized |
| Stale prior state | Retain for audit with stale flag | No quote/proposal use |
| Reconnect | Must create a new session identity after separate finite authorization | Prohibited now |
| Resubscription | Must create new subscription lineage | Prohibited now |
| Replacement snapshot | Must be complete, independently validated, and linked to the invalid state | Prohibited now |
| Replay or backfill | Must identify source, range, tier, ordering, and replay flag | Prohibited now |
| Missed lifecycle message | Invalidate lifecycle certainty and dependent eligibility | No inferred transition |
| Missed settlement metadata | Preserve unresolved state | No automatic grading or settlement |
| Recovery evidence | Incident, gap, outage, authorization, attempts, and stop conditions | Not established |

Stage 6E authorizes no automatic reconnect, resubscription, replacement snapshot, replay,
backfill, or recovery. A later plan must provide exact budgets, prerequisites, attempt
accounting, stale-state isolation, and stop conditions.

## 28. Native order-book representation

The observer must preserve the venue's native representation before any derivation.

| Element | Required representation | Validation |
|---|---|---|
| Native YES bids | Exact documented price string/Decimal and fixed-point quantity | Validate side, price structure, range, step, quantity |
| Native NO bids | Exact documented price string/Decimal and fixed-point quantity | Validate independently |
| Price units | Explicit dollar/fixed-point unit and precision | Reject mixed or implicit units |
| Quantity units | Explicit fixed-point contracts and precision | Reject lossy conversion |
| Price-level structure | Versioned market-specific structure | Reject unknown structure |
| Valid price ranges | Versioned ranges and steps from the same contract version | Reject out-of-range level |
| Market-specific steps | Exact Decimal increments | Reject nonconforming tick |
| Snapshot provenance | Session, subscription, snapshot, schema, rules, digests | Reject missing lineage |
| Delta provenance | Session, subscription, prior/current sequence, message digest | Reject missing lineage |

Native state is append-only. A normalized native level retains whether it came from a REST
snapshot or stream snapshot/delta. No derived level replaces or disguises its native source.

## 29. Derived asks and complement arithmetic

For a binary contract with an officially established unit payoff, a derived YES ask comes from
the opposing native NO bid, and a derived NO ask comes from the opposing native YES bid.

| Derived field | Exact rule | Required provenance |
|---|---|---|
| Derived YES ask | Unit payoff minus native NO bid price using exact `Decimal` arithmetic | Opposing native NO level and quantity |
| Derived NO ask | Unit payoff minus native YES bid price using exact `Decimal` arithmetic | Opposing native YES level and quantity |
| Quantity | Exactly the opposing native bid quantity | No inferred or enlarged size |
| Label | Explicit `derived` side, source side, formula version | Never label as native |
| Precision | Exact documented unit and market-specific price structure | No binary floating point |
| Rounding | None unless an exact documented rule is separately approved | Reject need for implicit rounding |

For a documented dollar binary payoff, the complement candidate is `Decimal("1.00") - price`
only when the same rules version establishes that unit payoff and price representation. A
different payoff, nonbinary market, variable tick structure, ambiguous precision, or lossy
conversion rejects derivation.

## 30. Order-book validation and invalidation

| Condition | Validation rule | Consequence |
|---|---|---|
| Invalid price | Parse exact Decimal and approved unit | Invalidate book |
| Invalid tick | Price must lie on the same-version market step | Invalidate book |
| Invalid range | Price must lie in approved market range | Invalidate book |
| Invalid quantity | Exact nonnegative fixed-point value required | Invalidate book |
| Zero quantity | Remove exact level only under documented delta semantics | Record transition |
| Negative quantity/result | Never permitted | Invalidate book |
| Duplicate levels | Aggregate only within one atomic state under an approved deterministic rule | Otherwise invalidate |
| Nonbinary market | Complement derivation unavailable | No derived book |
| Missing side | Preserve native partial evidence only | No complete/executable book |
| Incomplete snapshot | Completeness failure | Invalidate book |
| Sequence gap | Gap flag | Invalidate all dependent state |
| Malformed delta | Atomic validation failure | Invalidate all affected state |
| Cross-snapshot mixing | Prohibited | Invalidate result |
| Cross-sequence mixing | Prohibited | Invalidate result |
| Cross-environment mixing | Prohibited | Security incident and rejection |
| Current/history mixing | Prohibited | Invalidate result |
| Rules-version mismatch | All levels must use one material contract/rules digest | Invalidate result |
| Inferred missing depth | Prohibited | No synthetic level |
| Last-trade or midpoint substitution | Prohibited | No executable liquidity claim |

An invalid or incomplete book emits no executable quote and supports no execution proposal. A
book may remain available as explicitly invalid audit evidence, never as a degraded fallback.

## 31. Trade, ticker, and candlestick limitations

These surfaces have narrower analytical meanings:

- Trades are matched transactions. They do not prove resting liquidity before or after the
  match.
- Ticker fields may summarize prices, sizes, volume, or open interest, but are not necessarily a
  complete, atomic, executable book.
- Candlesticks aggregate an interval. They are not atomic observations and cannot establish the
  order of changes inside the interval.
- A last trade, ticker value, previous value, average, high, low, close, midpoint, or implied
  complement cannot substitute for validated current displayed depth.
- An interval end time is not automatically the source observation time for every component.
- A trade size does not establish available size for another trade.

These surfaces may support separately authorized research, monitoring, replay, or anomaly
detection. They may not support an executable quote or proposal unless a later exact use case
proves timing, identity, atomicity, freshness, and liquidity semantics.

## 32. Lifecycle and market-status handling

All states are observation candidates only until separately authorized. The table is
conservative where REST status and WebSocket event names differ.

| State or event | Candidate meaning | Observation use | Proposal effect | Execution effect |
|---|---|---|---|---|
| `initialized` | Created but not open | Metadata observation | Block | Block |
| `active` | Documented open/trading state | Observe if all other checks pass | Candidate only after separate gate | Must be independently revalidated |
| `inactive` or paused | Temporarily deactivated | Observe pause evidence | Block | Block |
| `closed` | Trading ended; awaiting later lifecycle | Observe | Block | Block |
| `determined` | Result set; settlement timer may run | Observe determination evidence | Block new proposal | Block |
| `disputed` | Result challenged | Observe and flag review | Invalidate dependent proposal | Block |
| `amended` | Re-determined after dispute | Append changed result/rules version | Invalidate dependents | Block pending revalidation |
| `finalized` | REST terminal settlement-complete state | Observe public final metadata | No new proposal | Not execution authority |
| Reopened or reactivated | Close/state changed back toward activity | New version and manual review | Invalidate prior eligibility | Block until independently approved |
| `close_date_updated` | Close timing changed | Append timing/rules change | Invalidate affected forecast/proposal | Block stale proposal |
| `metadata_updated` | Material metadata may have changed | Recompute digest and classify | Invalidate if material | Block until digest matches |
| `settled` stream event | Documented stream settlement processing event | Observe with REST/stream distinction | No new proposal | Not account settlement authority |
| Unknown or future state | Unsupported value | Retain rejected evidence | Block | Block |

Provisional markets are proposal- and execution-blocking. Unsupported transitions, missing
intermediate states, clock conflicts, early-close ambiguity, determination disputes, or REST/
stream disagreement require manual review. Lifecycle evidence never expands observer access or
authorizes an order.

## 33. Contract wording and market-rule identity

The material contract surface is append-only, versioned, and content-digested.

| Material element | Required record | Change effect |
|---|---|---|
| Series identity | Provider series alias plus exact series metadata version | Revalidate event/market lineage |
| Event identity | Provider event alias, series link, title/subtitle, scope | Invalidate ambiguous mapping |
| Market identity | Provider market alias, event link, market type | Invalidate dependent observations |
| YES wording | Exact normalized text plus source digest | Material change invalidates dependents |
| NO wording | Exact normalized text plus source digest | Material change invalidates dependents |
| Strike structure | Type, floor/cap/functional/custom values as documented | Any change invalidates |
| Primary rules | Exact normalized text and source digest | Any change invalidates |
| Secondary rules | Exact normalized text and source digest | Any change invalidates |
| Settlement sources | Exact named sources and references | Any change requires review |
| Contract references | Exact public reference identities, not downloaded artifacts | Broken or changed reference blocks |
| Prohibition text | Exact applicable restrictions when present | Change requires compliance review |
| Early-close conditions | Exact conditions and capability flag | Change invalidates timing assumptions |
| Expiration rules | Expected/latest/close times and semantics | Change invalidates timing-dependent use |
| Valid prices and steps | Price-level structure, ranges, units, steps | Change invalidates book derivation |

Provider tickers remain aliases, not ALARIUM canonical identity. A later mapping must be
supported by separately authorized authoritative evidence and preserve conflicts for manual
review.

## 34. Determination, dispute, amendment, and settlement metadata

The observer must distinguish:

- A public market result from a member-specific portfolio settlement.
- Initial determination from dispute, amendment, and finalization.
- A WebSocket settlement event from the REST terminal lifecycle state.
- Settlement value from a member's realized proceeds, cost basis, fees, or P&L.
- Public settlement timestamp candidates from account settlement records.
- A metadata correction from an original value.

Public market metadata may later be a read-only observation. Member settlement records are
`ACCOUNT_SENSITIVE_READ` and prohibited by default. Neither is accepted automatically as
ALARIUM's authoritative result.

No observer record settles or grades an ALARIUM contract without the separately authorized
authoritative outcome path, canonical identity match, frozen market semantics, append-only
evidence, and grading rules. Sportradar remains the unauthorized conditional authoritative event
and outcome source; this plan does not replace it with Kalshi.

## 35. Contract and rules change detection

| Change record | Required content |
|---|---|
| Initial digest | Complete material surface, normalization version, source evidence, and effective observation |
| Metadata-change event | Exact event type, source, receipt, provider time candidates, and affected fields |
| Rules-change event | Exact changed wording/rules elements and evidence |
| Timestamp | Local receipt plus separately named provider time candidates |
| Effective version | Explicit version or conservative locally assigned version with basis |
| Old/new linkage | Prior and new digests, observation IDs, and change classification |
| Affected observations | Complete list or deterministic query digest |
| Affected forecasts | Forecast IDs/digests and invalidation state |
| Affected proposals | Proposal IDs/digests and invalidation state |
| Invalidation | Reason, time, policy version, and responsible process |
| Manual review | Reviewer class, evidence, disposition, and scope |
| Preservation | Append-only old and new records; no destructive overwrite |

Any material contract, wording, strike, timing, price structure, lifecycle, settlement-source,
determination, dispute, amendment, or rules change after a forecast or proposal invalidates that
forecast or proposal for execution purposes. A model cannot waive the invalidation.

## 36. Account-data minimization

Public-only observation is the permanent default. The fields below are only candidates after
separate account-sensitive authorization.

| Minimum candidate field | Necessity test | Normalized retention | Fail-closed rule |
|---|---|---|---|
| Market/event identity | Required to bind exposure | Provider aliases plus canonical mapping reference | Reject ambiguity |
| Position side and quantity | Required for exposure | Exact signed fixed-point quantity | Reject unknown side/unit |
| Exposure | Required for risk cap | Exact Decimal and calculation basis | Reject unavailable or stale value |
| Resting-order exposure | Required to avoid double commitment | Aggregate plus immutable source lineage | Reject incomplete order state |
| Cost basis | Only if necessary for risk/reconciliation | Minimum normalized value and basis | Exclude when not needed |
| Realized P&L | Only for daily-loss/reconciliation | Exact Decimal, period, and provenance | Reject period or basis ambiguity |
| Fees | Only for loss/reconciliation | Exact Decimal and fee category | Reject unknown units |
| Settlement result | Only for reconciliation | Result and market identity | Reject identity mismatch |
| Settlement time | Only for reconciliation | Provider candidate plus local receipt | Never relabel time |
| Subaccount distinction | Only when operationally necessary | Minimal approved opaque discriminator | Reject overbroad account scope |
| Local receipt time | Required for freshness and audit | Aware UTC | Reject missing |
| Provider update time | Conditional candidate | Preserve exact field and semantics | Do not promote silently |

Every field requires purpose limitation, access controls, retention duration, redaction,
encryption, deletion, incident procedure, and proof that a sufficiently restricted observer
credential is enforced. An account read never authorizes mutation.

## 37. Prohibited account and administrative data

The observer excludes or requires a wholly separate authorization for:

- Deposits, withdrawals, funding, bank, card, payment, or transfer data.
- Personal identity, eligibility, tax, address, communication, or support data.
- API-key inventories, private keys, signing material, authorization headers, signatures, or
  secret-store metadata beyond an opaque approved reference.
- Unnecessary account, user, member, or subaccount identifiers.
- Indefinite raw account history or raw account-payload replication into ALARIUM core.
- Subaccount creation, transfers, account-limit changes, key creation/deletion, and any
  account-administration mutation.
- Balances unless a future risk design proves exact necessity and a separate gate names them.
- Communications, RFQs, quotes, order groups, or institutional/FCM surfaces not explicitly
  approved.

Unexpected private or administrative data causes rejection, containment under an approved
policy, security/privacy review, and possible credential revocation. It is never silently
discarded while the rest of the payload is accepted.

## 38. Rate-limit and account-tier questions

The following remain open and blocking:

| Question | Evidence needed before implementation |
|---|---|
| Account tier | Exact environment/account tier and entitlement |
| Read budget | Current provider/account-specific tokens per interval |
| Write budget | Separation from reads; observer must have none |
| Endpoint costs | Exact cost per approved read |
| Channel costs | Connection, subscription, update, and message accounting |
| Pagination costs | Per-page and total-chain accounting |
| Historical costs | Exact tier and endpoint cost |
| Batch costs | Relevant only to future executor; per-item accounting |
| Account-wide limits | Whether keys/services/subaccounts share a budget |
| Subaccount interactions | Whether sensitive reads aggregate or isolate subaccounts |
| Burst behavior | Capacity, refill, and permitted headroom |
| Token replenishment | Exact clock and refill semantics |
| Cost headers | Presence, meaning, trust, and retention |
| Account-limit evidence | Current official docs plus account-specific confirmation |

Publicly described tier numbers are not ALARIUM's tier. A future observer budget must be lower
than the proven limit, independently finite, and unable to borrow from executor write capacity.

## 39. Retry, timeout, redirect, reconnect, and recovery questions

Every item remains open:

| Condition | Open question | Stage 6E rule |
|---|---|---|
| `429` | Exact quota consumption and reset semantics | Record failure; no retry |
| Missing retry headers | How timing can be known safely | No inference |
| Retry permission | Whether any endpoint may be retried | Not authorized |
| Retry count | Exact finite maximum | Zero |
| Backoff | Exact schedule and cap | Not implemented |
| Jitter | Source, range, and reproducibility | Not implemented |
| Timeout | Connect/read/total bounds and attempt accounting | Future exact plan required |
| Redirect | Allowed targets and quota/signing effect | Do not follow |
| Server error | Retry eligibility and idempotence | No retry |
| Connection failure | Whether a request reached the provider | Record uncertainty; no retry |
| Reconnect | Maximum sessions and prerequisites | Zero |
| Resubscription | Lineage, scope, and budget | Zero |
| Gap recovery | Snapshot/replay source and invalid-state isolation | Prohibited |
| Replacement snapshot | Separate request/subscription and validation | Prohibited |
| Historical backfill | Scope, tier, cutoff, budget, and ordering | Prohibited |
| Missed correction | Detection and authorized retrieval | Prohibited |
| Missed determination/settlement | Detection, authority, and retrieval | Prohibited |
| Hidden SDK/client retry | Dependency defaults and disabling proof | No SDK/client is authorized |

Stage 6E authorizes no retry, timeout-recovery action, redirect, reconnect, resubscription,
replacement snapshot, replay, backfill, or recovery. Later authority must set finite budgets,
prerequisites, immutable attempt counts, and stop conditions.

## 40. Maintenance, pause, and outage behavior

Candidate outage evidence includes:

| Evidence | Required handling |
|---|---|
| Scheduled maintenance | Record official source, expected window, receipt time, and uncertainty |
| Exchange pause | Record exchange/trading status separately from market status |
| Trading pause | Mark affected quote/proposal state ineligible |
| Estimated resume | Retain as estimate, never a retry schedule |
| WebSocket disconnection | End lineage and stale all dependent state |
| Stale REST response | Record cache/timing evidence and reject freshness use |
| Partial service availability | Permit no capability expansion or alternate-host fallback |
| Recovery announcement | New evidence requiring independent state reacquisition authorization |
| Status-page evidence | Retain source and retrieval time; authority must be defined later |

An outage is evidence, not permission to expand hosts, methods, credentials, request rate,
retries, or recovery. When service returns, prior stream state remains stale until a separately
authorized new lineage and full snapshot are validated.

## 41. OpenAPI, AsyncAPI, schema, and changelog revalidation

Every future capability review must coordinate current evidence for:

- The REST reference and OpenAPI specification.
- The WebSocket reference and AsyncAPI specification.
- Authentication, request signing, API-key scopes, and provider-enforcement evidence.
- Demo and production environments, recommended and legacy hosts, and credential separation.
- Exact endpoint classes, methods, parameters, filters, statuses, errors, and redirects.
- Exact channel names, subscription parameters, acknowledgements, snapshots, deltas, sequences,
  timestamps, and errors.
- Lifecycle, determination, dispute, amendment, finalization, and settlement semantics.
- Historical cutoff, current/historical routing, pagination, completeness, and retention.
- Rate limits, account limits, endpoint costs, `429` behavior, outages, and recovery guidance.
- The API changelog and any migration or deprecation window.
- SDK regeneration behavior, without installing or generating an SDK.
- The current Developer Agreement reference and separately authorized legal/compliance review.

Each evidence set records retrieval time, page title, source identity, displayed version/date,
digest when lawfully retained, and review disposition. A removed, renamed, deprecated, ambiguous,
conflicting, undocumented, or breaking field, endpoint, method, parameter, channel, timestamp,
authentication rule, scope, lifecycle state, sequence rule, or price rule suspends the affected
capability.

Stage 6E authorizes no OpenAPI or AsyncAPI download, generated client, SDK, schema artifact,
fixture, dependency, or runtime conformance test.

## 42. Logging, redaction, and observability

Safe future observer logs may contain only purpose-limited metadata:

- Observation, acquisition, session, subscription, snapshot, and pagination-chain IDs.
- Capability class, environment, approved hostname class, endpoint class, method, or channel.
- Local request-start, response-completion, receipt, and duration values.
- Sequence and cursor lineage in an approved safe representation.
- Evidence, schema, normalization, configuration, payload-digest, and normalized-digest
  references.
- Disposition, controlled rejection reason, manual-review reason, and incident ID.
- Safe rate metadata when its retention is authorized.

Logs, traces, metrics, errors, screenshots, records, fixtures, chat, and Git exclude private
keys, signatures, authorization headers, cookies, raw credentials, unnecessary key IDs, account
identity, payment data, personal data, raw sensitive payloads, and secrets embedded in URLs or
errors.

Redaction occurs before serialization and export. A redaction failure, unknown field, logging
sink failure, or inability to persist a required immutable rejection stops the affected
capability. Observability does not justify retaining raw responses.

## 43. Secret ownership, rotation, revocation, and incident response

No secret exists under this plan. Any future authenticated observer requires:

| Control | Requirement |
|---|---|
| Secret store | Observer-only, managed, service-specific, environment-specific |
| Environment | Demo and production credentials are distinct |
| Executor separation | Executor credentials and stores are separate and inaccessible |
| Ownership | Named operational owner and separate approving owner |
| Issuance | Dated account/provider evidence, exact scope, exact purpose |
| Scope | Minimum read-only capability with provider-enforcement proof |
| Expiration | Explicit expiry or review deadline |
| Injection | Process-local, short-lived where supported, never through ALARIUM core |
| Rotation | Tested issue/activate/revoke sequence with overlap rules |
| Revocation | Immediate provider-side and secret-store revocation path |
| Logging | Redacted by construction |
| Compromise response | Stop service, isolate process, revoke, preserve safe evidence |
| Containment | Block credentials, network, derived state, and downstream use |
| Review | Incident scope, root cause, affected records, corrective controls |
| Reauthorization | Explicit HQ approval after evidence and rotation |

A suspected exposure stops the affected service immediately. There is no fallback to another
observer key, a production key, a demo key, or an executor credential. Signing material never
enters observations, proposals, ALARIUM core, source records, tests, or Git.

## 44. Observer fail-closed conditions

| Condition | Required disposition | Forbidden fallback |
|---|---|---|
| Repository checkpoint mismatch | Stop preparation or operation | Repair, reset, or continue |
| Unauthorized path or implementation | Stop and return to HQ | Broaden allowlist |
| Official-document conflict | Mark `UNVERIFIED` | Choose convenient page |
| Unknown authentication | Block surface | Try public or signed variants |
| Unknown read-scope enforcement | Block authenticated read | Use broader key |
| Overbroad credential | Stop and revoke/contain under approved process | Accept excess scope |
| Credential sharing | Security incident; stop affected services | Continue one service |
| Wrong environment | Reject and stop | Switch host or credential |
| Unexpected host | Reject before connection | Follow DNS/redirect alternative |
| Unexpected path/method/parameter/channel | Reject | Expand dynamically |
| Redirect | Do not follow | Retry target directly |
| Schema conflict | Reject complete acquisition | Parse permissively |
| Contract/rules change | Append version; invalidate dependents | Reuse old digest |
| Identity conflict | Preserve conflict for manual review | Guess canonical identity |
| Unsupported lifecycle | Reject downstream use | Map to nearest state |
| Provisional/disputed market | Observe only if separately allowed; block proposal/execution | Treat as active/final |
| Missing truthful `observed_at` | Reject quote/proposal use | Relabel `received_at` |
| Stale or start-invalid observation | Block downstream use | Extend freshness or timing window |
| Missing initial snapshot | No stream state | Build from deltas |
| Duplicate application | Reject transition and review | Apply twice |
| Sequence gap | Invalidate dependent state | Continue or reorder |
| Malformed delta | Invalidate affected state | Partially apply |
| Invalid order book | Emit no executable quote/proposal | Infer or substitute depth |
| Cutoff ambiguity | Block current and historical reconstruction | Pick a tier |
| Pagination ambiguity | Reject chain | Continue unbounded |
| Tier ambiguity/mixing | Reject combined state | Merge silently |
| Account-data overcollection | Stop, contain, review | Retain unexpected data |
| Rate ambiguity | Stop before attempt | Estimate budget |
| Retry/reconnect/recovery ambiguity | No action | Automatic retry or recovery |
| Logging/redaction failure | Stop capability | Log raw or omit evidence |
| Secret exposure | Stop service and revoke under approved plan | Rotate later while continuing |
| Observation-ledger unavailability | Stop acquisition | Buffer unrecorded accepted state |
| Inability to record rejection | Stop capability | Drop failure evidence |

Failing closed authorizes no alternate host, endpoint, method, credential, schema, source,
timestamp, inferred value, hidden retry, substitute acquisition, or authority expansion.

## 45. Future observer authorization gates

The observer-relevant subset retains ADR-0012's gate numbers. The compliance gate is ADR gate
21; it is not renumbered to 14. ADR gate 14 remains the separate executor-threat-model gate.

| ADR gate | Observer gate | State | Evidence required | Responsible reviewer class | Fail-closed consequence |
|---:|---|---|---|---|---|
| 1 | Public REST observer implementation | **OPEN** | Exact public surfaces, lawful use, schema, timestamps, limits, retention, threat model, and implementation allowlist | HQ architecture, security, compliance, engineering | No public REST code or request |
| 2 | Observer service/repository creation | **OPEN** | Ownership, service boundary, repository, deployment model, threat model, and changed-path scope | HQ architecture and security | No service, process, or repository |
| 3 | Observer network and hostname allowlist | **OPEN** | Exact environment hosts, DNS/TLS/redirect policy, egress, and isolation | HQ security and infrastructure | No network access |
| 4 | Observer endpoint and method allowlist | **OPEN** | Exact methods, paths, parameters, filters, pagination, cadence, errors, and bounds | HQ architecture, security, data | No endpoint call |
| 5 | REST order-book authentication resolution | **OPEN** | Reconciled current official evidence for authentication, signing, scope, and rate | HQ security and data | REST order book remains `UNVERIFIED` |
| 6 | Authenticated REST observer | **OPEN** | Restricted credential, signed-read allowlist, secret controls, legal review, and runtime proof | HQ security, compliance, architecture | No signed REST read |
| 7 | Authenticated WebSocket observer | **OPEN** | Credential, handshake, hosts, channels, subscriptions, limits, retention, and runtime evidence | HQ security, architecture, data | No WebSocket connection |
| 8 | Stream sequence and reconnect policy | **OPEN** | Snapshot/delta semantics, sequence tests, finite reconnect/recovery budgets, stale-state rules | HQ data, architecture, reliability | No stream state or recovery |
| 9 | Read-only credential enforcement evidence | **OPEN** | Provider/account-specific proof of sufficiently restricted enforcement across exact surfaces | HQ security and compliance | No authenticated observer capability |
| 10 | Account-sensitive read authorization | **OPEN** | Necessity, fields, account scope, retention, privacy, access, redaction, incident controls | HQ security, compliance, risk, privacy | No account-sensitive read |
| 11 | Observer normalization implementation | **OPEN** | Approved envelope, mapping, timestamps, digests, dispositions, rejection codes, tests | HQ data and engineering | No normalization code |
| 12 | Raw-response acquisition and retention policy | **OPEN** | Rights, purpose, access, encryption, duration, backup, deletion, disclosure, termination | HQ compliance, security, data governance | No raw response acquisition or retention |
| 13 | Observer deployment | **OPEN** | Applicable gates 2–12, hardening, monitoring, incident runbook, rollback | HQ operations, security, architecture | No deployment |
| 21 | Compliance and Developer Agreement review | **OPEN** | Current terms, intended workflow, jurisdiction, eligibility, automation, data, storage, redistribution, recordkeeping | Authorized legal/compliance reviewer and HQ | No account access, observer deployment, or execution |

All remaining ADR-0012 gates are also **OPEN**: 14 executor threat model; 15 executor credential
and secret-store design; 16 demo executor implementation; 17 exact mutation path and method
allowlist; 18 idempotency implementation; 19 immutable execution-ledger implementation; 20
manual-approval implementation; 22 production executor implementation; 23 restricted production
authorization; and 24 live or real-money authorization. Closing one gate closes no other gate.

## 46. Observer-to-executor handoff boundary

The observer never sends a mutation command, raw venue request, approval, credential, signature,
or instruction to trade. It may later expose immutable observation references or normalized
state to one separately authorized executor ingress.

Before any mutation, the future executor independently revalidates:

- Venue, environment, market, event, and canonical contract identity.
- Current contract/rules digest and absence of a material change.
- Supported nonprovisional and nondisputed lifecycle state.
- Current executable price and displayed depth from an executor-approved source.
- Freshness, accepted `observed_at`, receipt time, and scheduled-start eligibility.
- Snapshot completeness, sequence continuity, gap state, and derivation validity.
- Observer/executor credential separation and exact executor endpoint/method authority.
- Proposal integrity, expiration, external approval, risk limits, kill switch, idempotency, and
  immutable execution-ledger availability as required by ADR-0012.

The executor may reject any observer reference. Observer availability cannot bypass an executor
veto, and absence of observer state cannot trigger a broader executor read or mutation.

## 47. Consequences

A narrow observer reduces credential exposure, prevents accidental mutation, limits
confused-deputy behavior, and makes provenance, contract versions, timestamps, gaps,
corrections, replay, and grading auditable. It keeps forecasting and recommendations in ALARIUM
core and mutation authority in a separate future executor.

The cost is deliberate operational complexity: a separate process identity, strict
configuration, multiple evidence gates, append-only observation records, conservative timing,
bounded pagination, sequence invalidation, independent secret handling, and later deployment
and incident procedures. Public reads remain limited by legal, storage, schema, timestamp,
rate, and runtime evidence. Ambiguity can delay observation.

Those costs are accepted. The plan preserves existing source contracts, provider roles, NBA
semantics, execution firewall, `PaperExecutor`, paper ledger behavior, and live-disabled
defaults.

## 48. Explicit exclusions

This plan does not create, perform, obtain, accept, validate, implement, enable, or authorize:

- A Kalshi account, subaccount, demo or production access, eligibility, entitlement, terms
  acceptance, Developer Agreement acceptance, or commercial/legal approval.
- An API key, credential, secret, signature, authentication flow, secret store, or
  scope-enforcement finding.
- A REST request, response, redirect, interactive-console action, WebSocket connection,
  subscription, message, account read, or runtime verification.
- A position, order, fill, balance, member settlement, transfer, deposit, withdrawal,
  key-administration, subaccount, or other account operation.
- A raw response, payload, retained example, fixture, schema artifact, OpenAPI/AsyncAPI download,
  SDK, generated client, snapshot, delta, or account history.
- An HTTP client, WebSocket library, parser, dependency, provider module, adapter, network rule,
  hostname allowlist, retry, reconnect, replay, backfill, or recovery.
- An observer service, sibling repository, process identity, deployment, storage path,
  database, persistence layer, normalized-observation implementation, or test.
- An executor service, threat-model acceptance, credential, request, order create/cancel/amend/
  decrease/batch operation, transfer, idempotency, manual approval, or execution ledger.
- A source-contract change, persistence/database change, model change, strategy change,
  matching implementation, reconciliation implementation, or canonical-identity change.
- A change to `OrderRequest`, `PaperExecutor`, `PaperTradingPipeline`, execution firewall,
  risk limits, configuration defaults, source roles, or frozen NBA semantics.
- Sportradar, The Odds API, or SportsDataIO contact or preflight-manifest execution.
- Simulation-engine work, ticket-optimization implementation, paper-execution expansion,
  restricted deployment, live behavior, or real-money behavior.

No public technical description is treated as permission to access, automate, store, reuse,
redistribute, derive, or trade.

## 49. Current conclusion

This proposed plan is documentation and authorization design only. No observer capability is
implemented or authorized. No Kalshi account, terms acceptance, credential, secret, REST
request, response, WebSocket connection, subscription, account read, payload, fixture,
dependency, observer, executor, module, adapter, order, or runtime behavior exists because of
Stage 6E.

Public REST candidates remain unimplemented. Single-market REST order-book authentication
remains blocking `UNVERIFIED`. Authenticated REST, authenticated streams, and account-sensitive
reads remain blocked. Every mutation remains prohibited. All 24 ADR-0012 future authorization
gates remain **OPEN**.

Sportradar remains the unauthorized conditional authoritative event and outcome source. The Odds
API remains the unauthorized conditional Price Source A. SportsDataIO remains the unauthorized
conditional independent Price Source B. All three exact 24-slot provider manifests remain
completely unexecuted.

ALARIUM remains paper-only. The current `PaperExecutor` remains an in-core deterministic
simulator, not a Kalshi executor. `ALARIUM_LIVE_ENABLED=false`. Separate explicit HQ
authorization is required for every future public observer, service, network, endpoint,
authenticated read, stream, account-sensitive read, normalization, retention, deployment,
executor, compliance, restricted-production, live, or real-money phase.
