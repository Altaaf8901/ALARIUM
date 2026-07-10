#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

rm -rf build dist .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov
find . -type d -name __pycache__ -prune -exec rm -rf {} +
find src -maxdepth 1 -type d -name '*.egg-info' -prune -exec rm -rf {} +

python scripts/validate_repo.py
ruff check .
mypy src tests
pytest
python -m build

python - <<'PY'
from hashlib import sha256
from pathlib import Path

for artifact in sorted(Path("dist").iterdir()):
    if artifact.is_file():
        digest = sha256(artifact.read_bytes()).hexdigest()
        print(f"{digest}  {artifact}")
PY
