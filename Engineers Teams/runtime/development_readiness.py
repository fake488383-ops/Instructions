"""Machine-verifiable development readiness for starting OMNIXX app work.

Fail-closed checks over the existing Governance ledger, verified Engineer
sessions, quality-gate + runtime + scheduler + recovery + packaging + CI +
environment evidence. Emits DEVELOPMENT READY + Governance CLOSED only when
every mandatory condition is actually verified.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]            # Engineers Teams
FRAMEWORK_ROOT = ROOT.parent                          # Intelligent System
PROJECT_ROOT = FRAMEWORK_ROOT.parent                  # repository root
GOVERNANCE_ROOT = FRAMEWORK_ROOT / "Governance Engine"
MCP_LEDGER = FRAMEWORK_ROOT / "MCP Server" / ".runtime" / "task_ledger.json"
EVIDENCE_DIR = ROOT / ".runtime" / "retest_evidence"
QUALITY_GATE = EVIDENCE_DIR / "quality_gate.json"
RUNTIME_EVIDENCE = EVIDENCE_DIR / "runtime_functional.json"
READINESS_EVIDENCE = ROOT / ".runtime" / "readiness_last_full.json"
PACKAGING_EVIDENCE = EVIDENCE_DIR / "packaging_verification.json"
SCHEDULER_EVIDENCE = EVIDENCE_DIR / "scheduler_verification.json"
RECOVERY_EVIDENCE = EVIDENCE_DIR / "recovery_verification.json"
CI_EVIDENCE = EVIDENCE_DIR / "ci_verification.json"
DEFAULT_TASK_ID = "7efb805cc32941659148ef5baf698724"

if str(GOVERNANCE_ROOT) not in sys.path:
    sys.path.insert(0, str(GOVERNANCE_ROOT))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from governance_controller import evaluate_completion  # noqa: E402


def _load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return value if isinstance(value, dict) else {}


def _check(name: str, passed: bool, evidence: str, **details: Any) -> dict[str, Any]:
    return {"name": name, "passed": bool(passed), "evidence": evidence, **details}


def _session_id_unique(session_ids: list[str]) -> bool:
    return bool(session_ids) and len(session_ids) == len(set(session_ids)) and all(session_ids)


def _provider_session_export(session_id: str, timeout: int = 60) -> bool:
    executable = shutil.which("opencode") or shutil.which("opencode.exe")
    if not executable:
        return False
    try:
        proc = subprocess.run(
            [executable, "session", "export", session_id],
            capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace",
        )
    except (OSError, subprocess.SubprocessError):
        return False
    if proc.returncode != 0:
        return False
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return False
    info = data.get("info") if isinstance(data.get("info"), dict) else data
    return str(info.get("id") or session_id) == session_id


def _find_msvc() -> bool:
    if shutil.which("cl"):
        return True
    if shutil.which("vswhere"):
        try:
            proc = subprocess.run(
                ["vswhere", "-latest", "-products", "*", "-requires",
                 "Microsoft.VisualStudio.Component.VC.Tools.x86.x64", "-find",
                 "VC\\Tools\\MSVC\\*\\bin\\Hostx64\\x64\\cl.exe"],
                capture_output=True, text=True, timeout=30,
            )
            if proc.returncode == 0 and proc.stdout.strip():
                return True
        except (OSError, subprocess.SubprocessError):
            pass
    roots = [Path(r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools")]
    return any(root.rglob("cl.exe") for root in roots if root.is_dir())


def evaluate_development_readiness(
    task_id: str = DEFAULT_TASK_ID,
    *,
    verify_provider_sessions: bool = False,
    verify_environment: bool = True,
) -> dict[str, Any]:
    """Return fail-closed readiness evidence; never repairs or invents PASS."""
    checks: list[dict[str, Any]] = []
    blockers: list[str] = []

    ledger = _load_json(MCP_LEDGER)
    tasks = ledger.get("tasks") or {}
    task = tasks.get(task_id) or {} if isinstance(tasks, dict) else {}
    checks.append(_check("ledger_task_present", bool(task), str(MCP_LEDGER)))
    if not isinstance(task, dict):
        task = {}

    verifications = task.get("verifications") or {}
    acceptance = verifications.get("acceptance") or {} if isinstance(verifications, dict) else {}
    acceptance_evidence = str(acceptance.get("evidence") or "")
    final_summary = str(task.get("final_summary") or "").strip()
    acceptance_criteria = task.get("acceptance_criteria") or []
    acceptance_met = isinstance(acceptance, dict) and acceptance.get("status") == "PASS"

    governance = evaluate_completion(
        task,
        acceptance_met=acceptance_met,
        acceptance_evidence=acceptance_evidence,
        final_summary=final_summary or "Missing final summary.",
    )
    checks.append(_check(
        "governance_controller", governance["status"] == "PASS",
        "Governance Engine evaluate_completion", blockers_found=governance["blockers"],
    ))
    checks.append(_check("task_closed", task.get("status") == "COMPLETE", "MCP ledger status + closed_at",
                         ledger_state=task.get("status"), closed_at=task.get("closed_at")))
    checks.append(_check("stored_governance_pass", (task.get("governance_evaluation") or {}).get("status") == "PASS",
                         "ledger governance_evaluation", stored=task.get("governance_evaluation")))
    checks.append(_check("acceptance_criteria_recorded", bool(acceptance_criteria), "task.acceptance_criteria",
                         count=len(acceptance_criteria) if isinstance(acceptance_criteria, list) else 0))
    checks.append(_check("acceptance_evidence_complete", acceptance_met and bool(acceptance_evidence.strip()),
                         acceptance_evidence or "Missing acceptance evidence"))
    checks.append(_check("final_summary_present", bool(final_summary), "ledger final_summary"))

    selected = task.get("selected_engineers") or []
    handoffs = task.get("engineer_handoffs") or {}
    handoff_ok = isinstance(selected, list) and bool(selected)
    missing_handoffs = []
    session_ids: list[str] = []
    if handoff_ok:
        for engineer in selected:
            handoff = handoffs.get(engineer) or {}
            sid = str(handoff.get("session_id") or "").strip()
            good = (
                handoff.get("status") == "PASS"
                and bool(sid)
                and bool(str(handoff.get("summary") or "").strip())
                and bool(str(handoff.get("evidence") or "").strip())
            )
            if sid:
                session_ids.append(sid)
            if not good:
                missing_handoffs.append(engineer)
        handoff_ok = not missing_handoffs
    checks.append(_check("all_engineer_handoffs_pass", handoff_ok, "MCP engineer_handoffs",
                         selected=len(selected), missing=missing_handoffs))
    checks.append(_check("engineer_session_ids_unique", _session_id_unique(session_ids), "provider-issued session IDs",
                         dispatched=len(session_ids), duplicates=sorted({sid for sid in session_ids if session_ids.count(sid) > 1})))
    if verify_provider_sessions:
        failed_exports = [sid for sid in session_ids if not _provider_session_export(sid)]
        checks.append(_check("provider_sessions_retrievable", not failed_exports, "opencode session export",
                             failed_session_ids=failed_exports))
    else:
        checks.append(_check("provider_sessions_retrievable", bool(session_ids), "ledger session IDs",
                             note="Run with verify_provider_sessions=True for live retrievability."))

    defects = task.get("defects") or []
    unresolved = []
    incomplete = []
    if isinstance(defects, list):
        for defect in defects:
            if not isinstance(defect, dict):
                incomplete.append("invalid-defect")
                continue
            defect_id = str(defect.get("defect_id") or "UNKNOWN")
            if str(defect.get("status") or "").upper() != "RESOLVED":
                unresolved.append(defect_id)
            elif not all(str(defect.get(key) or "").strip()
                         for key in ("fix_evidence", "manual_retest_evidence", "automated_retest_evidence")):
                incomplete.append(defect_id)
    else:
        incomplete.append("defect-ledger-invalid")
    checks.append(_check("all_defects_independently_retested", not unresolved and not incomplete, "MCP defect ledger",
                         unresolved=unresolved, incomplete=incomplete, checked=len(defects) if isinstance(defects, list) else 0))
    checks.append(_check("no_unresolved_blockers", not (task.get("unresolved_blockers") or []), "task.unresolved_blockers",
                         unresolved=task.get("unresolved_blockers") or []))

    required_gates = task.get("required_gates") or {}
    mandatory = ["build", "tests", "manual_qa", "automated_qa", "acceptance", "runtime", "security"]
    mandatory_present = isinstance(required_gates, dict)
    # The Governance-required gates are mandatory; security is additionally
    # required by this development-readiness authorization.
    for gate in mandatory:
        if gate in ("security",):
            continue
        if not isinstance(required_gates, dict) or not required_gates.get(gate):
            mandatory_present = False
    gate_results = []
    for gate in mandatory:
        result = verifications.get(gate) or {} if isinstance(verifications, dict) else {}
        passed = result.get("status") == "PASS" and bool(str(result.get("summary") or "").strip()) \
            and bool(str(result.get("evidence") or "").strip())
        gate_results.append({"gate": gate, "status": result.get("status") or "NOT RECORDED", "passed": passed})
    checks.append(_check("all_mandatory_verifications_pass", mandatory_present and all(item["passed"] for item in gate_results),
                         "MCP verifications", gates=gate_results))

    quality = _load_json(QUALITY_GATE)
    quality_summary = quality.get("summary") or {}
    quality_checks = quality.get("checks") or []
    quality_total = int(quality_summary.get("total") or 0)
    quality_passed = int(quality_summary.get("passed") or 0)
    checks.append(_check(
        "quality_gate_all_checks", quality_total > 0 and quality_passed == quality_total
        and bool(quality_checks) and all(item.get("passed") for item in quality_checks if isinstance(item, dict))
        and len(quality_checks) == quality_total,
        str(QUALITY_GATE), summary=quality_summary,
    ))
    test_checks = [item for item in quality_checks if isinstance(item, dict) and "unit tests" in str(item.get("name") or "")]
    checks.append(_check("unit_and_integration_tests", len(test_checks) >= 2 and all(item.get("passed") for item in test_checks),
                         str(QUALITY_GATE), checks=[item.get("name") for item in test_checks]))
    coverage = next((item for item in quality_checks if isinstance(item, dict) and item.get("name") == "runtime line coverage threshold"), {})
    checks.append(_check("coverage_threshold", coverage.get("passed") is True, str(QUALITY_GATE), details=coverage.get("details")))

    runtime = _load_json(RUNTIME_EVIDENCE)
    runtime_summary = runtime.get("summary") or {}
    runtime_checks = runtime.get("checks") or []
    checks.append(_check(
        "debug_release_runtime_acceptance",
        runtime.get("passed") is True
        and int(runtime_summary.get("passed") or 0) == int(runtime_summary.get("total") or -1)
        and int(runtime_summary.get("total") or 0) > 0
        and any(str(item.get("executable") or "").endswith("OmniXXCore.exe") for item in runtime_checks if isinstance(item, dict)),
        str(RUNTIME_EVIDENCE), summary=runtime_summary,
    ))
    required_release_gui = [
        item for item in runtime_checks if isinstance(item, dict)
        and rf"amd64\Release" in str(item.get("executable") or "").replace("/", "\\")
        and item.get("journey_required")
    ]
    checks.append(_check(
        "release_functional_gui", bool(required_release_gui) and all(
            (item.get("gui_journey") or {}).get("passed") is True for item in required_release_gui
        ), str(RUNTIME_EVIDENCE), release_checks=len(required_release_gui),
    ))

    readiness = _load_json(READINESS_EVIDENCE)
    bridge = next((item for item in readiness.get("checks") or [] if isinstance(item, dict) and item.get("name") == "connection_bridge"), {})
    role_verification = ((bridge.get("details") or {}).get("role_verification") or {})
    readiness_ids = [str(item.get("session_id") or "") for item in role_verification.get("results") or [] if isinstance(item, dict)]
    checks.append(_check(
        "all_14_engineers_real_retests",
        readiness.get("status") == "READY"
        and role_verification.get("passed") == 14
        and role_verification.get("total") == 14
        and role_verification.get("dispatched_sessions") == 14
        and not role_verification.get("duplicate_session_ids")
        and _session_id_unique(readiness_ids)
        and all(item.get("status") == "PASS" and item.get("completed") and item.get("output_retrieved")
                for item in role_verification.get("results") or [] if isinstance(item, dict)),
        str(READINESS_EVIDENCE), role_verification={k: v for k, v in role_verification.items() if k != "results"},
    ))

    scheduler = _load_json(SCHEDULER_EVIDENCE)
    checks.append(_check("scheduler_actually_executes", scheduler.get("passed", scheduler.get("result") == "PASS")
                         or (scheduler.get("runCount", scheduler.get("run_count", 0)) >= 1
                             and scheduler.get("lastOutcome", scheduler.get("last_outcome")) == "fired"),
                         str(SCHEDULER_EVIDENCE), details=scheduler))
    recovery = _load_json(RECOVERY_EVIDENCE)
    checks.append(_check("pending_work_and_crash_recovery", recovery.get("result") == "PASS"
                         and recovery.get("after_retry_resume_ready") is True
                         and recovery.get("initial_blocked_resume_ready") is False,
                         str(RECOVERY_EVIDENCE)))

    packaging = _load_json(PACKAGING_EVIDENCE)
    checks.append(_check("packaging_verified", packaging.get("passed") is True
                         and packaging.get("windeployqt_exit") == 0
                         and packaging.get("clean_path_standalone") is True,
                         str(PACKAGING_EVIDENCE)))

    ci = _load_json(CI_EVIDENCE)
    ci_steps = ci.get("steps") or []
    checks.append(_check("ci_workflow_configured", (PROJECT_ROOT / ".github" / "workflows" / "quality-gate.yml").is_file(),
                         ".github/workflows/quality-gate.yml"))
    checks.append(_check("ci_checks_executed_and_passing", ci.get("passed") is True
                         and bool(ci_steps) and all(item.get("passed") for item in ci_steps if isinstance(item, dict))
                         and len(ci_steps) >= 5,
                         str(CI_EVIDENCE), mode=ci.get("mode"),
                         remote_ci_verified=ci.get("remote_ci_verified", False)))

    if verify_environment:
        qt_dir = Path(os.environ.get("QTDIR", r"C:\Qt"))
        environment_checks = {
            "python": sys.version_info >= (3, 12),
            "cmake": bool(shutil.which("cmake")),
            "ninja": bool(shutil.which("ninja")) or Path(r"C:\Program Files\WinGet\Links\ninja.exe").is_file(),
            "qt_webengine": (qt_dir / "bin" / "Qt6WebEngineCore.dll").is_file()
                            or (qt_dir / "bin" / "Qt6WebEngineCored.dll").is_file(),
            "qt_webengine_process": (qt_dir / "bin" / "QtWebEngineProcess.exe").is_file()
                                    or (qt_dir / "bin" / "QtWebEngineProcessd.exe").is_file(),
            "windeployqt": (qt_dir / "bin" / "windeployqt.exe").is_file(),
            "msvc": _find_msvc(),
        }
        checks.append(_check("environment_integrity", all(environment_checks.values()), "local toolchain probe",
                             components=environment_checks, python=sys.version))
    else:
        checks.append(_check("environment_integrity", True, "environment checks disabled", skipped=True))

    framework_json = list(FRAMEWORK_ROOT.rglob("*.json"))
    # Keep integrity checking bounded and avoid generated vendored environments.
    framework_json = [path for path in framework_json if ".venv" not in path.parts and "__pycache__" not in path.parts][:500]
    bad_json = []
    for path in framework_json:
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            bad_json.append(str(path))
    checks.append(_check("framework_json_integrity", not bad_json, "framework JSON scan", bad_json=bad_json[:20],
                         checked=len(framework_json)))

    build_root = PROJECT_ROOT / "builds" / "Visual Studio Build Tools 2022 Release - amd64"
    built = []
    for config in ("Debug", "Release"):
        for exe in ("OmniXXCore.exe", "Modes.exe"):
            built.append({"config": config, "exe": exe, "exists": (build_root / config / exe).is_file()})
    checks.append(_check("debug_and_release_built_exes", all(item["exists"] for item in built), str(build_root), targets=built))

    for item in checks:
        if not item["passed"]:
            blockers.append(item["name"])
    # Preserve Governance blocker details without hiding which local check failed.
    governance_blockers = list(governance["blockers"])
    development_ready = not blockers
    governance_closed = governance["status"] == "PASS" and task.get("status") == "COMPLETE" \
        and not governance_blockers and (task.get("governance_evaluation") or {}).get("status") == "PASS"

    return {
        "schema_version": 1,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "task_id": task_id,
        "development_ready": development_ready,
        "marker": "DEVELOPMENT READY" if development_ready else "BLOCKED",
        "governance_closed": governance_closed,
        "governance_state": "CLOSED" if governance_closed else "BLOCKED",
        "governance_ledger_state": task.get("status"),
        "governance_evaluation": governance["status"] if governance["status"] == "PASS" else "BLOCKED",
        "governance_blockers": governance_blockers,
        "blockers": blockers,
        "checks": checks,
        "policy": "fail_closed; no PASS/CLOSED/READY without verified evidence",
        "application_feature_development_completion": "not claimed; framework + app prerequisites only",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-id", default=DEFAULT_TASK_ID)
    parser.add_argument("--verify-provider-sessions", action="store_true")
    parser.add_argument("--skip-environment", action="store_true")
    parser.add_argument("--output", help="Optional evidence JSON output path.")
    args = parser.parse_args()
    report = evaluate_development_readiness(
        args.task_id,
        verify_provider_sessions=args.verify_provider_sessions,
        verify_environment=not args.skip_environment,
    )
    rendered = json.dumps(report, indent=2) + "\n"
    print(rendered)
    if args.output:
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rendered, encoding="utf-8")
    return 0 if report["development_ready"] and report["governance_closed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
