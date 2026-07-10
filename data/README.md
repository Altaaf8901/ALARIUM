# Local data zones

This directory follows a point-in-time data discipline:

- `raw/`: immutable payloads exactly as received.
- `interim/`: normalized but not model-ready records.
- `processed/`: point-in-time feature matrices and evaluation datasets.
- `external/`: licensed or public reference datasets with provenance metadata.
- `fixtures/`: tiny synthetic examples safe to commit.

Real payloads are intentionally ignored by Git. Every production record must retain both
`observed_at` and `received_at`; overwriting historical prices is prohibited.
