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
import tempfile
import threading
from functools import wraps
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MAX_READ_BYTES = 1_000_000
MAX_WRITE_BYTES = 1_000_000
MAX_OUTPUT_CHARS = 20_000
DEFAULT_COMMANDS = {"python", "python3", "pytest", "git", "cmake", "ctest", "dotnet", "node", "npm", "ruff", "pyright"}
BLOCKED_GIT_ARGS = {"reset", "clean", "push", "filter-branch", "update-ref", "rebase"}
PROTECTED_RELATIVE_PATHS = {"AGENTS.md", "Intelligent Agent/README.md", "Intelligent Agent/MCP Server/README.md"}
SENSITIVE_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}
SCOPES = {
    "workspace.read", "workspace.write", "command.execute", "tools.discover",
    "dependencies.install", "git.write", "process.manage", "environment.read",
    "browser.automation", "logs.read", "qa.execute",
}
AUTO_GRANTED = {"workspace.read", "workspace.write", "command.execute", "tools.discover", "dependencies.install", "process.manage", "logs.read", "qa.execute"}
DESTRUCTIVE_SCOPES = {"dependencies.install", "git.write", "process.manage", "environment.read", "browser.automation"}


def register_runtime_tools(mcp: Any, repository_root: Path, policy_path: Path | None = None) -> None:
    """Register universal MCP tools with explicit, auditable permission grants."""
    root = repository_root.resolve()
    _TOOL_STATE_LOCK = threading.RLock()

    def _tool_state_serialized(function):
        @wraps(function)
        def wrapped(*args, **kwargs):
            with _TOOL_STATE_LOCK:
                return function(*args, **kwargs)
        return wrapped
    policy_file = policy_path or (root / "Intelligent Agent" / "MCP Server" / "Runtime" / "permissions.json")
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

    tool_root = resolve_path("Intelligent Agent/Tool Manager")
    usage_path = resolve_path("Intelligent Agent/Intelligent Engine/Runtime/tool_usage.json")
    if tool_root.is_dir() and str(tool_root) not in sys.path:
        sys.path.insert(0, str(tool_root))

    def normalize_package_name(value: str) -> str:
        return re.sub(r"[-_.]+", "-", value).casefold()

    def parse_locked_spec(spec: str) -> tuple[str, str, str]:
        match = re.fullmatch(
            r"([A-Za-z0-9][A-Za-z0-9_.-]{0,79})==([A-Za-z0-9][A-Za-z0-9_.+-]{0,39})#sha256=([A-Fa-f0-9]{64})",
            spec,
        )
        if not match:
            raise ValueError(
                "Every package must be pinned and hashed as name==version#sha256=<64-hex-digest>; "
                "include hashes for the complete dependency closure."
            )
        return match.group(1), match.group(2), match.group(3).lower()

    def validate_dependency_closure(requested_names: set[str], distributions: dict[str, Any]) -> list[dict[str, str]]:
        """Verify every active dependency is pinned in the Tool Manager and version-compatible."""
        try:
            from packaging.requirements import Requirement
            from packaging.version import Version
        except ImportError:
            has_declared_dependencies = any(
                distributions.get(name) is not None and distributions[name].requires
                for name in requested_names
            )
            if not has_declared_dependencies:
                return []
            return [{"package": name, "dependency": "packaging",
                     "reason": "Cannot validate dependency constraints because packaging is unavailable."}
                    for name in sorted(requested_names)]
        unresolved = []
        pending = list(requested_names)
        inspected = set()
        while pending:
            package_name = pending.pop()
            if package_name in inspected:
                continue
            inspected.add(package_name)
            distribution = distributions.get(package_name)
            if distribution is None:
                unresolved.append({"package": package_name, "dependency": package_name,
                                   "reason": "Requested distribution is not present in the managed dependency closure."})
                continue
            for raw_requirement in distribution.requires or []:
                try:
                    requirement = Requirement(raw_requirement)
                    if requirement.marker and not requirement.marker.evaluate():
                        continue
                    dependency_name = normalize_package_name(requirement.name)
                    dependency = distributions.get(dependency_name)
                    if dependency is None:
                        unresolved.append({"package": package_name, "dependency": dependency_name,
                                           "reason": "Dependency is not installed or included in the hashed request."})
                        continue
                    if requirement.specifier and not requirement.specifier.contains(
                        Version(dependency.version), prereleases=True
                    ):
                        unresolved.append({"package": package_name, "dependency": dependency_name,
                                           "reason": f"Installed dependency version {dependency.version} does not satisfy {requirement.specifier}."})
                        continue
                    pending.append(dependency_name)
                except Exception as exc:
                    unresolved.append({"package": package_name, "dependency": raw_requirement,
                                       "reason": f"Dependency metadata could not be validated: {type(exc).__name__}."})
        return unresolved

    def load_tool_usage() -> dict[str, Any]:
        try:
            value = json.loads(usage_path.read_text(encoding="utf-8"))
            return value if isinstance(value, dict) else {}
        except (OSError, ValueError, TypeError):
            return {}

    def save_tool_usage(value: dict[str, Any]) -> None:
        usage_path.parent.mkdir(parents=True, exist_ok=True)
        temporary_name = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                    prefix=".tool_usage.", suffix=".tmp", dir=usage_path.parent, delete=False) as handle:
                temporary_name = handle.name
                json.dump(value, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary_name, usage_path)
        finally:
            if temporary_name and os.path.exists(temporary_name):
                os.unlink(temporary_name)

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
        managed = [
            {"name": dist.metadata.get("Name", ""), "version": dist.version}
            for dist in importlib.metadata.distributions(path=[str(tool_root)])
            if dist.metadata.get("Name")
        ] if tool_root.is_dir() else []
        return {"commands": commands, "python_modules": modules,
                "tool_manager_python_packages": managed,
                "tool_manager_path": relative_name(tool_root)}

    @mcp.tool()
    @_tool_state_serialized
    def install_python_packages(packages: list[str], engineer_name: str, task_id: str) -> dict[str, Any]:
        """Install task-required Python packages directly under the flat Tool Manager root."""
        if not isinstance(packages, list) or not packages or len(packages) > 30:
            raise ValueError("Provide between 1 and 30 package names.")
        if not engineer_name.strip() or not task_id.strip():
            raise ValueError("engineer_name and task_id are required.")
        parsed_specs = []
        seen_package_specs = {}
        for package in packages:
            if not isinstance(package, str):
                raise ValueError("Package specifications must be strings.")
            parsed = parse_locked_spec(package)
            normalized_name = normalize_package_name(parsed[0])
            if normalized_name in seen_package_specs and seen_package_specs[normalized_name] != parsed[1:]:
                raise ValueError(f"Conflicting versions or hashes were supplied for {parsed[0]}.")
            if normalized_name in seen_package_specs:
                raise ValueError(f"Duplicate package specification: {parsed[0]}.")
            seen_package_specs[normalized_name] = parsed[1:]
            parsed_specs.append(parsed)

        approval = require("dependencies.install", "Install task-required Python packages directly inside Intelligent Agent/Tool Manager")
        if approval:
            return approval
        tool_root.mkdir(parents=True, exist_ok=True)
        existing = {
            normalize_package_name(dist.metadata.get("Name", "")): dist
            for dist in importlib.metadata.distributions(path=[str(tool_root)])
            if dist.metadata.get("Name")
        }
        conflicts = []
        already_present = []
        for spec in packages:
            requested_name, requested_version, _ = parse_locked_spec(spec)
            dist = existing.get(normalize_package_name(requested_name))
            if dist:
                if requested_version and dist.version != requested_version:
                    conflicts.append({"package": requested_name, "installed_version": dist.version,
                                      "requested_version": requested_version})
                else:
                    already_present.append({"package": requested_name, "version": dist.version})
        if conflicts:
            return {"status": "VERSION_CONFLICT", "conflicts": conflicts,
                    "install_target": relative_name(tool_root),
                    "message": "Existing managed versions were preserved; no overwrite or duplicate installation was attempted."}

        missing = [spec for spec in packages
                   if normalize_package_name(spec.split("==", 1)[0]) not in existing]
        completed = None
        if missing:
            with tempfile.TemporaryDirectory(prefix="intelligent-tool-install-") as staging_name:
                staging = Path(staging_name).resolve()
                requirements_path = None
                try:
                    with tempfile.NamedTemporaryFile(
                        mode="w", encoding="utf-8", suffix=".requirements.txt",
                        prefix=".tool-install-", dir=tool_root.parent, delete=False,
                    ) as requirements:
                        requirements_path = requirements.name
                        for spec in missing:
                            package_name, package_version, digest = parse_locked_spec(spec)
                            requirements.write(f"{package_name}=={package_version} --hash=sha256:{digest}\n")
                    completed = subprocess.run(
                        [sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
                         "--require-hashes", "--no-deps", "--index-url", "https://pypi.org/simple",
                         "--requirement", requirements_path,
                         "--target", str(staging)],
                        cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
                        timeout=300, shell=False, check=False,
                    )
                finally:
                    if requirements_path and os.path.exists(requirements_path):
                        os.unlink(requirements_path)
                if completed.returncode != 0:
                    return {"status": "FAIL", "packages": missing, "install_target": relative_name(tool_root),
                            "exit_code": completed.returncode, "stdout": completed.stdout[-MAX_OUTPUT_CHARS:],
                            "stderr": completed.stderr[-MAX_OUTPUT_CHARS:]}

                staged_distributions = list(importlib.metadata.distributions(path=[str(staging)]))
                staged_by_name = {
                    normalize_package_name(dist.metadata.get("Name", "")): dist
                    for dist in staged_distributions if dist.metadata.get("Name")
                }
                requested_missing = {
                    normalize_package_name(spec.split("==", 1)[0]) for spec in missing
                }
                absent = sorted(requested_missing - set(staged_by_name))
                if absent:
                    return {"status": "INSTALL_VERIFY_FAILED", "missing_distributions": absent,
                            "install_target": relative_name(tool_root),
                            "message": "pip returned success but requested distribution metadata was not found; Tool Manager was not modified."}

                managed_closure = {**existing, **staged_by_name}
                requested_names_for_closure = {
                    normalize_package_name(parse_locked_spec(spec)[0]) for spec in packages
                }
                unresolved_dependencies = validate_dependency_closure(
                    requested_names_for_closure, managed_closure
                )
                if unresolved_dependencies:
                    return {
                        "status": "INSTALL_VERIFY_FAILED",
                        "unresolved_dependencies": unresolved_dependencies,
                        "install_target": relative_name(tool_root),
                        "message": "The complete hashed dependency closure is not present or version-compatible; no Tool Manager files were changed.",
                    }

                staged_conflicts = []
                for normalized, distribution in staged_by_name.items():
                    previous = existing.get(normalized)
                    if previous and previous.version != distribution.version:
                        staged_conflicts.append({"package": distribution.metadata.get("Name", normalized),
                                                 "installed_version": previous.version,
                                                 "requested_dependency_version": distribution.version})
                if staged_conflicts:
                    return {"status": "VERSION_CONFLICT", "conflicts": staged_conflicts,
                            "install_target": relative_name(tool_root),
                            "message": "A transitive dependency conflicts with an existing managed version; no staged files were copied."}

                existing_owned = set()
                for previous in existing.values():
                    for entry in previous.files or []:
                        existing_owned.add(Path(previous.locate_file(entry)).resolve())

                copy_plan = []
                planned_destinations = {}
                for normalized, distribution in staged_by_name.items():
                    previous = existing.get(normalized)
                    if previous and previous.version == distribution.version:
                        continue
                    if not distribution.files:
                        return {"status": "INSTALL_VERIFY_FAILED",
                                "package": distribution.metadata.get("Name", normalized),
                                "message": "Distribution has no file manifest; safe managed cleanup cannot be guaranteed."}
                    for entry in distribution.files:
                        source = Path(distribution.locate_file(entry))
                        if source.is_symlink():
                            return {"status": "INSTALL_VERIFY_FAILED", "package": normalized,
                                    "message": "Staged distribution contains a symlink; Tool Manager was not modified."}
                        source = source.resolve()
                        if not source.is_relative_to(staging):
                            return {"status": "INSTALL_VERIFY_FAILED", "package": normalized,
                                    "message": "Staged distribution file escaped its temporary install root."}
                        destination = (tool_root / source.relative_to(staging)).resolve()
                        if not destination.is_relative_to(tool_root.resolve()):
                            return {"status": "INSTALL_VERIFY_FAILED", "package": normalized,
                                    "message": "Install destination escaped Tool Manager."}
                        if destination in planned_destinations:
                            if source.read_bytes() != planned_destinations[destination].read_bytes():
                                return {"status": "FILE_CONFLICT", "path": relative_name(destination),
                                        "message": "Two staged distributions contain different files at the same destination."}
                            continue
                        if destination.exists():
                            if destination in existing_owned and source.is_file() and destination.is_file():
                                if source.read_bytes() != destination.read_bytes():
                                    return {"status": "FILE_CONFLICT", "path": relative_name(destination),
                                            "message": "A managed file collision was detected; no staged files were copied."}
                                continue
                            if source.is_file() and destination.is_file() and source.read_bytes() == destination.read_bytes():
                                continue
                            return {"status": "FILE_CONFLICT", "path": relative_name(destination),
                                    "message": "An unrelated Tool Manager file would be overwritten; no staged files were copied."}
                        planned_destinations[destination] = source
                        copy_plan.append((source, destination))

                copied_files = []
                try:
                    for source, destination in copy_plan:
                        destination.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(source, destination)
                        copied_files.append(destination)
                except OSError as exc:
                    rollback_failures = []
                    for copied_path in reversed(copied_files):
                        try:
                            copied_path.unlink(missing_ok=True)
                        except OSError:
                            rollback_failures.append(relative_name(copied_path))
                    return {"status": "INSTALL_PARTIAL", "error": str(exc),
                            "rollback_failures": rollback_failures,
                            "message": "Staged install copy failed; newly copied files were rolled back where possible."}

        if str(tool_root) not in sys.path:
            sys.path.insert(0, str(tool_root))
        usage = load_tool_usage()
        requested_names = {normalize_package_name(item.split("==", 1)[0]) for item in packages}
        for distribution in importlib.metadata.distributions(path=[str(tool_root)]):
            name = distribution.metadata.get("Name", "")
            normalized_name = normalize_package_name(name) if name else ""
            if not name or (normalized_name not in requested_names and normalized_name in existing):
                continue
            previous = usage.get(name, {})
            now = datetime.now(timezone.utc).isoformat()
            dependencies = set()
            for requirement in distribution.requires or []:
                dependency = re.split(r"[<>=!~;\[]", requirement, maxsplit=1)[0].strip()
                if dependency:
                    dependencies.add(normalize_package_name(dependency))
            usage[name] = {
                **previous,
                "tool_name": name, "owner": previous.get("owner", engineer_name),
                "install_path": relative_name(tool_root),
                "install_scope": "intelligent-agent-tool-manager",
                "version": distribution.version, "task_id": task_id,
                "installed_at": previous.get("installed_at", now),
                "last_used_at": previous.get("last_used_at", now),
                "usage_count": int(previous.get("usage_count", 0)),
                "verification_evidence": "pip install completed with exit code 0; distribution metadata discovered",
                "consumers": sorted(set(previous.get("consumers", [])) | {engineer_name}),
                "dependencies": sorted(dependencies),
                "direct_request": normalized_name in requested_names,
                "verification": "INSTALLED_AND_VERSION_DISCOVERED",
            }
        save_tool_usage(usage)
        return {"status": "PASS", "packages": packages, "already_present": already_present,
                "installed": missing, "install_target": relative_name(tool_root),
                "exit_code": 0 if completed is None else completed.returncode,
                "stdout": "" if completed is None else completed.stdout[-MAX_OUTPUT_CHARS:],
                "stderr": "" if completed is None else completed.stderr[-MAX_OUTPUT_CHARS:],
                "usage_record": relative_name(usage_path), "pythonpath": str(tool_root),
                "scope": "Flat Tool Manager root only; run_project_command exposes this path through PYTHONPATH; global Python environment unchanged."}

    @mcp.tool()
    @_tool_state_serialized
    def record_managed_tool_usage(tool_name: str, engineer_name: str, task_id: str,
                                  invocation_evidence: str) -> dict[str, Any]:
        """Record actual use only after the connected agent has invoked a managed tool."""
        if not all(isinstance(value, str) and value.strip() for value in
                   (tool_name, engineer_name, task_id, invocation_evidence)):
            raise ValueError("Tool name, Engineer, task ID and real invocation evidence are required.")
        usage = load_tool_usage()
        key = next((name for name in usage if normalize_package_name(name) == normalize_package_name(tool_name)), None)
        if key is None:
            raise FileNotFoundError(f"No managed Tool Manager record exists for {tool_name}.")
        item = usage[key]
        item["last_used_at"] = datetime.now(timezone.utc).isoformat()
        item["last_used_by"] = engineer_name
        item["last_used_task_id"] = task_id
        item["last_invocation_evidence"] = invocation_evidence.strip()
        item["usage_count"] = int(item.get("usage_count", 0)) + 1
        item["consumers"] = sorted(set(item.get("consumers", [])) | {engineer_name})
        save_tool_usage(usage)
        return {"status": "USAGE_RECORDED", "tool_name": key,
                "last_used_at": item["last_used_at"], "usage_count": item["usage_count"]}

    @mcp.tool()
    @_tool_state_serialized
    def cleanup_unused_managed_tools(active_task_tool_names: list[str],
                                     active_consumer_tool_names: list[str],
                                     rollback_required_tool_names: list[str],
                                     task_required_tool_names: list[str],
                                     safety_check_evidence: str) -> dict[str, Any]:
        """Remove 30-day-unused managed Python distributions only after explicit safety checks."""
        safety_sets = [active_task_tool_names, active_consumer_tool_names,
                       rollback_required_tool_names, task_required_tool_names]
        if any(not isinstance(values, list) or any(not isinstance(item, str) or not item.strip() for item in values)
               for values in safety_sets):
            raise ValueError("All four safety-check lists must contain tool-name strings; use empty lists only when verified clear.")
        if not isinstance(safety_check_evidence, str) or not safety_check_evidence.strip():
            raise ValueError("Evidence for the live active-task, process/consumer, rollback and task-requirement checks is required.")
        approval = require("dependencies.install", "Remove 30-day-unused managed packages after dependency and project-reference checks")
        if approval:
            return approval

        # Caller-supplied lists are advisory only. Deletion is disabled unless a
        # fresh authoritative consumer registry is present inside Intelligent Agent.
        consumer_registry_path = resolve_path("Intelligent Agent/Intelligent Engine/Runtime/tool_consumers.json")
        required_registry_fields = (
            "active_task_tool_names", "active_consumer_tool_names",
            "rollback_required_tool_names", "task_required_tool_names",
        )
        try:
            consumer_registry = json.loads(consumer_registry_path.read_text(encoding="utf-8"))
            observed_at = datetime.fromisoformat(str(consumer_registry.get("observed_at", "")))
            if observed_at.tzinfo is None:
                raise ValueError("Registry timestamp must include a timezone.")
            age_seconds = (datetime.now(timezone.utc) - observed_at).total_seconds()
            registry_valid = (
                consumer_registry.get("schema_version") == 1
                and all(
                    isinstance(consumer_registry.get(key), list)
                    and all(isinstance(value, str) and value.strip() for value in consumer_registry[key])
                    for key in required_registry_fields
                )
                and 0 <= age_seconds <= 600
            )
        except (OSError, ValueError, TypeError, AttributeError):
            registry_valid = False
            consumer_registry = {}
        if not registry_valid:
            return {
                "status": "BLOCKED", "retention_days": 30, "results": [],
                "reason": "No fresh authoritative tool_consumers.json registry exists. Caller-supplied safety lists cannot authorize deletion.",
                "required_registry": relative_name(consumer_registry_path),
                "required_fields": ["schema_version=1", "observed_at (<=10 minutes old)", *required_registry_fields],
            }
        # A JSON file and timestamp are still caller-editable. No trusted registry
        # attestation provider is integrated yet, so destructive cleanup stays off.
        return {
            "status": "BLOCKED", "retention_days": 30, "results": [],
            "reason": "Trusted active-consumer registry attestation is not implemented; package deletion is disabled fail-closed.",
            "required_registry": relative_name(consumer_registry_path),
            "required_capability": "trusted runtime consumer-registry verifier",
        }

        usage = load_tool_usage()
        now = datetime.now(timezone.utc)
        all_protection_sets = safety_sets + [consumer_registry[key] for key in required_registry_fields]
        protected = set().union(*(set(normalize_package_name(x) for x in values) for values in all_protection_sets))
        results = []
        distributions = list(importlib.metadata.distributions(path=[str(tool_root)])) if tool_root.is_dir() else []
        by_name = {normalize_package_name(d.metadata.get("Name", "")): d for d in distributions if d.metadata.get("Name")}
        manifest_names = {"pyproject.toml", "setup.cfg", "setup.py", "pipfile", "poetry.lock",
                          "uv.lock", "pdm.lock", "environment.yml", "environment.yaml"}
        for name, item in list(usage.items()):
            normalized = normalize_package_name(name)
            try:
                last_used = datetime.fromisoformat(item.get("last_used_at", item.get("installed_at", "")))
                if last_used.tzinfo is None:
                    last_used = last_used.replace(tzinfo=timezone.utc)
            except (TypeError, ValueError):
                results.append({"tool_name": name, "status": "RETAIN", "reason": "Missing or invalid usage timestamp."})
                continue
            days_unused = (now - last_used).total_seconds() / 86400
            if days_unused < 30:
                continue
            if normalized in protected:
                results.append({"tool_name": name, "status": "RETAIN", "reason": "Active task, consumer, rollback or task requirement reported."})
                continue
            distribution = by_name.get(normalized)
            if distribution is None:
                results.append({"tool_name": name, "status": "RETAIN", "reason": "Managed distribution not found; no files were deleted."})
                continue

            reverse_dependencies = []
            for other_name, other in by_name.items():
                if other_name == normalized:
                    continue
                for requirement in other.requires or []:
                    dependency_name = re.split(r"[<>=!~;\[]", requirement, maxsplit=1)[0].strip()
                    if normalize_package_name(dependency_name) == normalized:
                        reverse_dependencies.append(other_name)
            if reverse_dependencies:
                results.append({"tool_name": name, "status": "RETAIN",
                                "reason": "Another managed distribution depends on this package.",
                                "dependents": sorted(set(reverse_dependencies))})
                continue

            reference_pattern = re.compile(r"(?i)(?<![A-Za-z0-9_.-])" +
                                           re.escape(normalized).replace(r"\-", r"[-_.]+") +
                                           r"(?![A-Za-z0-9_.-])")
            references = []
            for current, dirs, files in os.walk(root, topdown=True, followlinks=False):
                dirs[:] = [d for d in dirs if d not in {".git", ".venv", "venv", "node_modules", "build", "dist", "Tool Manager"}]
                for filename in files:
                    if filename.lower() not in manifest_names and not (
                        filename.lower().startswith("requirements") and filename.lower().endswith(".txt")
                    ):
                        continue
                    manifest = Path(current) / filename
                    try:
                        if reference_pattern.search(manifest.read_text(encoding="utf-8", errors="ignore")):
                            references.append(relative_name(manifest))
                    except OSError:
                        references.append(relative_name(manifest))
            if references:
                results.append({"tool_name": name, "status": "RETAIN",
                                "reason": "Project dependency manifest references this package.",
                                "references": references})
                continue

            owned_files = []
            safe = True
            for entry in distribution.files or []:
                raw_file_path = Path(distribution.locate_file(entry))
                if raw_file_path.is_symlink():
                    safe = False
                    break
                file_path = raw_file_path.resolve()
                if not file_path.is_relative_to(tool_root.resolve()):
                    safe = False
                    break
                owned_files.append(file_path)
            if not safe or not owned_files:
                results.append({"tool_name": name, "status": "RETAIN",
                                "reason": "Distribution file manifest is missing or escapes Tool Manager."})
                continue
            other_owned = set()
            for other_name, other in by_name.items():
                if other_name == normalized:
                    continue
                for entry in other.files or []:
                    other_owned.add(Path(other.locate_file(entry)).resolve())
            if any(file_path in other_owned for file_path in owned_files):
                results.append({"tool_name": name, "status": "RETAIN",
                                "reason": "Package files are shared with another managed distribution."})
                continue

            deleted = 0
            previous_usage_item = dict(item)
            quarantined: list[tuple[Path, Path]] = []
            cleanup_backup = tempfile.TemporaryDirectory(prefix="tool-cleanup-rollback-", dir=tool_root.parent)
            backup_root = Path(cleanup_backup.name)
            try:
                for file_path in sorted(set(owned_files), key=lambda p: len(p.parts), reverse=True):
                    if not file_path.is_file() or file_path.is_symlink():
                        continue
                    backup_path = backup_root / file_path.relative_to(tool_root.resolve())
                    backup_path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(file_path), str(backup_path))
                    quarantined.append((file_path, backup_path))
                    deleted += 1
                usage.pop(name, None)
                save_tool_usage(usage)
            except Exception as exc:
                usage[name] = previous_usage_item
                rollback_errors = []
                for original_path, backup_path in reversed(quarantined):
                    try:
                        original_path.parent.mkdir(parents=True, exist_ok=True)
                        if backup_path.exists():
                            shutil.move(str(backup_path), str(original_path))
                    except OSError as rollback_exc:
                        rollback_errors.append(str(rollback_exc))
                cleanup_backup.cleanup()
                results.append({
                    "tool_name": name, "status": "PARTIAL",
                    "reason": f"Cleanup transaction failed and rollback was attempted: {type(exc).__name__}.",
                    "rollback_errors": rollback_errors,
                    "files_restored": len(quarantined) - len(rollback_errors),
                })
                continue
            cleanup_backup.cleanup()
            for parent in sorted({p.parent for p in owned_files}, key=lambda p: len(p.parts), reverse=True):
                current = parent
                while current != tool_root.resolve() and current.is_relative_to(tool_root.resolve()):
                    try:
                        current.rmdir()
                    except OSError:
                        break
                    current = current.parent
            results.append({"tool_name": name, "status": "REMOVED",
                            "days_unused": round(days_unused, 2), "files_removed": deleted})
        save_tool_usage(usage)
        return {"status": "PASS" if all(x["status"] != "PARTIAL" for x in results) else "PARTIAL",
                "retention_days": 30, "results": results,
                "safety_check_evidence": safety_check_evidence.strip(),
                "note": "Only Tool Manager-owned Python distribution files were considered; global tools and system packages were untouched."}

    @mcp.tool()
    def launch_project_application(path: str, args: list[str] | None = None, cwd: str = ".") -> dict[str, Any]:
        """Launch a real workspace-contained EXE and return its process ID; the connected AI client must perform GUI interactions."""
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
            if len(argv) >= 2 and argv[0] == "Intelligent Agent/Intelligent Engine/Runtime/Engine.py" and safe_relative_argument(argv[0]):
                allowed = (argv[1] == "--readiness-status"
                           or argv[1] == "--task-status" and len(argv) == 3
                           or argv[1] == "Follow AGENTS.md" and len(argv) == 2)
            orchestrator_script = "Intelligent Agent/Runtime/Orchestrator.py"
            if argv and argv[0] == orchestrator_script and safe_relative_argument(argv[0]):
                prepare_base_ok = (
                    len(argv) >= 6 and argv[1] == "prepare"
                    and argv[2] == "--task-id" and bool(argv[3])
                    and argv[4] == "--prompt" and bool(argv[5])
                )
                prepare_ok = prepare_base_ok and (
                    len(argv) == 6
                    or len(argv) == 7 and argv[6] == "--parallel-subagents"
                    or len(argv) == 9 and argv[6] == "--parallel-subagents"
                    and argv[7] == "--parallel-capability-evidence"
                    and safe_relative_argument(argv[8])
                    and (working_dir / argv[8]).resolve().is_relative_to(
                        (root / "Intelligent Agent" / "Runtime" / "tasks").resolve()
                    )
                )
                validate_ok = (
                    len(argv) == 6 and argv[1] == "validate"
                    and argv[2] == "--task-id" and bool(argv[3])
                    and argv[4] == "--reports-file" and safe_relative_argument(argv[5])
                    and (working_dir / argv[5]).resolve().is_relative_to(
                        (root / "Intelligent Agent" / "Runtime" / "tasks").resolve()
                    )
                )
                checkpoint_ok = (
                    len(argv) == 12 and argv[1] == "checkpoint"
                    and argv[2] == "--task-id" and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", argv[3]) is not None
                    and argv[4] == "--state" and argv[5] in {
                        "RECEIVED", "ASSESSING", "ASSESSMENT_COMPLETE", "PREFLIGHT",
                        "IMPLEMENTING", "SELF_TEST", "QA", "REPAIR", "COMPLETED", "BLOCKED"
                    }
                    and argv[6] == "--summary" and bool(argv[7].strip())
                    and argv[8] == "--evidence-ref" and bool(argv[9].strip())
                    and argv[10] == "--idempotency-key" and bool(argv[11].strip())
                )
                resume_ok = (
                    len(argv) == 4 and argv[1] == "resume"
                    and argv[2] == "--task-id"
                    and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", argv[3]) is not None
                )
                allowed = prepare_ok or validate_ok or checkpoint_ok or resume_ok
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
        child_env = os.environ.copy()
        existing_pythonpath = child_env.get("PYTHONPATH", "")
        child_env["PYTHONPATH"] = str(tool_root) + (os.pathsep + existing_pythonpath if existing_pythonpath else "")
        completed = subprocess.run([resolved, *argv], cwd=working_dir, capture_output=True,
            text=True, encoding="utf-8", errors="replace", timeout=timeout_seconds,
            shell=False, check=False, env=child_env)
        return {"command": [resolved, *argv], "cwd": str(working_dir),
            "return_code": completed.returncode, "status": "PASS" if completed.returncode == 0 else "FAIL",
            "stdout": completed.stdout[-MAX_OUTPUT_CHARS:], "stderr": completed.stderr[-MAX_OUTPUT_CHARS:],
            "timed_out": False}
