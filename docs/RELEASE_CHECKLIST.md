# Release checklist

## Version and scope

- [ ] Version matches `pyproject.toml`, `src/alarium/__init__.py`, and `CHANGELOG.md`.
- [ ] Release scope and migration impact are documented.
- [ ] Any new model has a completed model card.
- [ ] Any execution-boundary change has an ADR and threat model.

## Quality

- [ ] `make verify` passes on Python 3.12.
- [ ] Coverage remains at or above the configured floor.
- [ ] Wheel and source distribution build successfully.
- [ ] Packaged fail-safe configuration loads outside the repository.
- [ ] Docker image builds and `/health` responds.

## Safety and data

- [ ] Checked-in configurations keep live execution disabled.
- [ ] No credentials, account data, proprietary payloads, or generated model binaries are present.
- [ ] Database and API changes preserve append-only audit semantics.
- [ ] Rejection-code changes are backward-compatible or explicitly migrated.
- [ ] Venue/compliance approvals remain valid for any affected scope.

## Publication

- [ ] Release artifacts receive SHA-256 checksums.
- [ ] Git tag is signed where supported.
- [ ] Rollback version is documented.
- [ ] Post-release monitoring owner is assigned.
