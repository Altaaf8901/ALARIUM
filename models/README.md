# Model artifacts

Binary model artifacts are not committed to this repository. Each promoted model must have:

- A content-addressed artifact identifier.
- A model card.
- Training and calibration cutoffs.
- Feature and code versions.
- Holdout metrics and coverage curves.
- A rollback target.

The model registry, not a local filename, is the source of truth.
