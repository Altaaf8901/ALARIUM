# ADR-0003: Use the market as the forecasting prior

- **Status:** Accepted
- **Date:** 2026-07-10

## Context

Liquid market prices aggregate information and provide a strong baseline. Predicting outcomes
from scratch can produce unstable and overconfident probabilities.

## Decision

Represent model evidence as a log-odds adjustment to a de-vigged market probability. Calibrate
the resulting probabilities on a separate, point-in-time validation set.

## Consequences

Models focus on residual mispricing, naturally shrink toward consensus, and are compared against
a demanding baseline.
