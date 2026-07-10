# Risk policy

## Authority

The risk engine and execution firewall have unconditional veto power. A model confidence score,
operator preference, or recent winning streak cannot override a hard control.

## Foundation limits

| Control | Default |
|---|---:|
| Kelly multiplier | 0.10 |
| Maximum position / bankroll | 0.25% |
| Maximum event exposure / bankroll | 1.00% |
| Daily loss kill switch | 2.00% |
| Minimum lower-bound net edge | 1.00% |
| Maximum quote age | 30 seconds |
| Maximum forecast age | 5 minutes |
| Maximum forecast uncertainty score | 0.20 |
| Minimum source quality | 0.80 |

## Stake calculation

For net decimal odds `O` and conservative probability `p_low`:

```text
full_kelly = max(0, (p_low × O - 1) / (O - 1))
raw_stake  = bankroll × full_kelly × kelly_multiplier
approved   = min(raw_stake, position cap, remaining event cap, displayed liquidity)
```

The approved stake is rounded down to the currency unit. A value below `min_stake` is rejected.

## Mandatory rejection conditions

- Kill switch active.
- Daily loss limit reached.
- Quote or forecast stale, or event already started.
- Source quality below threshold.
- Forecast uncertainty above threshold.
- Lower-bound net edge below threshold.
- Position/event cap exhausted.
- Missing or inconsistent settlement rules.
- Venue or jurisdiction not allowlisted for a live mode.
- Live execution disabled.

## Prohibited behavior

- Martingale or progressive loss recovery.
- Hidden leverage.
- Treating correlated positions as independent.
- Retrospective alteration of forecasts or decisions.
- Increasing limits solely because of recent realized wins.
