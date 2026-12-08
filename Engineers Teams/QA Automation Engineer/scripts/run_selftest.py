"""Quick self-test entry point; delegates to the quality gate."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_runner import main

if __name__ == "__main__":
    raise SystemExit(main())
