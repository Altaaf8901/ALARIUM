#!/usr/bin/env python3
import json

from alarium.config import load_settings
from alarium.demo import run_demo


def main() -> None:
    result = run_demo(load_settings("configs/paper.yaml"))
    print(
        json.dumps(
            {
                "decision": result.decision.model_dump(mode="json"),
                "order": result.order.model_dump(mode="json") if result.order else None,
                "receipt": result.receipt.model_dump(mode="json") if result.receipt else None,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
