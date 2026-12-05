"""Provider-neutral Governance Engine coordinator (stdlib only)."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = ROOT.parent


class GovernanceEngine:
    def __init__(self, config_path: str | Path | None = None):
        self.config_path = Path(config_path) if config_path else ROOT / "Engine" / "engine_config.json"
        self.config = json.loads(self.config_path.read_text(encoding="utf-8"))
        self.policy = self.config.get("policies", {})
        self.data_root = ROOT / self.config.get("paths", {}).get("data_root", "Data")

    def _checkpoint(self, run: dict) -> None:
        if self.config.get("engine", {}).get("persist_task_checkpoints", True):
            from Execution.run_store import RunStore
            RunStore(self.data_root).save(run)

    def resume_run(self, run_id: str) -> dict:
        """Load an existing run checkpoint; never redispatch work automatically."""
        from Execution.run_store import RunStore
        run = RunStore(self.data_root).load(run_id)
        run.setdefault("limitations", [])
        run.setdefault("recovery", {})
        return run

    def incomplete_runs(self) -> list[dict]:
        """List resumable non-terminal runs without claiming provider health."""
        from Execution.run_store import RunStore
        return RunStore(self.data_root).list_incomplete()

    def new_run(self, task_id: str) -> dict:
        if not task_id or not task_id.strip():
            raise ValueError("task_id must be non-empty")
        run = {
            "run_id": str(uuid4()), "task_id": task_id,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "finished_at": None, "status": "NOT VERIFIED", "checks": [],
            "engineer_sessions": [], "required_engineer_roles": [],
            "defects": [], "evidence": [], "limitations": [],
            "checkpoints": []
        }
        self._checkpoint(run)
        return run

    def select_engineers(self, task: dict, engineers_root: str | Path | None = None) -> dict:
        """Load the 35 capability profiles and rank relevant roles; never claims dispatch."""
        root = Path(engineers_root).resolve() if engineers_root else PROJECT_ROOT / "Engineering Team"
        profiles = []
        for folder in sorted(root.iterdir()):
            profile_path = folder / "CAPABILITY_PROFILE.json"
            if folder.is_dir() and profile_path.is_file():
                profile = json.loads(profile_path.read_text(encoding="utf-8"))
                if profile.get("engineer") != folder.name:
                    raise ValueError(f"Engineer profile identity mismatch: {folder.name}")
                profiles.append({
                    "name": folder.name, "profile_id": profile.get("profile_id"),
                    "domain_summary": profile.get("domain_summary", ""),
                    "task_keywords": profile.get("task_keywords", []),
                    "capabilities": profile.get("capabilities", []),
                    "verification_focus": profile.get("verification_focus", [])
                })
        if len(profiles) != 35:
            raise ValueError(f"Expected exactly 35 Engineer profiles; found {len(profiles)}")
        selector_path = root / "role_selector.py"
        if not selector_path.is_file():
            raise FileNotFoundError(f"Missing capability selector: {selector_path}")
        spec = importlib.util.spec_from_file_location("engineering_role_selector", selector_path)
        if spec is None or spec.loader is None:
            raise RuntimeError("Unable to load Engineer role selector")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.rank_engineers(task, profiles)

    def plan_recovery(self, task: dict, strategies: list[dict], *, blocker: str | None = None) -> dict:
        """Return an untried alternative; approval and real execution remain host responsibilities."""
        from Intelligence.recovery import FailureMemory, plan_recovery
        data_root = ROOT / self.config.get("paths", {}).get("data_root", "Data")
        memory = FailureMemory(data_root / "failure-memory.jsonl")
        max_attempts = int(self.config.get("recovery", {}).get("max_attempts", 3))
        return plan_recovery(task, strategies, memory, max_attempts=max_attempts, blocker=blocker)

    def record_failed_strategy(self, task: dict, strategy_id: str, reason: str,
                               *, approach: str | None = None,
                               error_category: str = "execution_failure") -> dict:
        """Persist sanitized failure metadata so an identical strategy is not proposed again."""
        from Intelligence.recovery import FailureMemory
        data_root = ROOT / self.config.get("paths", {}).get("data_root", "Data")
        return FailureMemory(data_root / "failure-memory.jsonl").record_failure(
            task, strategy_id, reason, approach=approach, error_category=error_category
        )

    def add_check(self, run: dict, check: dict) -> None:
        if not isinstance(check, dict) or not check.get("check_id"):
            raise ValueError("check must be an object with check_id")
        run["checks"].append(check)
        run.setdefault("checkpoints", []).append({
            "phase": "CHECK_RECORDED",
            "check_id": check["check_id"],
            "recorded_at": datetime.now(timezone.utc).isoformat(),
        })
        self._checkpoint(run)

    def add_session(self, run: dict, session: dict) -> None:
        from Agent.session_evidence import validate_session_evidence
        valid, reasons = validate_session_evidence(session)
        normalized = dict(session)
        normalized["evidence_valid"] = valid
        normalized["evidence_issues"] = reasons
        run["engineer_sessions"].append(normalized)
        run.setdefault("checkpoints", []).append({
            "phase": "SESSION_EVIDENCE_RECORDED",
            "role_id": normalized.get("role_id"),
            "runtime_session_id": normalized.get("runtime_session_id"),
            "recorded_at": datetime.now(timezone.utc).isoformat(),
        })
        self._checkpoint(run)

    def autonomous_self_check(self, workspace_root: str | Path | None = None) -> dict:
        """Run real provider discovery, handshake and two-session smoke verification."""
        from Engine.autonomous_controller import AutonomousGovernanceController
        controller = AutonomousGovernanceController(
            workspace_root or PROJECT_ROOT,
            timeout_seconds=int(self.config.get("engine", {}).get("default_timeout_seconds", 300)),
        )
        return controller.self_check()

    def assess_selected_engineers(self, task: dict, workspace_root: str | Path | None = None) -> dict:
        """Evaluate all profiles and dispatch only Governance-selected Engineers."""
        from Engine.autonomous_controller import AutonomousGovernanceController
        controller = AutonomousGovernanceController(
            workspace_root or PROJECT_ROOT,
            timeout_seconds=int(self.config.get("engine", {}).get("default_timeout_seconds", 300)),
        )
        return controller.assess_selected_engineers(task)

    def assess_all_engineers(self, task: dict, workspace_root: str | Path | None = None) -> dict:
        """Backward-compatible alias; ordinary task execution uses selective activation."""
        return self.assess_selected_engineers(task, workspace_root)

    def finalize(self, run: dict) -> dict:
        from Verification.gate import evaluate_run
        decision = evaluate_run(run, self.config)
        run["status"] = decision["status"]
        run["gate_reasons"] = decision["reasons"]
        run["finished_at"] = datetime.now(timezone.utc).isoformat()
        run.setdefault("checkpoints", []).append({
            "phase": "FINAL_GATE",
            "status": run["status"],
            "recorded_at": run["finished_at"],
        })
        self._checkpoint(run)
        return run
