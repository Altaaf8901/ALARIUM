# Contributing

## Development workflow

1. Create a focused branch.
2. Add or update tests before changing behavior.
3. Run `make verify`.
4. Record material architectural choices in `docs/adr/`.
5. Keep commits small and explain behavior changes in the pull request.

## Definition of done

A change is complete only when:

- Public interfaces are typed and documented.
- Point-in-time semantics remain intact.
- New rejection paths emit stable reason codes.
- Money calculations use `Decimal`, not binary floating point.
- Tests cover positive, rejection, and boundary cases.
- Configuration changes preserve paper-only defaults.
- No secret or private account data is present.

## Model changes

A model change requires a model card describing its target, training cutoff, features,
calibration method, validation windows, known failure modes, and promotion criteria.
Backtest return alone is not sufficient evidence.
