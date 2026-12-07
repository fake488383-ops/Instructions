"""Evidence-producing quality gate for the canonical 14-Engineer framework."""
from __future__ import annotations

import argparse
import json
import platform
import sys
import time
import unittest
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve()
ENGINEER_DIR = HERE.parents[1]
ENGINEERS_ROOT = ENGINEER_DIR.parent
REPO_ROOT = ENGINEERS_ROOT.parent
if str(ENGINEERS_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINEERS_ROOT))

from capability_registry import validate_registry


def _expected_count() -> int:
    manifest_path = ENGINEERS_ROOT / "FRAMEWORK_PACKAGE_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    count = int(manifest.get("canonical_engineer_count", 0))
    if count != 14:
        raise ValueError(f"Manifest must define exactly 14 canonical Engineers; found {count}")
    return count


def discover_framework() -> dict[str, Any]:
    expected = _expected_count()
    roles = sorted(
        path for path in ENGINEERS_ROOT.iterdir()
        if path.is_dir() and (path / "ENGINEER.md").is_file()
    )
    missing_profiles = [path.name for path in roles if not (path / "CAPABILITY_PROFILE.json").is_file()]
    governance_files = [
        ENGINEERS_ROOT / "ENGINEERING_GOVERNANCE.md",
        ENGINEERS_ROOT / "AGENT_INTEGRATION_CONTRACT.md",
        ENGINEERS_ROOT / "CONTINUOUS_ENGINEERING_WORKFLOW.md",
    ]
    missing_governance = [str(path.relative_to(ENGINEERS_ROOT)) for path in governance_files if not path.is_file()]
    return {
        "engineer_count": len(roles),
        "engineers": [path.name for path in roles],
        "missing_charters": [],
        "missing_profiles": missing_profiles,
        "expected_engineer_count": expected,
        "missing_governance_files": missing_governance,
    }



def validate_package_files() -> dict[str, Any]:
    manifest_path = ENGINEERS_ROOT / "FRAMEWORK_PACKAGE_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    missing: list[str] = []
    for name in manifest.get("shared_required_files", []):
        if not (ENGINEERS_ROOT / name).is_file():
            missing.append(f"Engineers Teams/{name}")
    for name in manifest.get("required_sibling_files", []):
        if not (REPO_ROOT / name).is_file():
            missing.append(name)
    for name in manifest.get("required_root_files", []):
        if not (REPO_ROOT.parent / name).is_file():
            missing.append(f"../{name}")
    return {"passed": not missing, "missing": missing}


def validate_framework_json() -> dict[str, Any]:
    ignored = {".git", ".runtime", ".venv", "venv", "node_modules", "__pycache__"}
    checked = 0
    errors: list[str] = []
    for path in REPO_ROOT.rglob("*.json"):
        if any(part in ignored for part in path.parts):
            continue
        checked += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"{path.relative_to(REPO_ROOT)}: {type(exc).__name__}: {exc}")
    return {"passed": not errors, "checked": checked, "errors": errors}


def run_unittest_suite(test_dir: Path) -> dict[str, Any]:
    loader = unittest.TestLoader()
    suite = loader.discover(str(test_dir), pattern="test_*.py", top_level_dir=str(test_dir))
    result = unittest.TestResult()
    started = time.time()
    suite.run(result)
    return {
        "tests_run": result.testsRun,
        "failures": [str(test) + ": " + err[-3000:] for test, err in result.failures],
        "errors": [str(test) + ": " + err[-3000:] for test, err in result.errors],
        "skipped": [str(test) + ": " + reason for test, reason in result.skipped],
        "duration_seconds": round(time.time() - started, 3),
        "passed": result.wasSuccessful(),
    }


def run_gate() -> dict[str, Any]:
    checks: list[dict[str, Any]] = []
    inventory = discover_framework()
    expected = inventory["expected_engineer_count"]
    checks.append({
        "name": "canonical Engineer folders and required files",
        "passed": (
            inventory["engineer_count"] == expected
            and not inventory["missing_charters"]
            and not inventory["missing_profiles"]
        ),
        "details": inventory,
    })
    checks.append({
        "name": "shared engineering governance",
        "passed": not inventory["missing_governance_files"],
        "details": {"missing": inventory["missing_governance_files"]},
    })

    profile_result = validate_registry(ENGINEERS_ROOT, expected_count=expected)
    checks.append({
        "name": "machine-readable capability profiles",
        "passed": profile_result["passed"],
        "details": profile_result,
    })

    package_result = validate_package_files()
    checks.append({
        "name": "manifest required package files",
        "passed": package_result["passed"],
        "details": package_result,
    })

    json_result = validate_framework_json()
    checks.append({
        "name": "framework JSON integrity",
        "passed": json_result["passed"] and json_result["checked"] > 0,
        "details": json_result,
    })

    test_dir = ENGINEER_DIR / "tests"
    if test_dir.is_dir():
        test_result = run_unittest_suite(test_dir)
        checks.append({
            "name": "QA Automation unit tests",
            "passed": test_result["passed"] and test_result["tests_run"] > 0,
            "details": test_result,
        })
    else:
        checks.append({
            "name": "QA Automation unit tests",
            "passed": False,
            "details": {"error": f"Test directory missing: {test_dir}"},
        })

    return {
        "schema_version": 3,
        "runner": "14-engineer-framework-quality-gate",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python": sys.version,
        "platform": platform.platform(),
        "repository": str(REPO_ROOT),
        "checks": checks,
        "passed": all(check["passed"] for check in checks),
        "summary": {
            "passed": sum(bool(check["passed"]) for check in checks),
            "total": len(checks),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Optional JSON report path")
    args = parser.parse_args()
    report = run_gate()
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered + "\n", encoding="utf-8")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
