"""Provider-neutral Governance Engine run-record coordinator (stdlib only)."""
from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]

class GovernanceEngine:
    def __init__(self, config_path: str | Path | None = None):
        self.config_path = Path(config_path) if config_path else ROOT / "Engine" / "engine_config.json"
        self.config = json.loads(self.config_path.read_text(encoding="utf-8"))
        self.policy = self.config.get("policies", {})

    def new_run(self, task_id: str) -> dict:
        if not task_id or not task_id.strip():
            raise ValueError("task_id must be non-empty")
        return {
            "run_id": str(uuid4()),
            "task_id": task_id,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "finished_at": None,
            "status": "NOT VERIFIED",
            "checks": [],
            "engineer_sessions": [],
            "required_engineer_roles": [],
            "defects": [],
            "evidence": [],
            "limitations": []
        }

    def add_check(self, run: dict, check: dict) -> None:
        if not isinstance(check, dict) or not check.get("check_id"):
            raise ValueError("check must be an object with check_id")
        run["checks"].append(check)

    def add_session(self, run: dict, session: dict) -> None:
        from Agent.session_evidence import validate_session_evidence
        valid, reasons = validate_session_evidence(session)
        normalized = dict(session)
        normalized["evidence_valid"] = valid
        normalized["evidence_issues"] = reasons
        run["engineer_sessions"].append(normalized)

    def finalize(self, run: dict) -> dict:
        from Verification.gate import evaluate_run
        decision = evaluate_run(run, self.config)
        run["status"] = decision["status"]
        run["gate_reasons"] = decision["reasons"]
        run["finished_at"] = datetime.now(timezone.utc).isoformat()
        return run


# Backward-compatible alias for callers using the previous internal class name.
TestingEngine = GovernanceEngine
