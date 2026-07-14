# ADR-0004: Formally close the V0 paper foundation

- **Status:** Accepted
- **Date:** 2026-07-14

## Context

The V0 roadmap still described PostgreSQL repository persistence as incomplete even though the
repository now contains and validates the persistence and reporting capabilities required for the
paper foundation. A formal milestone boundary is needed before V1 market-family work begins.

## Decision

Close V0 as complete. The closure evidence is the append-only PostgreSQL ledger, immutable
forecast-resolution persistence, read-only calibration reporting, deterministic calibration
metrics and CLI output, and repository hardening that includes full-history Gitleaks scanning,
dependency auditing, safer CI credential handling, loopback-only local PostgreSQL exposure, and
ignored local environment overrides.

The shipped execution boundary remains paper-only. This decision introduces no live execution,
real-money integration, production provider connector, API key, credential, scraping
implementation, or live polling.

## Consequences

V1 market-family selection becomes the current milestone. This closure does not complete any V1
implementation item, authorize provider integration, or relax the paper-mode and live-disabled
defaults.
