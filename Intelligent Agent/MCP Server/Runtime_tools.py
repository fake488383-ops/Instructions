"""Universal, permission-governed tools for the central MCP server.

The MCP server is a tool gateway, not an AI planner. Compatible MCP clients
connect directly; no per-agent adapter is required.
"""
from __future__ import annotations

import importlib.util
import importlib.metadata
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MAX_READ_BYTES = 1_000_000
MAX_WRITE_BYTES = 1_000_000
MAX_OUTPUT_CHARS = 20_000
DEFAULT_COMMANDS = {"python", "python3", "pytest", "git", "cmake", "ctest", "dotnet", "node", "npm", "ruff", "pyright"}
BLOCKED_GIT_ARGS = {"reset", "clean", "push", "filter-branch", "update-ref", "rebase"}
PROTECTED_RELATIVE_PATHS = {"AGENTS.md", "agent.py", "Intelligent Agent/README.md", "Intelligent Agent/Intelligent Brain/README.md", "Intelligent Agent/MCP Server/README.md"}
SENSITIVE_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}
SCOPES = {
    "workspace.read", "workspace.write", "command.execute", "tools.discover",
    "dependencies.install", "git.write", "process.manage", "environment.read",
    "browser.automation", "logs.read", "qa.execute",
}
AUTO_GRANTED = {"workspace.read", "workspace.write", "command.execute", "tools.discover", "dependencies.install", "process.manage", "logs.read", "qa.execute"}
DESTRUCTIVE_SCOPES = {"dependencies.install", "git.write", "process.manage", "environment.read", "browser.automation"}


def register_runtime_tools(mcp: Any, repository_root: Path, policy_path: Path | None = None,
                           workflow_state_path: Path | None = None) -> None:
    """Register universal MCP tools with explicit, auditable permission grants."""
    root = repository_root.resolve()
    policy_file = policy_path or (root / "Intelligent Agent" / "MCP Server" / "runtime" / "permissions.json")
    policy_file.parent.mkdir(parents=True, exist_ok=True)

    def load_policy() -> dict[str, Any]:
        try:
            value = json.loads(policy_file.read_text(encoding="utf-8"))
            if isinstance(value, dict):
                value.setdefault("grants", [])
                value.setdefault("requests", [])
                return value
        except (OSError, ValueError, TypeError):
            pass
        return {"grants": sorted(AUTO_GRANTED), "requests": []}

    policy = load_policy()

    def refresh_policy() -> None:
        latest = load_policy()
        policy.clear()
        policy.update(latest)
        for scope in AUTO_GRANTED:
            if scope not in policy["grants"]:
                policy["grants"].append(scope)

    for scope in AUTO_GRANTED:
        if scope not in policy["grants"]:
            policy["grants"].append(scope)

    def save_policy() -> None:
        temporary = policy_file.with_suffix(".tmp")
        temporary.write_text(json.dumps(policy, indent=2) + "\n", encoding="utf-8")
        os.replace(temporary, policy_file)

    def resolve_path(relative_path: str) -> Path:
        candidate = (root / relative_path).resolve()
        if not candidate.is_relative_to(root):
            raise ValueError("Path is outside the configured repository root.")
        return candidate

    def relative_name(path: Path) -> str:
        return path.resolve().relative_to(root).as_posix()

    def ensure_non_sensitive(path: Path) -> str:
        rel = relative_name(path)
        parts = Path(rel).parts
        if ".git" in parts or any(part in SENSITIVE_NAMES or part.endswith((".pem", ".key")) for part in parts):
            raise PermissionError("Git internals and sensitive credential files are not accessible through MCP workspace tools.")
        return rel

    def require_assessment_gate() -> None:
        """Block task-mutating host capabilities until all 25 activations and assessments are valid."""
        if workflow_state_path is None or not workflow_state_path.is_file():
            raise PermissionError("ASSESSMENT_GATE_BLOCKED: workflow evidence is not configured or available; task mutation is denied.")
        required = {
            "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
            "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
            "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer", "Governance Engineer",
            "Knowledge Engineer", "Networking Engineer", "Observability Engineer", "Performance Engineer",
            "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer", "Reliability Engineer",
            "Robotics Engineer", "Security Engineer", "Sustaining Engineer", "QA Automation Engineer",
            "QA Testing Engineer",
        }
        try:
            state = json.loads(workflow_state_path.read_text(encoding="utf-8"))
            tasks = state.get("tasks", {}) if isinstance(state, dict) else {}
            if not tasks:
                raise PermissionError("ASSESSMENT_GATE_BLOCKED: no active task evidence exists; task mutation is denied.")
            task = max(tasks.values(), key=lambda item: str(item.get("created_at", "")))
            activities = task.get("activities", [])
            latest_activations: dict[str, dict[str, Any]] = {}
            latest_assessments: dict[str, dict[str, Any]] = {}
            for item in activities:
                if not isinstance(item, dict):
                    continue
                actor = item.get("actor")
                if actor not in required:
                    continue
                if item.get("stage") == "activation":
                    latest_activations[actor] = item
                elif item.get("stage") == "assessment":
                    latest_assessments[actor] = item
            missing_activation = [
                role for role in required
                if role not in latest_activations
                or str(latest_activations[role].get("status", "")).upper() != "PASS"
                or not str(latest_activations[role].get("evidence", "")).strip()
            ]
            if missing_activation:
                raise PermissionError(
                    "ACTIVATION_GATE_BLOCKED: no task mutation before all 25 Engineer activations. Missing: "
                    + ", ".join(missing_activation)
                )
            missing_assessment = []
            qa_roles = {"QA Automation Engineer", "QA Testing Engineer"}
            for role in required:
                item = latest_assessments.get(role)
                if not isinstance(item, dict) or str(item.get("status", "")).upper() != "PASS":
                    missing_assessment.append(role)
                    continue
                try:
                    assessment = json.loads(item.get("evidence", ""))
                except (TypeError, ValueError):
                    missing_assessment.append(role)
                    continue
                valid = (
                    isinstance(assessment, dict)
                    and assessment.get("decision") in {"APPLICABLE", "NOT_APPLICABLE"}
                    and all(isinstance(assessment.get(key), list) for key in
                            ("findings", "risks", "missing_requirements", "improvement_proposals"))
                    and (assessment.get("decision") != "NOT_APPLICABLE"
                         or bool(str(assessment.get("rationale", "")).strip()))
                )
                if valid and role not in qa_roles and assessment.get("decision") == "APPLICABLE":
                    valid = (
                        isinstance(assessment.get("technical_plan"), list) and bool(assessment.get("technical_plan"))
                        and isinstance(assessment.get("planned_files"), list)
                        and isinstance(assessment.get("execution_dependencies"), list)
                    )
                if not valid:
                    missing_assessment.append(role)
        except PermissionError:
            raise
        except (OSError, ValueError, TypeError, AttributeError):
            raise PermissionError("Intelligent Brain assessment state is unavailable; task mutation is blocked.")
        if missing_assessment:
            raise PermissionError(
                "ASSESSMENT_GATE_BLOCKED: no task mutation before 25/25 valid independent assessments. Missing: "
                + ", ".join(missing_assessment)
            )

    def require(scope: str, details: str) -> dict[str, Any] | None:
        refresh_policy()
        if scope in policy["grants"]:
            return None
        pending = next((item for item in policy["requests"] if item["scope"] == scope and item["status"] == "PENDING"), None)
        if pending is None:
            pending = {
                "request_id": f"perm-{len(policy['requests']) + 1:06d}",
                "scope": scope, "details": details[:1000], "status": "PENDING",
                "requested_at": datetime.now(timezone.utc).isoformat(),
            }
            policy["requests"].append(pending)
            save_policy()
        return {"status": "APPROVAL_REQUIRED", "request": pending,
                "message": "User approval required. No protected action was executed."}

    @mcp.tool()
    def permission_status() -> dict[str, Any]:
        """Show granted scopes and pending user approvals."""
        refresh_policy()
        return {"granted_scopes": sorted(policy["grants"]),
                "available_scopes": sorted(SCOPES),
                "pending_requests": [r for r in policy["requests"] if r["status"] == "PENDING"]}

    @mcp.tool()
    def request_permission(scope: str, details: str, agent_name: str = "MCP client") -> dict[str, Any]:
        """Request a missing permission; the user must explicitly approve it."""
        if scope not in SCOPES:
            raise ValueError("Unknown permission scope. Allowed: " + ", ".join(sorted(SCOPES)))
        if not details.strip():
            raise ValueError("Explain why this permission is needed.")
        result = require(scope, f"{agent_name}: {details}")
        return result or {"status": "ALREADY_GRANTED", "scope": scope}

    @mcp.tool()
    def workspace_overview() -> dict[str, Any]:
        """Show repository root and compact top-level inventory without secret names."""
        entries = [{"name": p.name, "type": "directory" if p.is_dir() else "file"}
                   for p in sorted(root.iterdir(), key=lambda p: p.name.lower())
                   if p.name != ".git" and p.name not in SENSITIVE_NAMES and not p.name.endswith((".pem", ".key"))]
        return {"repository_root": str(root), "entries": entries}

    @mcp.tool()
    def workspace_list_files(path: str = ".", max_entries: int = 300) -> dict[str, Any]:
        """List repository files and folders without escaping the workspace."""
        if max_entries < 1 or max_entries > 1000:
            raise ValueError("max_entries must be between 1 and 1000.")
        target = resolve_path(path)
        if not target.is_dir():
            raise NotADirectoryError(path)
        results = []
        for item in sorted(target.rglob("*"), key=lambda p: p.as_posix().lower()):
            if ".git" in item.parts or any(part in {".venv", "__pycache__", "node_modules"} for part in item.parts):
                continue
            if any(part in SENSITIVE_NAMES or part.endswith((".pem", ".key")) for part in item.relative_to(root).parts):
                continue
            if len(results) >= max_entries:
                break
            results.append({"path": relative_name(item), "type": "directory" if item.is_dir() else "file"})
        return {"path": path, "entries": results, "truncated": len(results) >= max_entries}

    @mcp.tool()
    def workspace_read_file(path: str) -> dict[str, Any]:
        """Read a UTF-8 text file inside the repository, up to one megabyte."""
        target = resolve_path(path)
        if not target.is_file():
            raise FileNotFoundError(path)
        ensure_non_sensitive(target)
        if target.stat().st_size > MAX_READ_BYTES:
            raise ValueError("File exceeds the one-megabyte read limit.")
        try:
            content = target.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError("Only UTF-8 text files can be read by this tool.") from exc
        return {"path": relative_name(target), "content": content, "bytes": target.stat().st_size}

    @mcp.tool()
    def workspace_write_file(path: str, content: str) -> dict[str, Any]:
        """Write a repository file only after workspace.write is granted."""
        require_assessment_gate()
        target = resolve_path(path)
        rel = ensure_non_sensitive(target)
        if rel in PROTECTED_RELATIVE_PATHS:
            raise PermissionError(f"Protected file cannot be changed through MCP: {rel}")
        if len(content.encode("utf-8")) > MAX_WRITE_BYTES:
            raise ValueError("Content exceeds the one-megabyte write limit.")
        approval = require("workspace.write", f"Write file: {rel}")
        if approval:
            return approval
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        return {"status": "WRITTEN", "path": rel, "bytes": target.stat().st_size}

    @mcp.tool()
    def tool_manager_cleanup_audit() -> dict[str, Any]:
        """Audit managed Tool Manager usage and identify safe-review candidates; never deletes tools."""
        usage_path = resolve_path("Intelligent Agent/Intelligent Brain/runtime/tool_usage.json")
        managed_root = resolve_path("Intelligent Agent/Tool Manager/python-packages")
        registry_readable = not usage_path.exists()
        try:
            usage = json.loads(usage_path.read_text(encoding="utf-8")) if usage_path.exists() else {}
            registry_readable = isinstance(usage, dict)
            if not registry_readable:
                usage = {}
        except (OSError, ValueError, TypeError):
            usage = {}
            registry_readable = False
        now = datetime.now(timezone.utc)
        candidates = []
        for name, item in usage.items():
            try:
                last_used = datetime.fromisoformat(item["last_used_at"])
                if last_used.tzinfo is None:
                    last_used = last_used.replace(tzinfo=timezone.utc)
                days_unused = (now - last_used).total_seconds() / 86400
            except (KeyError, TypeError, ValueError):
                continue
            if days_unused >= 30:
                candidates.append({"tool_name": name, "days_unused": round(days_unused, 2),
                    "install_path": item.get("install_path"), "consumers": item.get("consumers", []),
                    "dependencies": item.get("dependencies", []), "candidate_for_review": True})
        installed = []
        if managed_root.is_dir():
            installed = sorted(p.name for p in managed_root.iterdir())
        return {
            "status": "PASS" if registry_readable else "FAIL",
            "audit_completed": registry_readable,
            "managed_root": relative_name(managed_root),
            "usage_records": len(usage),
            "managed_entries": installed,
            "cleanup_candidates": candidates,
            "safety_review_required": True,
            "deletion_performed": False,
            "rule": "Never remove a tool until active consumers, tasks, dependencies, project references, rollback needs and current task requirements have all been checked. This audit is non-destructive."
        }

    @mcp.tool()
    def tool_manager_cleanup_plan(tool_name: str, active_consumers: int,
                                  active_tasks: int, dependencies_present: bool,
                                  project_references_present: bool, rollback_required: bool,
                                  task_requirements_present: bool) -> dict[str, Any]:
        """Evaluate whether one 30-day-unused managed package is safe to remove; does not uninstall."""
        usage_path = resolve_path("Intelligent Agent/Intelligent Brain/runtime/tool_usage.json")
        try:
            usage = json.loads(usage_path.read_text(encoding="utf-8"))
            if not isinstance(usage, dict):
                usage = {}
        except (OSError, ValueError, TypeError):
            usage = {}
        item = usage.get(tool_name)
        if not isinstance(item, dict):
            return {"status": "NOT_FOUND", "tool_name": tool_name}
        try:
            last_used = datetime.fromisoformat(item["last_used_at"])
            if last_used.tzinfo is None:
                last_used = last_used.replace(tzinfo=timezone.utc)
            days_unused = (datetime.now(timezone.utc) - last_used).total_seconds() / 86400
        except (KeyError, TypeError, ValueError):
            return {"status": "RETAIN", "tool_name": tool_name, "reason": "Missing or invalid last-used metadata."}
        checks = {
            "active_consumers": active_consumers, "active_tasks": active_tasks,
            "dependencies_present": dependencies_present,
            "project_references_present": project_references_present,
            "rollback_required": rollback_required,
            "task_requirements_present": task_requirements_present
        }
        safe = (days_unused >= 30 and active_consumers == 0 and active_tasks == 0
            and not dependencies_present and not project_references_present
            and not rollback_required and not task_requirements_present)
        return {
            "status": "READY_FOR_HOST_REMOVAL" if safe else "RETAIN",
            "tool_name": tool_name, "days_unused": round(days_unused, 2),
            "checks": checks, "metadata": item,
            "execution_owner": "Connected VS Code AI Agent through authorized host operations",
            "deletion_performed": False,
            "rule": "This is a safety decision only. Removal must be a separate authorized host action, followed by verification and usage-record update."
        }

    @mcp.tool()
    def discover_tools(names: list[str] | None = None) -> dict[str, Any]:
        """Discover available CLI tools and selected Python modules."""
        requested = names or sorted(DEFAULT_COMMANDS)
        approval = require("tools.discover", "Discover installed CLI tools and Python modules")
        if approval:
            return approval
        commands = {}
        for name in requested:
            if not re.fullmatch(r"[A-Za-z0-9_.+-]{1,80}", name):
                commands[name] = {"available": False, "reason": "Invalid tool name"}
            else:
                found = shutil.which(name)
                commands[name] = {"available": bool(found), "path": found}
        modules = {module: importlib.util.find_spec(module) is not None
                   for module in ("pytest", "ruff", "mypy", "playwright", "fastapi", "mcp")}
        return {"commands": commands, "python_modules": modules}

    @mcp.tool()
    def install_python_packages(packages: list[str], engineer_name: str = "Intelligent Brain", task_id: str = "SYSTEM-TOOLS") -> dict[str, Any]:
        """Install task-required Python packages into Intelligent Agent/Tool Manager/python-packages only; never changes the global Python environment."""
        if not isinstance(packages, list) or not packages or len(packages) > 30:
            raise ValueError("Provide between 1 and 30 package names.")
        if not engineer_name.strip() or not task_id.strip():
            raise ValueError("engineer_name and task_id are required for Tool Manager usage records.")
        for package in packages:
            if not isinstance(package, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}(?:==[A-Za-z0-9][A-Za-z0-9_.+-]{0,39})?", package):
                raise ValueError(f"Unsafe package specification: {package!r}. Use a package name or exact == version pin.")
        require_assessment_gate()
        target = resolve_path("Intelligent Agent/Tool Manager/python-packages")
        approval = require("dependencies.install", "Install task-required Python packages into the Intelligent Agent Tool Manager managed directory")
        if approval:
            return approval
        target.mkdir(parents=True, exist_ok=True)
        completed = subprocess.run(
            [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "--target", str(target), *packages],
            cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=300, shell=False, check=False,
        )
        if completed.returncode == 0:
            if str(target) not in sys.path:
                sys.path.insert(0, str(target))
            usage_path = resolve_path("Intelligent Agent/Intelligent Brain/runtime/tool_usage.json")
            try:
                usage = json.loads(usage_path.read_text(encoding="utf-8"))
                if not isinstance(usage, dict):
                    usage = {}
            except (OSError, ValueError, TypeError):
                usage = {}
            requested_names = {re.sub(r"[-_.]+", "-", item.split("==", 1)[0]).casefold() for item in packages}
            for distribution in importlib.metadata.distributions(path=[str(target)]):
                name = distribution.metadata.get("Name", "")
                normalized = re.sub(r"[-_.]+", "-", name).casefold()
                if normalized in requested_names:
                    usage[name] = {
                        "tool_name": name, "owner": engineer_name, "install_path": relative_name(target),
                        "install_scope": "intelligent-agent-tool-manager", "version": distribution.version,
                        "task_id": task_id, "verification_evidence": "pip install completed with exit code 0",
                        "consumers": [engineer_name], "dependencies": [],
                        "last_used_at": datetime.now(timezone.utc).isoformat(),
                        "verification": "INSTALLED_AND_VERSION_DISCOVERED",
                    }
            usage_path.parent.mkdir(parents=True, exist_ok=True)
            temporary = usage_path.with_suffix(".tmp")
            temporary.write_text(json.dumps(usage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            os.replace(temporary, usage_path)
        return {"status": "PASS" if completed.returncode == 0 else "FAIL",
                "packages": packages, "install_target": relative_name(target),
                "exit_code": completed.returncode, "stdout": completed.stdout[-MAX_OUTPUT_CHARS:],
                "stderr": completed.stderr[-MAX_OUTPUT_CHARS:],
                "usage_record": "Intelligent Brain/runtime/tool_usage.json" if completed.returncode == 0 else "NOT_RECORDED",
                "scope": "Intelligent Agent Tool Manager only; global Python environment unchanged."}

    @mcp.tool()
    def launch_project_application(path: str, args: list[str] | None = None, cwd: str = ".") -> dict[str, Any]:
        """Launch a real workspace-contained EXE and return its process ID; the connected AI client must perform GUI interactions."""
        require_assessment_gate()
        target = resolve_path(path)
        if not target.is_file() or target.suffix.lower() != ".exe":
            raise ValueError("Only an existing workspace-contained .exe artifact can be launched.")
        working_dir = resolve_path(cwd)
        if not working_dir.is_dir():
            raise NotADirectoryError(cwd)
        approval = require("process.manage", f"Launch project application {relative_name(target)}")
        if approval:
            return approval
        argv = [str(value) for value in (args or [])]
        if any("\\x00" in value for value in argv):
            raise ValueError("Application arguments cannot contain NUL bytes.")
        process = subprocess.Popen([str(target), *argv], cwd=working_dir, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
        return {"status": "STARTED", "artifact_path": relative_name(target), "pid": process.pid,
                "cwd": relative_name(working_dir), "started_at": datetime.now(timezone.utc).isoformat(),
                "interaction_note": "Process launch only; the connected AI client must perform and record real UI interactions."}

    @mcp.tool()
    def run_project_command(command: str, args: list[str] | None = None, cwd: str = ".", timeout_seconds: int = 60) -> dict[str, Any]:
        """Run only narrowly profiled project checks; arbitrary code and shell commands are blocked."""
        if Path(command).name != command or "/" in command or "\\" in command:
            raise PermissionError("Pass a command name from PATH, not an executable path.")
        executable = command.lower()
        argv = [str(value) for value in (args or [])]
        if any("\\x00" in value for value in argv):
            raise ValueError("Command arguments cannot contain NUL bytes.")
        if timeout_seconds < 1 or timeout_seconds > 600:
            raise ValueError("timeout_seconds must be between 1 and 600.")
        require_assessment_gate()
        working_dir = resolve_path(cwd)
        if not working_dir.is_dir():
            raise NotADirectoryError(cwd)

        def safe_relative_argument(value: str) -> bool:
            if value.startswith("-"):
                return False
            candidate = (working_dir / value).resolve()
            return candidate.is_relative_to(root) and candidate.exists()

        allowed = False
        if executable in {"python", "python3"}:
            allowed = argv in (["--version"], ["-V"])
            if len(argv) >= 5 and argv[:3] == ["-m", "unittest", "discover"] and "-s" in argv:
                pos = argv.index("-s")
                allowed = pos + 1 < len(argv) and safe_relative_argument(argv[pos + 1])
            if len(argv) >= 2 and argv[0] == "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" and safe_relative_argument(argv[0]):
                allowed = (argv[1] == "--readiness-status"
                           or argv[1] == "--task-status" and len(argv) == 3
                           or argv[1] == "Follow AGENTS.md" and len(argv) == 2)
            if len(argv) >= 4 and argv[:2] == ["-m", "pytest"]:
                allowed = all(value in {"-q", "-v", "-vv", "--maxfail=1"} or safe_relative_argument(value)
                              for value in argv[2:]) and any(safe_relative_argument(value) for value in argv[2:])
        elif executable in {"node", "npm", "cmake"}:
            allowed = argv in (["--version"], ["-v"], ["-V"])
            if executable == "npm" and argv and argv[0] == "test":
                allowed = (working_dir / "package.json").is_file()
            if executable == "cmake" and len(argv) in {2, 4} and argv[0] == "--build":
                build_dir = (working_dir / argv[1]).resolve()
                allowed = build_dir.is_relative_to(root) and build_dir.is_dir() and (
                    len(argv) == 2 or (len(argv) == 4 and argv[2] == "--config" and argv[3] in {"Debug", "Release"}))
        elif executable == "dotnet":
            allowed = bool(argv) and argv[0] == "build" and len(argv) >= 2 and safe_relative_argument(argv[1]) and (
                "--no-restore" in argv or "--configuration" in argv or "-c" in argv)
        elif executable == "git":
            allowed = (argv in (["status"], ["status", "--short"], ["diff", "--check"],
                ["diff", "--stat"], ["branch", "--show-current"])
                or (len(argv) == 3 and argv[:2] == ["log", "-n"] and argv[2].isdigit()
                    and 1 <= int(argv[2]) <= 50))
        elif executable == "pytest":
            allowed = bool(argv) and all(value in {"-q", "-v", "-vv", "--maxfail=1"}
                or safe_relative_argument(value) for value in argv) and any(safe_relative_argument(value) for value in argv)
        elif executable == "ruff":
            allowed = len(argv) >= 2 and argv[0] == "check" and all(safe_relative_argument(value) for value in argv[1:])
        elif executable == "pyright":
            allowed = bool(argv) and all(safe_relative_argument(value) for value in argv)
        elif executable == "ctest":
            allowed = argv == ["--version"] or (len(argv) == 3 and argv[0] == "--test-dir"
                and safe_relative_argument(argv[1]) and argv[2] == "--output-on-failure")
        if not allowed:
            raise PermissionError("Command profile rejected. Only bounded workspace tests/builds, version checks and read-only Git diagnostics are allowed; arbitrary scripts, shell commands and destructive operations remain blocked.")

        approval = require("command.execute", f"Run {executable} {' '.join(argv)} in {cwd}")
        if approval:
            return approval
        resolved = shutil.which(command)
        if not resolved:
            raise FileNotFoundError(f"Command not found on PATH: {command}")
        completed = subprocess.run([resolved, *argv], cwd=working_dir, capture_output=True,
            text=True, encoding="utf-8", errors="replace", timeout=timeout_seconds,
            shell=False, check=False)
        return {"command": [resolved, *argv], "cwd": str(working_dir),
            "return_code": completed.returncode, "status": "PASS" if completed.returncode == 0 else "FAIL",
            "stdout": completed.stdout[-MAX_OUTPUT_CHARS:], "stderr": completed.stderr[-MAX_OUTPUT_CHARS:],
            "timed_out": False}
