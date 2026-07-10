# Operations runbook

## Before each paper session

1. Verify system clock and UTC handling.
2. Confirm the selected configuration profile.
3. Confirm execution mode is `paper`.
4. Validate source freshness and schema error rates.
5. Confirm opening bankroll, daily P&L, and event exposure state.
6. Test the kill switch.

## During operation

Monitor:

- Ingestion lag and stale-quote rejection rate.
- Forecast volume and abstention rate.
- Probability interval width and calibration drift.
- Proposed versus approved stake.
- Exposure by event, venue, domain, and model family.
- Paper fill rate and slippage.
- Duplicate event/contract matches.

## Incident response

Immediately activate the kill switch when:

- Source timestamps regress or become unreliable.
- Contract rules change unexpectedly.
- Duplicate or contradictory settlements occur.
- Exposure calculations disagree across components.
- Execution receipts cannot be reconciled.
- Credentials or private data may be exposed.

Preserve raw inputs, logs, model identifiers, configuration, and audit records. Do not “fix”
historical records in place; append corrections and document the incident.

## End-of-day reconciliation

- Resolve eligible settlements.
- Compare decision, order, fill, and settlement totals.
- Recalculate bankroll from the immutable ledger.
- Produce calibration, coverage, markout, P&L, and drawdown summaries.
- Review every manual override and every unexpected rejection.
