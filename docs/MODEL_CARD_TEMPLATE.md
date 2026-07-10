# Model card: `<domain>/<market-family>/<model-name>`

## Identity

- Model version:
- Feature version:
- Artifact digest:
- Owner:
- Status: research / paper / shadow / restricted
- Training cutoff:
- Calibration cutoff:
- Created at:

## Intended use

Describe the exact domain, market family, decision horizon, supported venues, and prohibited
uses. A model approved for one market family is not approved for another.

## Target and baseline

- Target definition:
- Settlement definition:
- Market baseline:
- Prediction horizon:
- Unit of observation:

## Data

- Sources and licenses:
- Point-in-time fields:
- Inclusion/exclusion rules:
- Missing-data policy:
- Leakage review:
- Known corrections or survivorship risks:

## Method

- Algorithm:
- Market anchoring method:
- Calibration method:
- Probability interval method:
- Hyperparameter-selection procedure:

## Validation

Report each metric overall and by material segment:

- Log loss and Brier score.
- Calibration intercept and slope.
- Reliability table/diagram.
- Accuracy-versus-coverage curve.
- Lower-bound edge versus realized return.
- Closing-price or post-entry markout.
- Turnover, fees, slippage, and rejected-fill assumptions.
- Maximum drawdown and event-cluster bootstrap interval.

## Failure modes

List known regime changes, sparse segments, lineup/news latency, ambiguous contracts, source
outages, correlated exposures, and conditions that require automatic abstention.

## Promotion gates

- [ ] Data lineage audit passed.
- [ ] Locked holdout passed.
- [ ] Calibration thresholds passed.
- [ ] Paper execution sample completed.
- [ ] Risk and capacity analysis passed.
- [ ] Compliance gate passed.
- [ ] Rollback artifact identified.

## Monitoring and rollback

Define live/paper monitoring thresholds, alert recipients, kill conditions, and the exact prior
artifact/configuration used for rollback.
