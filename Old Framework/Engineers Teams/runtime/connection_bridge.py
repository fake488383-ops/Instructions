"""Real-session Connection Bridge; never treats mocks or local role labels as dispatch."""
from __future__ import annotations
import time
from pathlib import Path
from typing import Any

class BridgeError(RuntimeError):
    pass

class ConnectionBridge:
    def __init__(self, adapter: Any, *, max_retries: int = 3, timeout_seconds: int = 90):
        self.adapter = adapter
        self.max_retries = max(1, min(int(max_retries), 3))
        self.timeout_seconds = max(5, int(timeout_seconds))

    def handshake(self) -> dict[str, Any]:
        result = self.adapter.probe()
        if not isinstance(result, dict):
            raise BridgeError("Adapter probe must return an object")
        required = ("connected", "supports_independent_sessions", "supports_dispatch", "supports_wait", "supports_output_retrieval")
        missing = [key for key in required if key not in result]
        if missing:
            raise BridgeError("Adapter probe omitted capability fields: " + ", ".join(missing))
        if not result["connected"]:
            raise BridgeError(str(result.get("reason", "Host connection probe failed")))
        unsupported = [key for key in required[1:] if result.get(key) is not True]
        if unsupported:
            raise BridgeError("Host lacks required capabilities: " + ", ".join(unsupported))
        return result

    def verify_engineer(self, name: str, folder: Path) -> dict[str, Any]:
        charter, profile = folder / "ENGINEER.md", folder / "CAPABILITY_PROFILE.json"
        if not charter.is_file() or not profile.is_file():
            return {"engineer": name, "status": "BLOCKED", "attempts": 0, "reason": "Engineer charter or capability profile is missing."}
        task = {
            "kind": "framework_readiness_check",
            "engineer": name,
            "instructions": (
                "This is a read-only readiness check. Read the supplied complete ENGINEER.md and "
                "CAPABILITY_PROFILE.json. Do not modify files, run product commands, or claim work. "
                "Return a structured result with engineer_name, charter_read, profile_read, "
                "domain_understood, status (PASS only if all four are true), and concise evidence."
            ),
            "charter_path": str(charter), "profile_path": str(profile),
            "charter_content": charter.read_text(encoding="utf-8"),
            "profile_content": profile.read_text(encoding="utf-8"),
        }
        last_error = "No attempt made"
        for attempt in range(1, self.max_retries + 1):
            try:
                dispatched = self.adapter.dispatch(task, engineer=name)
                if not isinstance(dispatched, dict) or not dispatched.get("session_id"):
                    raise BridgeError("Dispatch returned no real session_id")
                session_id = str(dispatched["session_id"])
                if dispatched.get("simulated") is True or dispatched.get("dry_run") is True:
                    raise BridgeError("Simulated/dry-run dispatch is not valid evidence")
                waited = self.adapter.wait(session_id, timeout_seconds=self.timeout_seconds)
                if not isinstance(waited, dict) or waited.get("completed") is not True:
                    raise BridgeError("Session did not reach a verified completed state")
                output = self.adapter.get_output(session_id)
                if not isinstance(output, dict):
                    raise BridgeError("Session output is not a structured object")
                checks = all(output.get(key) is True for key in ("charter_read", "profile_read", "domain_understood"))
                passed = output.get("status") == "PASS" and output.get("engineer_name") == name and checks
                return {"engineer": name, "status": "PASS" if passed else "FAIL", "session_id": session_id,
                        "attempt": attempt, "completed": True, "output_retrieved": True,
                        "evidence": output.get("evidence", ""),
                        "reason": None if passed else "Returned output did not satisfy the role-readiness contract."}
            except Exception as exc:
                last_error = f"{type(exc).__name__}: {exc}"
                if attempt < self.max_retries:
                    time.sleep(min(attempt, 2))
        return {"engineer": name, "status": "BLOCKED", "attempts": self.max_retries,
                "completed": False, "output_retrieved": False, "reason": last_error}

    def verify_all(self, engineers_root: Path) -> dict[str, Any]:
        folders = sorted(p for p in engineers_root.iterdir() if p.is_dir() and (p / "ENGINEER.md").is_file())
        results = [self.verify_engineer(folder.name, folder) for folder in folders]
        session_ids = [item.get("session_id") for item in results if item.get("session_id")]
        duplicates = sorted({sid for sid in session_ids if session_ids.count(sid) > 1})
        if duplicates:
            for item in results:
                if item.get("session_id") in duplicates:
                    item["status"] = "BLOCKED"
                    item["reason"] = "Provider reused a session ID across Engineer checks."
        passed = sum(item["status"] == "PASS" for item in results)
        return {"status": "PASS" if len(results) == 27 and passed == 27 and not duplicates else "BLOCKED",
                "expected_engineers": 27, "dispatched_sessions": len(session_ids), "duplicate_session_ids": duplicates,
                "passed": passed, "total": len(results), "results": results}
