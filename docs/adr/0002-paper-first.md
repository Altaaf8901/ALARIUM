# ADR-0002: Paper execution is the only shipped mode

- **Status:** Accepted
- **Date:** 2026-07-10

## Context

Forecast quality, calibration, data integrity, and operational behavior must be established
before capital is exposed.

## Decision

Ship a deterministic paper executor and no live connector. Keep `live_enabled: false` in every
checked-in configuration.

## Consequences

The repository can test the complete decision lifecycle without storing account credentials or
creating the false impression that a backtest is deployment-ready.
