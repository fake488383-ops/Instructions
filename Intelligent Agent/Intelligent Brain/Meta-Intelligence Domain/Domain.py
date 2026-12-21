"""Entry point for the Meta-Intelligence Domain."""
from __future__ import annotations

import json
import sys
from pathlib import Path

BRAIN_ROOT = Path(__file__).resolve().parent.parent
RUNTIME = BRAIN_ROOT / "Runtime"
if str(RUNTIME) not in sys.path:
    sys.path.insert(0, str(RUNTIME))

from MetaIntelligenceDomain import MetaIntelligenceDomain


def get_domain_status() -> dict:
    return MetaIntelligenceDomain().status()


if __name__ == "__main__":
    print(json.dumps(get_domain_status(), ensure_ascii=False, indent=2))
