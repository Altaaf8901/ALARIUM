# Product specification

## Mission

ALARIUM identifies and manages probabilistic market decisions while rejecting opportunities
that do not survive conservative uncertainty, cost, freshness, liquidity, and portfolio checks.

## Primary users

- Researcher validating calibrated market models.
- Risk operator reviewing proposed positions and exposure.
- Engineer maintaining point-in-time data and execution controls.
- Auditor reconstructing forecasts, decisions, orders, and settlements.

## Core outputs

- `NO_BET`: rejected with stable, machine-readable reasons.
- `BET`: a directional paper proposal with approved stake.
- `ARBITRAGE`: a complete-set proposal whose net implied probability is below one after costs.
- `HEDGE`: reserved for explicit portfolio-risk reduction.

## Success measures

The platform is judged by calibration, log loss, Brier score, accuracy-versus-coverage,
post-entry price movement, net return after modeled costs, drawdown, rejection integrity,
and full decision reproducibility. Raw win rate is not the primary metric.

## Explicit non-goals for v0.1

- Live venue integration.
- Autonomous account creation or circumvention of venue controls.
- A single universal forecasting model.
- Martingale, loss chasing, leverage, or opaque parlay generation.
- Claims of guaranteed or near-guaranteed returns.
