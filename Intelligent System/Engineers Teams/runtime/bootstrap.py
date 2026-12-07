"""Local framework bootstrap; MCP client connectivity is verified by the active Agent."""
from __future__ import annotations
import argparse, json, platform, subprocess, sys, time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from capability_registry import validate_registry
from role_index import build_role_index
from project_technology_detector import detect_project
from self_heal import repair_framework_state


def _run_tests(root: Path) -> dict[str, Any]:
    test_dirs = [
        root / "tests",
        root / "QA Testing Engineer" / "tests",
        root.parent / "Governance Engine" / "tests",
        root.parent / "Intelligence Engine" / "tests",
        root.parent / "Execution Engine" / "tests",
        root.parent / "Testing Engine" / "tests",
        root.parent / "Memory & Knowledge Engine" / "tests",
        root.parent / "Agent Adapters" / "tests",
        root.parent / "MCP Server" / "tests",
    ]
    reports = []
    quality_runner = root / "QA Automation Engineer" / "scripts" / "test_runner.py"
    if quality_runner.is_file():
        proc = subprocess.run(
            [sys.executable, str(quality_runner)], cwd=str(root),
            capture_output=True, text=True, timeout=300,
        )
        reports.append({
            "directory": "QA Automation Engineer/scripts/test_runner.py",
            "returncode": proc.returncode,
            "passed": proc.returncode == 0,
            "output": (proc.stdout + proc.stderr)[-12000:],
        })
    for test_dir in (p for p in test_dirs if p.is_dir()):
        proc = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", str(test_dir), "-p", "test_*.py"],
            cwd=str(root), capture_output=True, text=True, timeout=300,
        )
        try:
            relative = str(test_dir.relative_to(root))
        except ValueError:
            relative = str(test_dir.relative_to(root.parent))
        reports.append({
            "directory": relative, "returncode": proc.returncode,
            "passed": proc.returncode == 0,
            "output": (proc.stdout + proc.stderr)[-12000:],
        })
    return {
        "status": "PASS" if reports and all(item["passed"] for item in reports) else "FAIL",
        "suites": reports, "suite_count": len(reports),
    }


def run_bootstrap(project_root: str | Path) -> dict[str, Any]:
    project = Path(project_root).expanduser().resolve()
    if not project.is_dir():
        raise ValueError(f"Project root does not exist: {project}")

    runtime_dir = HERE / ".runtime"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    started = time.time()
    checks = []
    manifest = json.loads((HERE / "FRAMEWORK_PACKAGE_MANIFEST.json").read_text(encoding="utf-8"))
    expected = int(manifest.get("canonical_engineer_count", 14))

    registry = validate_registry(HERE, expected)
    checks.append({
        "name": "canonical_engineer_registry",
        "status": "PASS" if registry["passed"] else "FAIL",
        "details": registry,
    })

    required_paths = [HERE / name for name in manifest.get("shared_required_files", [])]
    required_paths += [HERE.parent / name for name in manifest.get("required_sibling_files", [])]
    required_paths += [project / name for name in manifest.get("required_root_files", [])]
    missing = [str(path) for path in required_paths if not path.is_file()]
    checks.append({
        "name": "required_framework_files",
        "status": "PASS" if not missing else "FAIL",
        "details": {"checked": len(required_paths), "missing": missing},
    })

    if registry["passed"]:
        index = build_role_index(HERE, cache_path=runtime_dir / "role_index.json", expected_count=expected)
        checks.append({
            "name": "role_index", "status": "PASS",
            "details": {"count": index["engineer_count"], "cache": index["cache_status"]},
        })
    else:
        checks.append({"name": "role_index", "status": "BLOCKED", "details": "Registry must pass first."})

    try:
        tech = detect_project(project)
        checks.append({
            "name": "project_discovery", "status": "PASS",
            "details": {
                "platform": tech["platform"], "files_scanned": tech["files_scanned"],
                "scan_truncated": tech["scan_truncated"],
                "technologies": tech["detected_technologies"],
            },
        })
    except Exception as exc:
        checks.append({"name": "project_discovery", "status": "FAIL", "details": f"{type(exc).__name__}: {exc}"})

    tests = _run_tests(HERE)
    checks.append({"name": "framework_unit_tests", "status": tests["status"], "details": tests})

    if registry["passed"]:
        try:
            repairs = repair_framework_state(HERE, runtime_dir)
        except Exception as exc:
            repairs = {
                "status": "FAIL", "repairs": [],
                "error": f"{type(exc).__name__}: {exc}",
                "safety": "Repair failed; no project source or user data was intentionally modified.",
            }
    else:
        repairs = {"status": "BLOCKED", "repairs": [], "safety": "Skipped because the canonical registry is invalid."}
    checks.append({"name": "safe_self_repair", "status": repairs["status"], "details": repairs})

    ready = all(item["status"] == "PASS" for item in checks)
    report = {
        "schema_version": 2,
        "framework": "14 Specialist Engineers + shared MCP Server",
        "status": "READY" if ready else "BLOCKED",
        "readiness_scope": "LOCAL_FRAMEWORK_ONLY",
        "mcp_client_connection": "NOT VERIFIED — active Agent must call framework_status and list_engineers",
        "native_subagent_support": "HOST_DEPENDENT — use native host tools when available; never simulate sessions",
        "engineer_count": registry.get("engineer_folders", 0),
        "checks": checks,
        "duration_seconds": round(time.time() - started, 3),
        "python": sys.version,
        "platform": platform.platform(),
        "project_root": str(project),
        "limitations": [
            "Local READY does not prove the host MCP client is connected.",
            "MCP provides framework tools and task coordination; it is not a universal subagent-dispatch API.",
            "The active Agent performs implementation, builds, tests and runtime checks.",
        ],
    }
    (runtime_dir / "latest_readiness_report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    state_file = runtime_dir / "bootstrap_state.json"
    if ready:
        state_file.write_text(json.dumps({
            "status": "LOCAL_READY",
            "verified_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }, indent=2) + "\n", encoding="utf-8")
    elif state_file.exists():
        state_file.unlink()
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", default=".")
    args = parser.parse_args()
    try:
        report = run_bootstrap(args.project_root)
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error": f"{type(exc).__name__}: {exc}"}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "READY" else 2


if __name__ == "__main__":
    raise SystemExit(main())
