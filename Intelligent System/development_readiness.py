"""Development-readiness checks for the Intelligent System MCP bootstrap."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


SYSTEM_ROOT = Path(__file__).resolve().parent


def initialize_development(project_directory: str) -> dict:
    """Check framework prerequisites and the target project's AGENTS.md.

    This function is called through MCP. A successful invocation proves that
    an MCP client reached this server, but does not identify the client vendor.
    It deliberately does not run project tests, builds, UI automation or edits.
    """
    if not isinstance(project_directory, str) or not project_directory.strip():
        raise ValueError("project_directory must be a non-empty absolute path")

    requested_path = Path(project_directory).expanduser()
    if not requested_path.is_absolute():
        return {
            "status": "BLOCKED",
            "reason": "An absolute project root path is required.",
            "project_directory": str(requested_path),
        }

    project_root = requested_path.resolve()
    checks: dict[str, dict] = {}

    checks["project_root"] = {
        "status": "PASS" if project_root.is_dir() else "FAIL",
        "path": str(project_root),
    }

    agents_file = project_root / "AGENTS.md"
    agents_ok = agents_file.is_file()
    if agents_ok:
        try:
            agents_ok = bool(agents_file.read_text(encoding="utf-8").strip())
        except (OSError, UnicodeError):
            agents_ok = False
    checks["project_agents_md"] = {
        "status": "PASS" if agents_ok else "FAIL",
        "path": str(agents_file),
        "detail": "Root AGENTS.md exists and is readable." if agents_ok
        else "Root AGENTS.md is missing, empty or unreadable.",
    }

    required_files = {
        "framework_readme": SYSTEM_ROOT / "README.md",
        "mcp_server": SYSTEM_ROOT / "MCP Server" / "server.py",
        "tool_manager": SYSTEM_ROOT / "Tool Manager" / "tool_manager.py",
        "specialist_planner": SYSTEM_ROOT / "role_planner.py",
        "readiness_module": SYSTEM_ROOT / "development_readiness.py",
    }
    for name, path in required_files.items():
        checks[name] = {"status": "PASS" if path.is_file() else "FAIL", "path": str(path)}

    python_ok = sys.version_info >= (3, 10)
    checks["python_runtime"] = {
        "status": "PASS" if python_ok else "FAIL",
        "version": sys.version.split()[0],
        "required": "3.10+",
    }

    try:
        mcp_available = importlib.util.find_spec("mcp") is not None
    except (ImportError, ValueError):
        mcp_available = False
    checks["mcp_sdk"] = {
        "status": "PASS" if mcp_available else "FAIL",
        "detail": "MCP SDK is importable in the server environment."
        if mcp_available else "MCP SDK is not installed in this Python environment.",
    }

    # This response itself was delivered through an MCP tool invocation.
    checks["mcp_client_invocation"] = {
        "status": "PASS",
        "detail": "An MCP client successfully invoked initialize_development; client identity is not exposed.",
    }

    critical = [
        "project_root", "project_agents_md", "framework_readme", "mcp_server",
        "tool_manager", "specialist_planner", "readiness_module",
        "python_runtime", "mcp_sdk", "mcp_client_invocation",
    ]
    ready = all(checks[name]["status"] == "PASS" for name in critical)

    return {
        "status": "READY_FOR_DEVELOPMENT" if ready else "BLOCKED",
        "project_directory": str(project_root),
        "checks": checks,
        "governance": {
            "status": "PASS" if ready else "BLOCKED",
            "mode": "AGENTS.md and evidence-based readiness gate",
            "rule": "Do not report development-ready while any critical prerequisite is FAIL.",
        },
        "specialist_planning": {
            "status": "READY_FOR_TASK_SELECTION" if ready else "BLOCKED",
            "mode": "Task-scoped responsibilities selected for each real development request.",
            "dispatch": "The host AI Agent executes the selected responsibilities; MCP does not spawn provider-native subagents.",
        },
        "scope": {
            "project_tests": "NOT RUN — outside framework initialization",
            "project_build": "NOT RUN — outside framework initialization",
            "source_edits": "NOT RUN — performed by the connected AI Agent during a user task",
            "ui_automation": "NOT RUN — performed by the connected AI Agent when required",
        },
        "next_agent_actions": [
            "Read the project's root AGENTS.md and Intelligent System README.",
            "Inspect the existing project structure and technology stack without changing files.",
            "For a user development task, select only relevant task-scoped specialist responsibilities.",
            "Begin development only after the project analysis and required permissions are clear.",
        ] if ready else [
            "Resolve every failed prerequisite above, then call initialize_development again.",
        ],
        "limitations": [
            "MCP invocation proves a client connection, not the identity of Cline or another provider.",
            "The host AI Agent must obey AGENTS.md and perform project inspection using its own tools.",
            "This initialization does not claim that a task has been implemented or that project tests/builds passed.",
        ],
    }
