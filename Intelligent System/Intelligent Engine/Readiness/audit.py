"""Evidence-based local readiness checks for the Intelligent System.

This module deliberately separates repository checks from live IDE/MCP checks.
A local PASS must never be presented as proof that an IDE agent is connected.
"""
from __future__ import annotations

import importlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ENGINE_ROOT = Path(__file__).resolve().parents[1]
SYSTEM_ROOT = ENGINE_ROOT.parent
REPOSITORY_ROOT = SYSTEM_ROOT.parent

REQUIRED_ENGINE_FILES = (
    "__init__.py",
    "engine.py",
    "models.py",
    "Core/intake.py",
    "Core/policy.py",
    "Coordination/workflow.py",
    "Execution/dispatcher.py",
    "Execution/gateway.py",
    "Verification/evidence.py",
    "QualityAssurance/lifecycle.py",
    "Monitoring/status.py",
    "Recovery/strategy.py",
    "Governance/guard.py",
    "Knowledge/store.py",
    "Improvement/proposals.py",
    "Readiness/__init__.py",
    "Readiness/audit.py",
)
REQUIRED_CONFIG_FILES = (
    "Configuration/engine.json",
    "Configuration/governance.json",
)

REQUIRED_ENGINEER_FILES = (
    "README.md",
    "instruction.md",
    "permissions.json",
    "capabilities.json",
    "configuration.json",
    "engine.py",
    "execution.py",
    "decision_engine.py",
    "verification.py",
    "reporter.py",
    "autonomy_runtime.py",
    "tests/test_engine.py",
)


def _check(name: str, passed: bool, details: str) -> dict[str, str]:
    return {"name": name, "status": "PASS" if passed else "FAIL", "details": details}


def run_readiness_audit(
    system_root: str | Path | None = None,
    *,
    run_tests: bool = True,
    test_timeout_seconds: int = 180,
) -> dict[str, Any]:
    """Audit repository-level readiness without starting development work.

    Live MCP client connectivity, real Engineer activation, desktop UI behavior,
    and host-specific gateway execution are intentionally reported separately.
    """
    root = Path(system_root).resolve() if system_root else SYSTEM_ROOT
    engine_root = root / "Intelligent Engine"
    repository_root = root.parent
    checks: list[dict[str, str]] = []

    missing = [name for name in REQUIRED_ENGINE_FILES if not (engine_root / name).is_file()]
    checks.append(_check(
        "engine_structure",
        not missing,
        "All required Engine files exist." if not missing else "Missing: " + ", ".join(missing),
    ))

    try:
        models = importlib.import_module("Intelligent System.Intelligent Engine.models")
        roles = tuple(models.ENGINEER_ROLES)
        expected_qa = ("QA Automation Engineer", "QA Testing Engineer")
        role_ok = len(roles) == 25 and roles[:2] == ("Architecture Engineer", "UI-UX Engineer") and roles[-2:] == expected_qa
        checks.append(_check(
            "canonical_engineer_sequence",
            role_ok,
            "Exactly 25 roles; Architecture and UI-UX are first, both QA roles are last."
            if role_ok else f"Unexpected role count/order: count={len(roles)}, last={roles[-2:]}",
        ))
    except Exception as exc:
        roles = ()
        checks.append(_check("canonical_engineer_sequence", False, f"{type(exc).__name__}: {exc}"))

    tool_manager_root = root / "Tool Manager"
    central_tool_files = ("__init__.py", "tool_manager.py", "registry.json", "README.md")
    missing_tool_files = [name for name in central_tool_files if not (tool_manager_root / name).is_file()]
    local_tool_managers = sorted((root / "Engineer Team").glob("*/tool_manager.py"))
    checks.append(_check(
        "central_tool_manager",
        not missing_tool_files and not local_tool_managers,
        "Central Tool Manager exists and Engineer-local duplicate managers are absent."
        if not missing_tool_files and not local_tool_managers
        else "Missing central files: " + ", ".join(missing_tool_files)
        + "; Engineer-local managers: " + ", ".join(str(p.relative_to(root)) for p in local_tool_managers),
    ))

    team_root = root / "Engineer Team"
    missing_profiles = [role for role in roles if not (team_root / role / "README.md").is_file()]
    checks.append(_check(
        "engineer_profiles",
        bool(roles) and not missing_profiles,
        "All 25 Engineer instruction files exist."
        if roles and not missing_profiles else "Missing profiles: " + ", ".join(missing_profiles),
    ))

    # Validate every Engineer profile, not just the presence of its README.
    profile_errors = []
    for role in roles:
        profile_root = team_root / role
        missing_files = [
            relative for relative in REQUIRED_ENGINEER_FILES
            if not (profile_root / relative).is_file()
        ]
        if missing_files:
            profile_errors.append(
                f"{role}: missing " + ", ".join(missing_files)
            )
            continue

        try:
            permissions = json.loads(
                (profile_root / "permissions.json").read_text(encoding="utf-8")
            )
            capabilities = json.loads(
                (profile_root / "capabilities.json").read_text(encoding="utf-8")
            )
            configuration = json.loads(
                (profile_root / "configuration.json").read_text(encoding="utf-8")
            )
            for label, data in (
                ("permissions.json", permissions),
                ("capabilities.json", capabilities),
                ("configuration.json", configuration),
            ):
                if data.get("role") != role:
                    profile_errors.append(
                        f"{role}/{label}: role identity does not match its folder"
                    )
            for label, data in (
                ("permissions.json", permissions),
                ("capabilities.json", capabilities),
            ):
                if not isinstance(data.get("domain"), str) or not data["domain"].strip():
                    profile_errors.append(f"{role}/{label}: domain is missing")
            if configuration.get("enabled") is not True:
                profile_errors.append(f"{role}/configuration.json: Engineer is not enabled")
            if permissions.get("autonomy") != "FULL_DOMAIN_AUTONOMY":
                profile_errors.append(f"{role}/permissions.json: expected full domain autonomy")
            for key in ("allow", "approval_required", "deny"):
                if not isinstance(permissions.get(key), list):
                    profile_errors.append(f"{role}/permissions.json: {key} must be a list")
            enforcement = permissions.get("enforcement", {})
            if not isinstance(enforcement, dict) or enforcement.get("required") is not True:
                profile_errors.append(f"{role}/permissions.json: runtime enforcement must be required")
            for relative in ("README.md", "instruction.md"):
                if not (profile_root / relative).read_text(encoding="utf-8").strip():
                    profile_errors.append(f"{role}/{relative}: file is empty")
        except Exception as exc:
            profile_errors.append(
                f"{role}: {type(exc).__name__}: {exc}"
            )

    checks.append(_check(
        "engineer_profile_integrity",
        not profile_errors,
        "All 25 Engineer profiles contain the required runtime, test, instruction, "
        "and valid role-matched configuration files."
        if not profile_errors else "; ".join(profile_errors),
    ))

    config_errors = []
    for relative_path in REQUIRED_CONFIG_FILES:
        path = engine_root / relative_path
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            config_errors.append(f"{relative_path}: {type(exc).__name__}: {exc}")
    checks.append(_check(
        "configuration",
        not config_errors,
        "Engine and governance JSON configuration are valid."
        if not config_errors else "; ".join(config_errors),
    ))

    try:
        package = importlib.import_module("Intelligent System.Intelligent Engine")
        engine_ok = callable(getattr(package, "IntelligentEngine", None))
        engine_detail = "IntelligentEngine package import succeeded." if engine_ok else "IntelligentEngine export is missing."
    except Exception as exc:
        engine_ok = False
        engine_detail = f"{type(exc).__name__}: {exc}"
    checks.append(_check("engine_import", engine_ok, engine_detail))

    mcp_server = root / "MCP Server" / "server.py"
    checks.append(_check(
        "mcp_server_entrypoint",
        mcp_server.is_file(),
        "MCP Server entry point exists." if mcp_server.is_file() else f"Missing: {mcp_server}",
    ))

    workflow = repository_root / ".github" / "workflows" / "intelligent-engine-tests.yml"
    checks.append(_check(
        "github_actions_workflow",
        workflow.is_file(),
        "GitHub Actions unit-test workflow exists." if workflow.is_file() else "GitHub Actions workflow is missing.",
    ))

    if run_tests:
        tests_dir = engine_root / "Tests"
        try:
            completed = subprocess.run(
                [sys.executable, "-m", "unittest", "discover", "-s", str(tests_dir), "-v"],
                cwd=repository_root,
                capture_output=True,
                text=True,
                timeout=test_timeout_seconds,
                check=False,
            )
            output = (completed.stdout + "\n" + completed.stderr).strip()
            checks.append(_check(
                "python_unit_tests",
                completed.returncode == 0,
                output[-12000:] if output else f"Exit code: {completed.returncode}",
            ))
        except subprocess.TimeoutExpired:
            checks.append(_check("python_unit_tests", False, f"Test suite exceeded {test_timeout_seconds} seconds."))
        except Exception as exc:
            checks.append(_check("python_unit_tests", False, f"{type(exc).__name__}: {exc}"))
    else:
        checks.append({"name": "python_unit_tests", "status": "NOT_RUN", "details": "Unit tests were not requested."})

    failed = [item["name"] for item in checks if item["status"] == "FAIL"]
    local_status = "PASS" if not failed else "FAIL"
    return {
        "audit_version": 1,
        "scope": "repository_and_local_engine",
        "status": local_status,
        "development_started": False,
        "checks": checks,
        "failed_checks": failed,
        "external_verification": {
            "ide_agent_to_mcp_connection": "NOT_VERIFIED_BY_LOCAL_AUDIT",
            "live_gateway_binding": "NOT_VERIFIED_BY_LOCAL_AUDIT",
            "live_activation_of_25_engineers": "NOT_VERIFIED_BY_LOCAL_AUDIT",
            "desktop_or_application_runtime": "NOT_VERIFIED_BY_LOCAL_AUDIT",
        },
        "development_ready": False,
        "next_step": (
            "Complete live IDE/MCP, gateway, and Engineer activation checks before "
            "the development-readiness gate can pass."
        ),
    }
