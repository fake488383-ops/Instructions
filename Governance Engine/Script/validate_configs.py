"""Validate Governance Engine JSON configuration and schemas using Python stdlib."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def main() -> int:
    files = sorted(ROOT.rglob("*.json"))
    errors = []
    for path in files:
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"PASS: {len(files)} JSON files parsed successfully.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
