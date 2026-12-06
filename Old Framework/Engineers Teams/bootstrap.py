"""Stable one-command entry point for first-run framework bootstrap."""
from pathlib import Path
import sys
RUNTIME = Path(__file__).resolve().parent / "runtime"
sys.path.insert(0, str(RUNTIME))
from bootstrap import main
if __name__ == "__main__":
    raise SystemExit(main())
