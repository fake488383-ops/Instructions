"""Command-line entry point for Intelligent Engine workflow preparation."""
from __future__ import annotations

import argparse
import json

from workflow import prepare_workflow


def main() -> int:
    parser = argparse.ArgumentParser(description="Intelligent Engine task and readiness entry point")
    parser.add_argument("prompt", help="Development task or Follow AGENTS.md readiness request")
    args = parser.parse_args()

    result = prepare_workflow(args.prompt)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
