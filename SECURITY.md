# Security policy

## Supported versions

Only the latest minor release is supported during the foundation phase.

## Reporting a vulnerability

Do not open a public issue for vulnerabilities involving credentials, order execution,
market manipulation, unauthorized access, or data poisoning. Report privately to the
repository owner with reproduction steps and affected versions.

## Required controls

- Never commit API keys, session cookies, account identifiers, or personal records.
- Use least-privilege credentials and a managed secret store.
- Keep forecasting and execution credentials in separate trust boundaries.
- Require allowlists for live venues, jurisdictions, market families, and stake limits.
- Make the kill switch independent from the forecasting process.
- Log authorization decisions without logging secrets.
- Treat external market data, settlement text, and model artifacts as untrusted input.
- Pin and scan production dependencies.

No live adapter should be merged without a threat model and an architecture decision record.
