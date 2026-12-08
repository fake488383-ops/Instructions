"""Evidence-based automatic framework self-audit and development readiness gate."""
from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SYSTEM_ROOT = Path(__file__).resolve().parents[1]
CORE_ROOT = Path(__file__).resolve().parent
TEST_ROOT = SYSTEM_ROOT / "QA Automation Engineer"
for import_root in (CORE_ROOT, SYSTEM_ROOT / "Adapters", SYSTEM_ROOT / "Governance", SYSTEM_ROOT / "Tool Manager"):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))


def _check(status: str, **details) -> dict:
    return {"status": status, **details}


def run_framework_self_audit() -> dict:
    """Run framework-only health checks and tests; never test or modify the target app."""
    checks: dict[str, dict] = {}
    checks["python_runtime"] = _check("PASS" if sys.version_info >= (3, 10) else "FAIL",
        version=sys.version.split()[0], required="3.10+")
    try:
        mcp_available = importlib.util.find_spec("mcp") is not None
    except (ImportError, ValueError):
        mcp_available = False
    checks["mcp_sdk"] = _check("PASS" if mcp_available else "FAIL",
        detail="MCP SDK importable in this server interpreter." if mcp_available else "MCP SDK missing from the configured server interpreter.")

    required_files = {
        "framework_readme": SYSTEM_ROOT / "README.md",
        "mcp_server": SYSTEM_ROOT / "MCP Server" / "server.py",
        "tool_manager": SYSTEM_ROOT / "Tool Manager" / "tool_manager.py",
        "specialist_planner": CORE_ROOT / "role_planner.py",
        "agent_runtime": CORE_ROOT / "agent_runtime.py",
        "orchestrator": CORE_ROOT / "orchestrator.py",
        "adapter_manager": SYSTEM_ROOT / "Adapters" / "adapter_manager.py",
        "governance_engine": SYSTEM_ROOT / "Governance" / "governance.py",
        "readiness_module": CORE_ROOT / "development_readiness.py",
        "framework_tests": TEST_ROOT / "test_mcp_server.py",
        "runtime_tests": TEST_ROOT / "test_agent_runtime.py",
    }
    for name, path in required_files.items():
        checks[name] = _check("PASS" if path.is_file() else "FAIL", path=str(path))

    try:
        SYSTEM_ROOT.mkdir(parents=True, exist_ok=True)
        fd, probe_name = tempfile.mkstemp(prefix=".readiness-probe-", dir=SYSTEM_ROOT)
        os.close(fd)
        Path(probe_name).unlink()
        checks["framework_write_access"] = _check("PASS", detail="Temporary write/delete probe succeeded.")
    except OSError as exc:
        checks["framework_write_access"] = _check("FAIL", detail=str(exc))

    try:
        import intelligent_system as core
        core_health = core.health()
        checks["core_health"] = _check("PASS" if isinstance(core_health, dict) and core_health.get("status") == "PASS" else "FAIL", result=core_health)
    except Exception as exc:
        checks["core_health"] = _check("FAIL", error=f"{type(exc).__name__}: {exc}")

    try:
        import tool_manager
        manager_health = tool_manager.tool_health_report()
        checks["tool_manager_health"] = _check("PASS" if manager_health.get("status") == "PASS" else "FAIL", result=manager_health)
        checks["tool_catalog"] = _check("PASS" if bool(tool_manager.CATALOG) and len(tool_manager.CATALOG) <= tool_manager.MAX_TOOLS else "FAIL",
            catalog_count=len(tool_manager.CATALOG), catalog_limit=tool_manager.MAX_TOOLS)
    except Exception as exc:
        checks["tool_manager_health"] = _check("FAIL", error=f"{type(exc).__name__}: {exc}")
        checks["tool_catalog"] = _check("FAIL", error="Tool Manager could not be inspected.")

    try:
        command = [sys.executable, "-m", "unittest", "discover", "-s", str(TEST_ROOT), "-p", "test_*.py", "-v"]
        # Keep this synchronous MCP startup check below common host tool-call timeouts.
        # A timed-out test must return actionable evidence instead of holding the MCP
        # request open for the old 180-second limit.
        # File-backed output avoids coupling the test runner to the MCP stdio
        # pipes. Some Windows/host combinations can stall when a child process
        # inherits or fills captured pipes, even though the same suite runs
        # normally in an interactive terminal.
        with tempfile.TemporaryDirectory(prefix="framework-self-tests-") as log_dir:
            stdout_path = Path(log_dir) / "stdout.log"
            stderr_path = Path(log_dir) / "stderr.log"
            with stdout_path.open("w", encoding="utf-8") as stdout_file, stderr_path.open(
                    "w", encoding="utf-8") as stderr_file:
                process = subprocess.Popen(command, cwd=str(SYSTEM_ROOT), stdin=subprocess.DEVNULL,
                                           stdout=stdout_file, stderr=stderr_file, text=True, shell=False)
                timed_out = False
                try:
                    return_code = process.wait(timeout=35)
                except subprocess.TimeoutExpired:
                    timed_out = True
                    process.kill()
                    process.wait(timeout=5)
            stdout = stdout_path.read_text(encoding="utf-8", errors="replace")
            stderr = stderr_path.read_text(encoding="utf-8", errors="replace")
        if timed_out:
            checks["framework_self_tests"] = _check("FAIL", command=command, timeout_seconds=35,
                detail="Framework backend test suite exceeded the 35-second startup budget. The child process was terminated; file-backed logs were retained in this result.",
                stdout=stdout[-12000:], stderr=stderr[-12000:])
        else:
            checks["framework_self_tests"] = _check("PASS" if return_code == 0 else "FAIL",
                command=command, exit_code=return_code, stdout=stdout[-12000:], stderr=stderr[-12000:])
    except OSError as exc:
        checks["framework_self_tests"] = _check("FAIL", detail=str(exc))

    env_file = SYSTEM_ROOT / ".env"
    checks["environment_file"] = _check("OPTIONAL_NOT_REQUIRED", exists=env_file.is_file(),
        detail="No mandatory secrets are currently defined. Host-specific paths belong in local MCP config; never commit secrets.")
    checks["host_permissions"] = _check("HOST_VERIFICATION_REQUIRED",
        detail="The host AI Agent must safely verify its own project read/write and terminal/command permissions. MCP server cannot inspect or grant host permissions.")
    checks["host_skills"] = _check("HOST_MANAGED_NOT_VERIFIED",
        detail="Skill discovery/installation is controlled by each CLI agent; no universal skills-install API is exposed by standard MCP.")
    checks["native_toolchains"] = _check("HOST_MANAGED_NOT_VERIFIED",
        detail="CMake, Ninja, MSVC, Qt, Node.js and browser automation must be verified by the host agent when required by the detected project.")

    blocking = ["python_runtime", "mcp_sdk", "framework_readme", "mcp_server", "tool_manager",
        "specialist_planner", "adapter_manager", "governance_engine", "readiness_module",
        "framework_tests", "runtime_tests", "agent_runtime", "orchestrator",
        "framework_write_access", "core_health", "tool_manager_health",
        "tool_catalog", "framework_self_tests"]
    failures = [name for name in blocking if checks.get(name, {}).get("status") != "PASS"]
    return {"status": "PASS" if not failures else "FAIL", "checks": checks, "blocking_failures": failures,
        "scope": "Framework-only self-audit. Target project tests, builds, EXE launches and UI automation are not run."}


def initialize_development(project_directory: str) -> dict:
    """Single MCP startup gate: verify live invocation, framework health and project root."""
    if not isinstance(project_directory, str) or not project_directory.strip():
        raise ValueError("project_directory must be a non-empty absolute path")
    requested_path = Path(project_directory).expanduser()
    if not requested_path.is_absolute():
        return {"status": "BLOCKED", "reason": "An absolute project root path is required.", "project_directory": str(requested_path)}
    project_root = requested_path.resolve()
    checks: dict[str, dict] = {"project_root": _check("PASS" if project_root.is_dir() else "FAIL", path=str(project_root))}
    agents_file = project_root / "AGENTS.md"
    try:
        agents_ok = agents_file.is_file() and bool(agents_file.read_text(encoding="utf-8").strip())
    except (OSError, UnicodeError):
        agents_ok = False
    checks["project_agents_md"] = _check("PASS" if agents_ok else "FAIL", path=str(agents_file),
        detail="Root AGENTS.md exists and is readable." if agents_ok else "Root AGENTS.md is missing, empty or unreadable.")
    checks["mcp_client_invocation"] = _check("PASS", detail="An MCP client successfully invoked initialize_development; client identity is not exposed.")
    framework_audit = run_framework_self_audit()
    checks["framework_self_audit"] = _check(framework_audit["status"], blocking_failures=framework_audit["blocking_failures"],
        detail="Full framework self-audit is included below.")
    critical_pass = all(checks[name]["status"] == "PASS" for name in
        ("project_root", "project_agents_md", "mcp_client_invocation", "framework_self_audit"))
    return {"status": "READY_FOR_DEVELOPMENT" if critical_pass else "BLOCKED", "project_directory": str(project_root),
        "checks": checks, "framework_self_audit": framework_audit,
        "governance": {"status": "PASS" if critical_pass else "BLOCKED",
            "rule": "Any failed critical framework or project-root check blocks readiness; host-only capabilities remain explicit until verified."},
        "host_agent_required_verifications": [
            "Confirm project root read access and safely probe write access without changing existing project files.",
            "Confirm terminal/command execution permission using a harmless version command.",
            "Report host identity, MCP server name, discovered tool count and initialize_development invocation result.",
            "Check only project-required native toolchains and existing skills; do not install arbitrary software or bypass approval prompts.",
            "Report any denied permission, unavailable tool or approval requirement as BLOCKED or NOT VERIFIED."],
        "scope": {"framework_self_tests": "RUN automatically by framework self-audit",
            "project_tests": "NOT RUN — only during a real development task",
            "project_builds_and_exe_launches": "NOT RUN — only during a real development task",
            "project_source_edits": "NOT RUN — only during a real development task",
            "ui_automation": "NOT RUN — only during a real development task"},
        "limitations": [
            "A successful MCP invocation proves a live client-server call, not provider identity or every host permission.",
            "Standard MCP does not automatically configure every CLI host; each CLI requires a one-time local server entry.",
            "The host AI Agent must follow AGENTS.md and perform host-specific permission/tool checks with its own capabilities.",
            "No permission prompt can be bypassed and no host-specific skill installer is assumed."],
        "next_agent_actions": [
            "Read root AGENTS.md and Intelligent System/README.md.",
            "Run every host_agent_required_verifications item automatically, then call MCP tool bootstrap_agent_session with actual connection_evidence and capability_evidence; if REPAIR_REQUIRED, enter the mandatory autonomous diagnose-repair-affected-test-full-regression-rebootstrap loop. Do not stop or generate a final report for locally actionable failures; do not ask for another prompt. Stop only for a proven external approval, credential, permission, host-capability, transport or provider-quota blocker.",
            "For each real task, submit the task and host-reviewed specialist plan, then start_agent_runtime and follow next_runtime_action/report_runtime_action until governance finalization.",
            "Inspect the actual target project and technology stack without running project QA or builds.",
            "Wait for a real development request; then create the task plan, use relevant specialists, implement and test."]
        if critical_pass else ["Resolve the reported blocking failures and invoke initialize_development again."]}
