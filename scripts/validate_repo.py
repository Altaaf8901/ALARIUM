#!/usr/bin/env python3
from pathlib import Path

REQUIRED = {
    "README.md",
    "LICENSE",
    "pyproject.toml",
    "MANIFEST.in",
    "START_HERE.md",
    "configs/base.yaml",
    "configs/paper.yaml",
    "docs/ARCHITECTURE.md",
    "docs/RISK_POLICY.md",
    "docs/VALIDATION_PROTOCOL.md",
    "docs/COMPLIANCE_GATE.md",
    "docs/MODEL_CARD_TEMPLATE.md",
    "src/alarium/core/models.py",
    "src/alarium/execution/firewall.py",
    "tests/integration/test_paper_pipeline.py",
}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    missing = sorted(path for path in REQUIRED if not (root / path).exists())
    if missing:
        raise SystemExit(f"missing required repository files: {', '.join(missing)}")

    forbidden_live_markers = [
        "ALARIUM_LIVE_ENABLED=true",
        "live_enabled: true",
    ]
    checked = [root / ".env.example", *sorted((root / "configs").glob("*.yaml"))]
    violations: list[str] = []
    for path in checked:
        text = path.read_text(encoding="utf-8")
        for marker in forbidden_live_markers:
            if marker in text:
                violations.append(f"{path.relative_to(root)} contains {marker!r}")
    if violations:
        raise SystemExit("unsafe checked-in live configuration:\n" + "\n".join(violations))

    project_defaults = (root / "configs" / "base.yaml").read_text(encoding="utf-8")
    packaged_defaults = (root / "src" / "alarium" / "defaults" / "base.yaml").read_text(
        encoding="utf-8"
    )
    if project_defaults != packaged_defaults:
        raise SystemExit("configs/base.yaml and packaged defaults/base.yaml have diverged")

    print("repository structure and paper-only defaults validated")


if __name__ == "__main__":
    main()
