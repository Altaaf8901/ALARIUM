# Validation protocol

## Objective

Determine whether a strategy produces calibrated, executable, positive lower-bound value on
unseen data. The protocol is designed to make false discoveries difficult.

## Dataset construction

1. Retain raw payloads exactly as first received.
2. Reconstruct every feature using only records whose `received_at` is at or before the forecast
   cutoff.
3. Preserve historical contract text, cancellation status, limits, and prices.
4. Group observations by event so correlated outcomes do not leak across folds.
5. Keep training, calibration, model-selection, and final-holdout windows separate.

## Evaluation sequence

### 1. Baseline test

Compare against the de-vigged market probability, a domain base-rate model, and a no-change
model where appropriate. A complex model that fails to improve proper scoring rules is rejected.

### 2. Walk-forward test

Train only on the past, move the cutoff forward, and never reshuffle time-series observations.
Record the model, feature, code, and data digests for every fold.

### 3. Calibration test

Measure Brier score, log loss, calibration slope/intercept, and reliability by probability band,
domain segment, venue, and time to event. Fit calibration only on the calibration window.

### 4. Selective-prediction test

Publish accuracy, return, volume, and drawdown at multiple coverage levels. Do not select the
reported confidence threshold using the final holdout.

### 5. Execution replay

Use the quote available at decision time. Apply commission, fees, latency, adverse movement,
displayed size, partial fills, order rejection, voids, and asymmetric settlement rules.

### 6. Portfolio replay

Apply event and factor correlations, hard exposure limits, fractional Kelly, and daily kill
switches in chronological order. Capital unavailable at the time cannot be reused.

### 7. Statistical uncertainty

Use event-clustered bootstrap intervals or an appropriate dependent-data method. Report strategy
variants tested and correct for repeated selection; never report only the best run.

### 8. Locked holdout

Run once after model and threshold selection. A failed holdout returns the strategy to research;
it is not repeatedly tuned against the same period.

## Minimum promotion evidence

Promotion requires positive evidence in forecasting quality, calibration, execution markout,
net economics, and risk behavior. A high raw hit rate or a profitable backtest alone does not
qualify a strategy.
