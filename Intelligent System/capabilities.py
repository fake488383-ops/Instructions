"""Persistent, bounded capabilities for the Intelligent System MCP gateway.

The connected AI agent remains the project execution host. This module adds
durable context and planning, read-only project/tool inspection, Git checkpoint
metadata, rollback preparation, and evidence consistency checks. It does not
install tools, edit project source, run project tests, or execute rollbacks.
"""
from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import subprocess
import uuid
from collections import deque
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
STATE_DIR = ROOT / ".state"
DB_PATH = STATE_DIR / "intelligent_system.sqlite3"
SKIP_DIRS = {
    ".git", ".venv", "venv", "node_modules", "__pycache__", ".state",
    "build", "dist", "out", ".pytest_cache", ".mypy_cache"
}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def _db():
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=ON")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _init_db() -> None:
    with _db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY,
                memory_type TEXT NOT NULL,
                memory_key TEXT NOT NULL,
                content TEXT NOT NULL,
                tags_json TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(memory_type, memory_key)
            );
            CREATE TABLE IF NOT EXISTS task_plans (
                task_id TEXT PRIMARY KEY,
                plan_json TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS tool_inventory (
                name TEXT PRIMARY KEY,
                version TEXT NOT NULL,
                purpose TEXT NOT NULL,
                source TEXT NOT NULL,
                status TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS checkpoints (
                checkpoint_id TEXT PRIMARY KEY,
                project_root TEXT NOT NULL,
                label TEXT NOT NULL,
                commit_sha TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS incidents (
                incident_id TEXT PRIMARY KEY,
                category TEXT NOT NULL,
                severity TEXT NOT NULL,
                message TEXT NOT NULL,
                recovery_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
        """)


def _safe_project_root(project_root: str) -> Path:
    path = Path(project_root).expanduser().resolve()
    if not path.exists() or not path.is_dir():
        raise ValueError("project_root must be an existing directory.")
    return path


def register_capability_tools(mcp: Any) -> None:
    """Register the seven capability groups as MCP tools."""
    _init_db()

    @mcp.tool()
    def memory_save(memory_type: str, key: str, content: str, tags: list[str] | None = None) -> dict[str, Any]:
        """Persist a non-secret project decision, preference, constraint, or task fact across restarts."""
        if not memory_type.strip() or not key.strip() or not content.strip():
            raise ValueError("memory_type, key and content must be non-empty.")
        if len(content) > 20000:
            raise ValueError("Memory content exceeds the 20,000-character limit.")
        tag_list = sorted({tag.strip() for tag in (tags or []) if tag.strip()})
        with _db() as conn:
            conn.execute(
                """INSERT INTO memories(id,memory_type,memory_key,content,tags_json,updated_at)
                   VALUES(?,?,?,?,?,?)
                   ON CONFLICT(memory_type,memory_key) DO UPDATE SET
                   content=excluded.content,tags_json=excluded.tags_json,updated_at=excluded.updated_at""",
                (uuid.uuid4().hex, memory_type.strip(), key.strip(), content.strip(),
                 json.dumps(tag_list), _now()),
            )
        return {"status": "SAVED", "memory_type": memory_type, "key": key, "tags": tag_list,
                "storage": "local SQLite; survives MCP server restarts",
                "safety": "Do not store passwords, API keys, tokens, or other secrets."}

    @mcp.tool()
    def memory_recall(query: str, memory_type: str | None = None, limit: int = 20) -> dict[str, Any]:
        """Search durable project memory by keyword; returns only matching saved entries."""
        if not query.strip():
            raise ValueError("query must be non-empty.")
        limit = max(1, min(int(limit), 100))
        terms = [part.casefold() for part in query.split() if part.strip()]
        sql = "SELECT memory_type,memory_key,content,tags_json,updated_at FROM memories"
        params: list[Any] = []
        if memory_type:
            sql += " WHERE memory_type=?"
            params.append(memory_type)
        sql += " ORDER BY updated_at DESC LIMIT 500"
        with _db() as conn:
            rows = conn.execute(sql, params).fetchall()
        matches = []
        for row in rows:
            haystack = " ".join((row["memory_key"], row["content"], row["tags_json"])).casefold()
            if all(term in haystack for term in terms):
                matches.append({
                    "memory_type": row["memory_type"], "key": row["memory_key"],
                    "content": row["content"], "tags": json.loads(row["tags_json"]),
                    "updated_at": row["updated_at"]
                })
                if len(matches) >= limit:
                    break
        return {"query": query, "count": len(matches), "memories": matches}

    @mcp.tool()
    def orchestrate_task(task_id: str, subtasks: list[dict[str, Any]]) -> dict[str, Any]:
        """Validate a subtask dependency graph and return a safe execution order."""
        if not task_id.strip() or not subtasks:
            raise ValueError("task_id and at least one subtask are required.")
        ids = [str(item.get("id", "")).strip() for item in subtasks]
        if any(not item for item in ids) or len(ids) != len(set(ids)):
            raise ValueError("Every subtask needs a unique, non-empty id.")
        known = set(ids)
        indegree = {item: 0 for item in ids}
        outgoing = {item: [] for item in ids}
        normalized = []
        for item in subtasks:
            sid = str(item["id"]).strip()
            deps = list(dict.fromkeys(str(dep) for dep in item.get("depends_on", [])))
            unknown = sorted(set(deps) - known)
            if unknown or sid in deps:
                raise ValueError(f"Subtask {sid} has invalid dependencies: {unknown or [sid]}")
            for dep in deps:
                indegree[sid] += 1
                outgoing[dep].append(sid)
            normalized.append({
                "id": sid, "title": str(item.get("title", sid)),
                "engineer": str(item.get("engineer", "UNASSIGNED")),
                "depends_on": deps,
                "acceptance_criteria": list(item.get("acceptance_criteria", [])),
                "status": "PENDING"
            })
        queue = deque([sid for sid in ids if indegree[sid] == 0])
        order = []
        while queue:
            current = queue.popleft()
            order.append(current)
            for child in outgoing[current]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    queue.append(child)
        if len(order) != len(ids):
            raise ValueError("Dependency cycle detected; task plan was not saved.")
        plan = {"task_id": task_id, "subtasks": normalized, "execution_order": order,
                "created_at": _now(), "status": "PLANNED"}
        with _db() as conn:
            conn.execute(
                """INSERT INTO task_plans(task_id,plan_json,updated_at) VALUES(?,?,?)
                   ON CONFLICT(task_id) DO UPDATE SET plan_json=excluded.plan_json,updated_at=excluded.updated_at""",
                (task_id, json.dumps(plan), _now())
            )
        return plan

    @mcp.tool()
    def analyze_failure(error_type: str, message: str, context: str = "",
                        attempted_fixes: list[str] | None = None) -> dict[str, Any]:
        """Classify a reported failure and recommend bounded next steps; never edits or repairs files."""
        text = f"{error_type} {message} {context}".casefold()
        rules = [
            (("mcp", "handshake", "connection", "stdio", "timeout"), "MCP_CONNECTION", "HIGH",
             ["Check host MCP configuration and server process.", "Re-run handshake and tool discovery from the host.", "Do not claim connected until a real tool call succeeds."]),
            (("json", "config", "configuration", "parse", "decode"), "CONFIGURATION", "HIGH",
             ["Validate the exact JSON file and report its path/line.", "Restore from a trusted revision if corrupted.", "Reload once and preserve last-known-good state if validation fails."]),
            (("import", "module", "dependency", "package", "not found"), "DEPENDENCY", "MEDIUM",
             ["Inspect the active Python environment and dependency manifest.", "Check whether the dependency is already available.", "Request approval before installing or changing the environment."]),
            (("test", "assert", "pytest", "unittest"), "TEST_FAILURE", "MEDIUM",
             ["Capture the exact failing test and full traceback.", "Route the defect to its owning domain engineer.", "Re-run the failed test and affected suite after the fix."]),
            (("build", "compile", "linker", "compiler"), "BUILD_FAILURE", "HIGH",
             ["Capture the exact build command and exit code.", "Inspect the first causal compiler/linker error.", "Route the fix to the owning domain engineer and rebuild."])
        ]
        category, severity, actions = "UNKNOWN", "MEDIUM", [
            "Collect the full error, reproduction steps, environment and exit code.",
            "Inspect relevant logs and recent changes before attempting a fix.",
            "Route to the owning Engineer; do not repeat an unverified recovery."
        ]
        for keywords, found, level, steps in rules:
            if any(word in text for word in keywords):
                category, severity, actions = found, level, steps
                break
        incident_id = "INC-" + uuid.uuid4().hex[:12].upper()
        recovery = {"recommended_actions": actions, "attempted_fixes": attempted_fixes or [],
                    "automatic_modification_performed": False}
        with _db() as conn:
            conn.execute("INSERT INTO incidents VALUES(?,?,?,?,?,?)",
                         (incident_id, category, severity, message, json.dumps(recovery), _now()))
        return {"incident_id": incident_id, "category": category, "severity": severity,
                "recovery": recovery, "status": "DIAGNOSED_NOT_REPAIRED"}

    @mcp.tool()
    def inspect_project(project_root: str, max_depth: int = 3, max_entries: int = 300) -> dict[str, Any]:
        """Read-only project structure and manifest inspection; does not read secrets or modify files."""
        root = _safe_project_root(project_root)
        max_depth = max(1, min(int(max_depth), 6))
        max_entries = max(20, min(int(max_entries), 1000))
        entries: list[dict[str, Any]] = []
        manifests = []
        count = 0
        for current, dirs, files in os.walk(root, topdown=True, followlinks=False):
            current_path = Path(current)
            depth = len(current_path.relative_to(root).parts)
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not (current_path / d).is_symlink())
            if depth >= max_depth:
                dirs[:] = []
            for filename in sorted(files):
                count += 1
                path = current_path / filename
                rel = path.relative_to(root).as_posix()
                entries.append({"path": rel, "kind": "file", "size_bytes": path.stat().st_size})
                if filename.lower() in {
                    "pyproject.toml", "requirements.txt", "package.json", "package-lock.json",
                    "pnpm-lock.yaml", "yarn.lock", "cargo.toml", "go.mod", "cmakelists.txt",
                    "pom.xml", "build.gradle", "dockerfile", "readme.md"
                }:
                    manifests.append(rel)
                if len(entries) >= max_entries:
                    break
            for dirname in dirs:
                entries.append({"path": (current_path / dirname).relative_to(root).as_posix(), "kind": "directory"})
                if len(entries) >= max_entries:
                    break
            if len(entries) >= max_entries:
                break
        return {"project_root": str(root), "entries": entries, "entry_count": len(entries),
                "truncated": count >= max_entries, "manifests": sorted(set(manifests)),
                "inspection": "READ_ONLY", "excluded_directories": sorted(SKIP_DIRS)}

    @mcp.tool()
    def manage_tool_inventory(action: str, tools: list[dict[str, Any]] | None = None,
                              requested_capability: str = "") -> dict[str, Any]:
        """Record/list installed tools or assess reuse; never installs, removes, or changes tools."""
        action = action.strip().lower()
        if action == "sync":
            for item in tools or []:
                name = str(item.get("name", "")).strip()
                if not name:
                    raise ValueError("Every inventory item requires a name.")
                values = (name, str(item.get("version", "UNKNOWN")),
                          str(item.get("purpose", "")), str(item.get("source", "UNKNOWN")),
                          str(item.get("status", "INSTALLED")), _now())
                with _db() as conn:
                    conn.execute(
                        """INSERT INTO tool_inventory VALUES(?,?,?,?,?,?)
                           ON CONFLICT(name) DO UPDATE SET version=excluded.version,
                           purpose=excluded.purpose,source=excluded.source,status=excluded.status,
                           updated_at=excluded.updated_at""", values)
            return {"status": "INVENTORY_UPDATED", "received": len(tools or [])}
        if action == "list":
            with _db() as conn:
                rows = conn.execute("SELECT * FROM tool_inventory ORDER BY name").fetchall()
            return {"count": len(rows), "tools": [dict(row) for row in rows]}
        if action == "evaluate":
            if not requested_capability.strip():
                raise ValueError("requested_capability is required for evaluate.")
            words = [w for w in requested_capability.casefold().split() if len(w) > 2]
            with _db() as conn:
                rows = conn.execute("SELECT * FROM tool_inventory WHERE status NOT IN ('REMOVED','DISABLED')").fetchall()
            matches = []
            for row in rows:
                haystack = f"{row['name']} {row['purpose']}".casefold()
                if any(word in haystack for word in words):
                    matches.append(dict(row))
            return {"decision": "REUSE_EXISTING" if matches else "REVIEW_BEFORE_INSTALL",
                    "requested_capability": requested_capability, "matches": matches,
                    "installation_performed": False,
                    "approval_required_for": ["paid tools", "admin/system-wide changes", "credential access", "external data transfer"]}
        raise ValueError("action must be sync, list, or evaluate.")

    @mcp.tool()
    def create_git_checkpoint(project_root: str, label: str) -> dict[str, Any]:
        """Record a clean Git commit as a rollback checkpoint; performs read-only Git inspection."""
        root = _safe_project_root(project_root)
        def git(*args: str) -> str:
            result = subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                                    text=True, timeout=15, check=False)
            if result.returncode:
                raise RuntimeError((result.stderr or result.stdout).strip() or "Git command failed.")
            return result.stdout.strip()
        sha = git("rev-parse", "HEAD")
        status = git("status", "--porcelain")
        if status:
            raise ValueError("Checkpoint blocked: working tree is not clean. Commit or safely preserve existing changes first.")
        checkpoint_id = "CP-" + uuid.uuid4().hex[:12].upper()
        with _db() as conn:
            conn.execute("INSERT INTO checkpoints VALUES(?,?,?,?,?)",
                         (checkpoint_id, str(root), label.strip() or checkpoint_id, sha, _now()))
        return {"checkpoint_id": checkpoint_id, "commit_sha": sha, "label": label,
                "status": "CHECKPOINT_RECORDED", "working_tree": "CLEAN",
                "rollback_execution": "NOT_PERFORMED"}

    @mcp.tool()
    def prepare_rollback(checkpoint_id: str, approval_phrase: str) -> dict[str, Any]:
        """Prepare (but never execute) a rollback command after an explicit per-checkpoint approval phrase."""
        with _db() as conn:
            row = conn.execute("SELECT * FROM checkpoints WHERE checkpoint_id=?", (checkpoint_id,)).fetchone()
        if row is None:
            raise ValueError("Unknown checkpoint_id.")
        expected = f"ROLLBACK {checkpoint_id}"
        if approval_phrase != expected:
            return {"status": "APPROVAL_REQUIRED", "required_phrase": expected,
                    "rollback_executed": False}
        root = Path(row["project_root"])
        command = ["git", "-C", str(root), "reset", "--hard", row["commit_sha"]]
        return {"status": "ROLLBACK_PLAN_READY", "checkpoint_id": checkpoint_id,
                "target_commit": row["commit_sha"], "command_for_connected_agent": command,
                "rollback_executed": False,
                "warning": "This discards tracked changes and commits after the checkpoint. Untracked files are not removed. Connected agent must show this plan and obtain user confirmation before execution."}

    @mcp.tool()
    def verify_evidence_bundle(project_root: str, checks: list[dict[str, Any]]) -> dict[str, Any]:
        """Independently validate evidence metadata, exit codes, and artifact existence/hashes."""
        root = _safe_project_root(project_root)
        if not checks:
            raise ValueError("At least one check is required.")
        results = []
        for index, check in enumerate(checks):
            command = str(check.get("command", "")).strip()
            timestamp = str(check.get("timestamp", "")).strip()
            exit_code = check.get("exit_code")
            artifact_paths = check.get("artifact_paths", [])
            issues = []
            if not command:
                issues.append("Missing command.")
            if not timestamp:
                issues.append("Missing execution timestamp.")
            if not isinstance(exit_code, int) or isinstance(exit_code, bool):
                issues.append("Missing or invalid exit_code.")
            elif exit_code != 0:
                issues.append(f"Command exit code was {exit_code}.")
            hashes = []
            for relative in artifact_paths:
                artifact = (root / str(relative)).resolve()
                if root not in artifact.parents or not artifact.is_file():
                    issues.append(f"Artifact missing or outside project root: {relative}")
                    continue
                digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
                hashes.append({"path": str(artifact.relative_to(root)), "sha256": digest,
                               "size_bytes": artifact.stat().st_size})
            if not artifact_paths:
                issues.append("No evidence artifact path supplied.")
            results.append({"check_index": index, "status": "EVIDENCE_VALID" if not issues else "EVIDENCE_INVALID",
                            "issues": issues, "artifact_hashes": hashes})
        valid = all(item["status"] == "EVIDENCE_VALID" for item in results)
        return {"status": "EVIDENCE_VALID" if valid else "EVIDENCE_INVALID",
                "verification_level": "ARTIFACT_AND_REPORT_CONSISTENCY_ONLY",
                "checks": results,
                "limitation": "This validates supplied metadata and files; it does not execute commands, prove who ran them, or replace real QA/runtime verification."}
