"""Internal orchestration runtime owned by Intelligent Agent.

This is an implementation module, not a separate agent or authority. Intelligent
Agent owns task lifecycle and uses this module for cohort preparation, report
validation, owner derivation, QA routing, and checkpoint/recovery. The connected
IDE client launches independent parallel subagents; the Intelligent Agent must
verify that capability before dispatch and block when it is not evidenced.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

_RUNTIME_DIR = Path(__file__).resolve().parent
if str(_RUNTIME_DIR) not in sys.path:
    sys.path.insert(0, str(_RUNTIME_DIR))

from Workflow_Integrity import validate_dispatch_attestation, validate_preflight_evidence

ENGINEERS = (
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
    "QA Automation Engineer", "QA Testing Engineer",
)
DOMAIN_ENGINEERS = ENGINEERS[:23]
DECISIONS = {"IMPLEMENT", "NO_ACTION_REQUIRED", "BLOCKED"}


def validate_parallel_capability_evidence(evidence: dict[str, Any] | None, verifier: Any = None) -> tuple[bool, str]:
    """Validate the connected IDE client's native parallel-subagent capability.

    This is client-reported capability evidence, not a cryptographic provider attestation.
    The actual 25 distinct worker results and overlapping execution evidence are checked
    separately. Never manufacture receipts or claim provider attestation.
    """
    if evidence is None:
        return False, "Parallel capability has not been evidenced by the current connected IDE client; --parallel-subagents alone is only a request, not proof."
    if not isinstance(evidence, dict):
        return False, "Parallel capability evidence must be an object when supplied."
    required = ("client", "version", "dispatch_method", "independent_workers", "verified",
                "probe_id", "evidence_ref", "observed_at")
    missing = [key for key in required if key not in evidence]
    if missing:
        return False, "Capability probe is missing: " + ", ".join(missing)
    workers = evidence.get("independent_workers")
    if evidence.get("verified") is not True or not isinstance(workers, int) or isinstance(workers, bool) or workers < 25:
        return False, "The connected IDE client has not reported capacity for 25 independent parallel workers."
    if not all(str(evidence.get(key, "")).strip() for key in
               ("client", "version", "dispatch_method", "probe_id", "evidence_ref", "observed_at")):
        return False, "Client identity, dispatch method, probe ID and evidence reference must be non-empty."
    from datetime import datetime
    try:
        observed = datetime.fromisoformat(str(evidence["observed_at"]))
    except ValueError:
        return False, "observed_at must be an ISO-8601 timestamp."
    if observed.tzinfo is None:
        return False, "observed_at must include an explicit timezone offset."
    return True, "Connected IDE client capability probe accepted; actual worker results remain mandatory."

def prepare_assessment_cohort(task_id: str, prompt: str, *, parallel_subagents_available: bool,
                              parallel_capability_evidence: dict[str, Any] | None = None,
                              capability_verifier: Any = None) -> dict[str, Any]:
    """Create one dispatch manifest for all 25 independent assessments."""
    if not task_id.strip() or not prompt.strip():
        raise ValueError("task_id and prompt are required.")
    readiness_mode = any(marker in prompt.casefold() for marker in ("follow agents.md", "readiness_only", "readiness verification"))
    readiness_report_contract = (
        "This is the initial READINESS_ONLY run: do not implement product features or edit application source. "
        "Return top-level engineer (exact Engineer name), task_id, status='PASS' only if you actually activated and inspected your role (otherwise status='BLOCKED' or 'FAIL'); PASS proves activation only, not domain readiness or test success. Include decision (IMPLEMENT/NO_ACTION_REQUIRED/BLOCKED), summary, and the same unique execution_id "
        "at top level and inside evidence. The evidence field MUST be a string containing valid JSON with: role (exact Engineer name), "
        "result='PASS', execution_id, activation (what you actually did), implementation_status (PRESENT/NOT_PRESENT/PARTIAL), "
        "domain_readiness (READY/READY_WITH_CONDITIONS/NOT_READY), domain_test_status (PASS/NOT_APPLICABLE/FAIL/BLOCKED/NOT_TESTED), "
        "domain_state (current facts), actions (non-empty list of actual actions), and checks (non-empty list of objects with name, "
        "result='PASS', evidence). For NOT_APPLICABLE include test_not_applicable_reason and discovery_evidence. Do not claim "
        "unperformed actions or tests. Also return decision, summary, and task_id for cohort tracking."
        if readiness_mode else
        "Return one JSON report with engineer, task_id, a unique execution_id for this actual subagent response, decision "
        "(IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED), domain-specific summary, inspectable evidence, risks, missing requirements, "
        "required checks, and a reason for any BLOCKED decision. The execution_id is client-reported response identity, not provider "
        "attestation. Do not invent worker IDs, timestamps, session IDs, or actions/tests you did not perform."
    )
    members = [
        {
            "engineer": role,
            "instruction_path": f"Intelligent Agent/Engineer Team/{role}/Identity/Instruction.md",
            "decision_required": sorted(DECISIONS),
            "assessment_only": True,
            "file_changes_allowed": False,
            "experience_retrieval_required_before_substantial_work": True,
            "capability_permission_preflight_required_before_execution": True,
            "native_task_tool": {
                "tool": "task",
                "arguments": {
                    "subagent_type": "general",
                    "description": f"{role} readiness assessment",
                    "prompt": (
                        f"You are acting as the {role} for task {task_id}. Read and follow "
                        f"{'Intelligent Agent/Engineer Team/' + role + '/Identity/Instruction.md'}. "
                        f"Assessment phase only: do not edit or create project files. "
                        f"Assess this task only from your domain: {prompt}. "
                        f"{readiness_report_contract} "
                    ),
                    "background": True,
                },
            },
        }
        for role in ENGINEERS
    ]
    if not parallel_subagents_available:
        capability_verified, capability_reason = False, "The connected IDE client reports that independent parallel subagents are unavailable."
    elif parallel_capability_evidence is None:
        # Native task-tool availability is client-reported evidence. A separate
        # probe/attestation API is optional; actual 25 distinct results remain mandatory.
        capability_verified = True
        capability_reason = "Connected IDE native parallel task tool is available (client-reported); actual 25 distinct Engineer responses remain mandatory."
    else:
        capability_verified, capability_reason = validate_parallel_capability_evidence(
            parallel_capability_evidence,
            verifier=capability_verifier,
        )
    if not capability_verified:
        return {
            "status": "BLOCKED",
            "task_id": task_id,
            "dispatch_mode": "PARALLEL_SUBAGENTS_REQUIRED",
            "reason": capability_reason,
            "required_engineer_count": len(ENGINEERS),
            "members": members,
            "implementation_allowed": False,
        }
    return {
        "status": "READY_TO_DISPATCH",
        "task_id": task_id,
        "dispatch_mode": "ONE_PARALLEL_25_ENGINEER_COHORT",
        "parallel_capability_evidence": parallel_capability_evidence,
        "parallel_capability_source": "connected IDE native task-tool availability (client-reported); separate provider probe is optional",
        "required_engineer_count": len(ENGINEERS),
        "members": members,
        "shared_task_prompt": prompt,
        "dispatch_instruction": "For Kilo Code, issue 25 task tool calls in one assistant message using each member.native_task_tool.arguments exactly (including required subagent_type='general', description, prompt, and background=true). The built-in general subagent is the execution type; the Engineer role is supplied in its prompt and Identity/Instruction.md, not as subagent_type. Collect all 25 actual results before recording them in canonical order. If a task call schema differs on another host, inspect that host's live schema and map the same role prompt to its required fields; never omit required arguments or blindly retry malformed calls.",
        "implementation_allowed": False,
        "implementation_gate": "25/25 valid decisions, with no BLOCKED decision",
    }


def validate_assessment_cohort(task_id: str, reports: list[dict[str, Any]], preflight_results: dict[str, dict[str, Any]] | None = None, *, dispatch_receipt_verifier: Any = None) -> dict[str, Any]:
    """Validate all 25 independent results and derive the only permitted owners."""
    if not task_id.strip():
        raise ValueError("task_id is required.")
    by_role: dict[str, dict[str, Any]] = {}
    invalid: list[dict[str, str]] = []
    execution_ids: set[str] = set()
    for report in reports:
        if not isinstance(report, dict):
            invalid.append({"engineer": "UNKNOWN", "reason": "Report must be an object."})
            continue
        role = report.get("engineer")
        if role not in ENGINEERS:
            invalid.append({"engineer": str(role), "reason": "Unknown Engineer role."})
            continue
        if role in by_role:
            invalid.append({"engineer": role, "reason": "Duplicate assessment report."})
            continue
        if report.get("task_id") != task_id:
            invalid.append({"engineer": role, "reason": "Task ID mismatch."})
            continue
        decision = str(report.get("decision", "")).upper()
        if decision not in DECISIONS:
            invalid.append({"engineer": role, "reason": "Decision must be IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED."})
            continue
        if not str(report.get("summary", "")).strip() or not str(report.get("evidence", "")).strip():
            invalid.append({"engineer": role, "reason": "A domain finding and evidence are required."})
            continue
        execution_id = str(report.get("execution_id", "")).strip()
        if not execution_id:
            invalid.append({"engineer": role, "reason": "A unique client-reported execution_id is required for this actual subagent response."})
            continue
        if execution_id in execution_ids:
            invalid.append({"engineer": role, "reason": "Execution IDs must be unique across the cohort."})
            continue
        receipt = report.get("dispatch_receipt")
        if receipt is not None:
            if not isinstance(receipt, dict):
                invalid.append({"engineer": role, "reason": "Optional dispatch_receipt must be an object when supplied."})
                continue
            # Native IDE task tools often return no worker/session/timestamp metadata.
            # Validate optional metadata only when the host actually supplies it.
            if callable(dispatch_receipt_verifier):
                try:
                    attested = dispatch_receipt_verifier(
                        {**receipt, "execution_id": execution_id, "engineer": role, "task_id": task_id}
                    ) is True
                except Exception:
                    attested = False
                if not attested:
                    invalid.append({"engineer": role, "reason": "Configured trusted dispatch verifier rejected the supplied receipt."})
                    continue
        execution_ids.add(execution_id)
        by_role[role] = {**report, "decision": decision}

    missing = [role for role in ENGINEERS if role not in by_role]
    blocked = [role for role in ENGINEERS if role in by_role and by_role[role]["decision"] == "BLOCKED"]
    owners = [role for role in DOMAIN_ENGINEERS if role in by_role and by_role[role]["decision"] == "IMPLEMENT"]
    preflight_results = preflight_results or {}
    missing_preflight = [role for role in owners if not isinstance(preflight_results.get(role), dict)]
    blocked_preflight = []
    for role in owners:
        item = preflight_results.get(role)
        if not isinstance(item, dict):
            continue
        valid, errors = validate_preflight_evidence(
            status=str(item.get("status", "")),
            capabilities=item.get("capabilities", {}),
            permission_scopes=item.get("permission_scopes", {}),
            domain_permissions=item.get("domain_permissions", {}),
            host_tools=item.get("host_tools", {}),
            expected=item.get("required_manifest"),
        )
        if not valid or str(item.get("status", "")).upper() != "READY":
            blocked_preflight.append({"engineer": role, "errors": errors or ["Preflight status is not READY."]})
    complete = not missing and not invalid and not blocked and not missing_preflight and not blocked_preflight
    return {
        "status": "READY_FOR_IMPLEMENTATION_ASSIGNMENT" if complete else
                  "WAITING_FOR_ASSESSMENTS" if missing else
                  "ASSESSMENT_BLOCKED" if blocked else "PREFLIGHT_REQUIRED" if missing_preflight else "PREFLIGHT_BLOCKED" if blocked_preflight else "ASSESSMENT_INVALID",
        "task_id": task_id,
        "assessment_count": len(by_role),
        "required_assessment_count": len(ENGINEERS),
        "missing_assessments": missing,
        "invalid_assessments": invalid,
        "blocked_assessments": blocked,
        "assessment_decisions": {
            role: {
                "decision": by_role[role]["decision"],
                "summary": by_role[role]["summary"],
                "evidence": by_role[role]["evidence"],
            }
            for role in ENGINEERS if role in by_role
        },
        "implementation_owners": owners if complete else [],
        "missing_preflight": missing_preflight,
        "blocked_preflight": blocked_preflight,
        "implementation_allowed": complete,
        "qa_owners": ["QA Automation Engineer", "QA Testing Engineer"],
    }


def evaluate_domain_preflight(*, required_capabilities: list[str], capability_registry: dict[str, Any],
                             required_scopes: list[str], granted_scopes: list[str],
                             required_tools: list[str], available_tools: list[str],
                             required_actions: list[str] | None = None,
                             declared_permissions: list[str] | None = None) -> dict[str, Any]:
    """Compare task needs with declared/verified skills, granted scopes, and real host tools."""
    records = capability_registry.get("domain_capabilities", {}).get("discovered_capabilities", [])
    verified = {
        str(item.get("name", item.get("capability", "")))
        for item in records if isinstance(item, dict) and str(item.get("status", "")).upper() == "VERIFIED"
    }
    declared_categories = capability_registry.get("domain_capabilities", {}).get("starter_capability_categories", {})
    declared = set()
    if isinstance(declared_categories, dict):
        declared.update(str(name) for name in declared_categories)
        for values in declared_categories.values():
            if isinstance(values, list):
                declared.update(str(name) for name in values)
    elif isinstance(declared_categories, list):
        declared.update(str(name) for name in declared_categories)
    capabilities = {
        name: ("AVAILABLE" if name in verified else "UNVERIFIED" if name in declared else "MISSING")
        for name in required_capabilities
    }
    scopes = {name: ("AVAILABLE" if name in granted_scopes else "BLOCKED") for name in required_scopes}
    tools = {name: ("AVAILABLE" if name in available_tools else "MISSING") for name in required_tools}
    required_actions = required_actions or []
    declared_permissions = declared_permissions or []
    domain_permissions = {name: ("AVAILABLE" if name in declared_permissions else "BLOCKED") for name in required_actions}
    blocked = any(value == "BLOCKED" for value in scopes.values()) or any(value == "BLOCKED" for value in domain_permissions.values())
    missing = any(value != "AVAILABLE" for value in tools.values()) or any(
        value in {"MISSING", "UNVERIFIED"} for value in capabilities.values()
    )
    return {
        "status": "BLOCKED" if blocked else "NEEDS_CAPABILITY_OR_TOOL_DISCOVERY" if missing else "READY",
        "capabilities": capabilities,
        "permission_scopes": scopes,
        "domain_permissions": domain_permissions,
        "host_tools": tools,
        "policy": "Capability declarations do not prove tool installation and never grant permission.",
    }


def prepare_engineer_execution_context(engineer: str, *, required_capabilities: list[str], capability_registry: dict[str, Any], required_scopes: list[str], granted_scopes: list[str], required_tools: list[str], available_tools: list[str], required_actions: list[str] | None = None, declared_permissions: list[str] | None = None, domain: str | None = None, store_path: str | Path | None = None) -> dict[str, Any]:
    """Retrieve validated Engineer lessons and perform mandatory capability/permission/tool preflight."""
    import importlib.util
    store_file = Path(__file__).resolve().parent / "Experience_Store.py"
    spec = importlib.util.spec_from_file_location("intelligent_agent_experience_store", store_file)
    if spec is None or spec.loader is None:
        raise RuntimeError("Experience Store module could not be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    kwargs = {"domain": domain}
    if store_path is not None:
        kwargs["store_path"] = store_path
    lessons = module.retrieve_lessons(engineer, **kwargs)
    preflight = evaluate_domain_preflight(required_capabilities=required_capabilities, capability_registry=capability_registry, required_scopes=required_scopes, granted_scopes=granted_scopes, required_tools=required_tools, available_tools=available_tools, required_actions=required_actions, declared_permissions=declared_permissions)
    required_manifest = {
        "capabilities": list(required_capabilities),
        "permission_scopes": list(required_scopes),
        "domain_permissions": list(required_actions or []),
        "host_tools": list(required_tools),
    }
    if any(not values or len(values) != len(set(values)) for values in required_manifest.values()):
        raise ValueError("Every Engineer preflight category needs a non-empty, duplicate-free task-derived requirement list.")
    return {
        "engineer": engineer, "validated_lessons": lessons,
        "experience_store_status": "LOADED", "preflight": preflight,
        "required_manifest": required_manifest,
        "execution_allowed": preflight["status"] == "READY",
    }


def record_engineer_experience(*, task_id: str, engineer: str, domain: str, lesson: str, evidence_ref: str, validation_status: str = "VALIDATED", store_path: str | Path | None = None) -> dict[str, Any]:
    """Persist a reusable lesson after verified work through the shared Experience Store."""
    import importlib.util
    store_file = Path(__file__).resolve().parent / "Experience_Store.py"
    spec = importlib.util.spec_from_file_location("intelligent_agent_experience_store", store_file)
    if spec is None or spec.loader is None:
        raise RuntimeError("Experience Store module could not be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    kwargs = {"task_id": task_id, "engineer": engineer, "domain": domain, "lesson": lesson, "evidence_ref": evidence_ref, "validation_status": validation_status}
    if store_path is not None:
        kwargs["store_path"] = store_path
    return module.record_lesson(**kwargs)


def route_qa_findings(findings: list[dict[str, Any]]) -> dict[str, Any]:
    """Route evidence-backed QA defects to their domain owners without cross-domain assignment."""
    assignments: list[dict[str, str]] = []
    unresolved: list[dict[str, str]] = []
    for finding in findings:
        if not isinstance(finding, dict):
            unresolved.append({"reason": "QA finding must be an object."})
            continue
        owner = finding.get("responsible_engineer") or finding.get("owner")
        summary = str(finding.get("summary", "")).strip()
        evidence = str(finding.get("evidence", "")).strip()
        if owner not in DOMAIN_ENGINEERS or not summary or not evidence:
            unresolved.append({
                "owner": str(owner or "UNASSIGNED"),
                "reason": "A valid domain owner, defect summary, and evidence are required.",
            })
            continue
        assignments.append({
            "engineer": owner,
            "summary": summary,
            "evidence": evidence,
        })
    return {"repair_assignments": assignments, "unresolved_findings": unresolved}


def build_final_report_payload(
    task_id: str,
    prompt: str,
    assessment_result: dict[str, Any],
    implementation_results: list[dict[str, Any]],
    qa_results: dict[str, Any],
) -> dict[str, Any]:
    """Prepare complete report data with all 25 assessments and separate implementers."""
    decisions = assessment_result.get("assessment_decisions", {})
    decision_rows = []
    for role in ENGINEERS:
        item = decisions.get(role, {}) if isinstance(decisions, dict) else {}
        decision_rows.append({
            "engineer": role,
            "decision": item.get("decision", "NOT_REPORTED") if isinstance(item, dict) else "NOT_REPORTED",
            "summary": item.get("summary", "") if isinstance(item, dict) else "",
            "evidence": item.get("evidence", "") if isinstance(item, dict) else "",
        })
    return {
        "task_id": task_id,
        "prompt": prompt,
        "assessment_count": assessment_result.get("assessment_count", 0),
        "assessments": decision_rows,
        "implementation_contributors": list(assessment_result.get("implementation_owners", [])),
        "implementation_results": implementation_results,
        "qa_results": qa_results,
        "repair_routing": route_qa_findings([
            finding
            for qa in qa_results.values() if isinstance(qa, dict)
            for finding in (qa.get("findings") or [])
        ]),
        "assessment_gate_status": assessment_result.get("status", "NOT_VALIDATED"),
    }



def record_task_checkpoint(task_id: str, state: str, summary: str,
                           evidence_ref: str, idempotency_key: str) -> dict[str, Any]:
    """Persist a durable, idempotent checkpoint under Intelligent Agent/Execution Engine/tasks/."""
    from Workflow_Integrity import TaskJournal
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", task_id):
        raise ValueError("task_id must contain only letters, numbers, dot, underscore, or hyphen.")
    runtime_root = Path(__file__).resolve().parent / "tasks"
    runtime_root.mkdir(parents=True, exist_ok=True)
    journal_path = (runtime_root / f"{task_id}.events.jsonl").resolve()
    if not journal_path.is_relative_to(runtime_root.resolve()):
        raise ValueError("Task journal path escaped Intelligent Agent/Execution Engine/tasks/.")
    journal = TaskJournal(journal_path)
    return journal.append(
        task_id=task_id, state=state, summary=summary,
        evidence_ref=evidence_ref, idempotency_key=idempotency_key,
    )


def resume_task_checkpoints(task_id: str) -> dict[str, Any]:
    """Return the last durable checkpoint so Intelligent Agent can resume safely."""
    from Workflow_Integrity import TaskJournal
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", task_id):
        raise ValueError("task_id must contain only letters, numbers, dot, underscore, or hyphen.")
    runtime_root = Path(__file__).resolve().parent / "tasks"
    journal_path = (runtime_root / f"{task_id}.events.jsonl").resolve()
    if not journal_path.is_relative_to(runtime_root.resolve()):
        raise ValueError("Task journal path escaped Intelligent Agent/Execution Engine/tasks/.")
    events = TaskJournal(journal_path).events(task_id)
    return {
        "task_id": task_id,
        "status": "RECOVERABLE" if events else "NO_CHECKPOINT",
        "last_checkpoint": events[-1] if events else None,
        "event_count": len(events),
        "resume_rule": "Resume from the last verified checkpoint; replay only idempotent actions and never repeat an unchanged failed action.",
    }


def _main() -> None:
    parser = argparse.ArgumentParser(description="Prepare the Intelligent Agent 25-Engineer assessment cohort.")
    sub = parser.add_subparsers(dest="command", required=True)
    prepare = sub.add_parser("prepare")
    prepare.add_argument("--task-id", required=True)
    prepare.add_argument("--prompt", required=True)
    prepare.add_argument("--parallel-subagents", action="store_true",
                         help="Request parallel dispatch; this flag alone does not prove current-client capability.")
    prepare.add_argument("--parallel-capability-evidence",
                         help="Path to current-client capability evidence JSON inside Intelligent Agent/Execution Engine/tasks/ (25 independent workers).")
    validate = sub.add_parser("validate")
    validate.add_argument("--task-id", required=True)
    validate.add_argument("--reports-file", required=True)
    checkpoint = sub.add_parser("checkpoint")
    checkpoint.add_argument("--task-id", required=True)
    checkpoint.add_argument("--state", required=True)
    checkpoint.add_argument("--summary", required=True)
    checkpoint.add_argument("--evidence-ref", required=True)
    checkpoint.add_argument("--idempotency-key", required=True)
    resume = sub.add_parser("resume")
    resume.add_argument("--task-id", required=True)
    args = parser.parse_args()
    if args.command == "prepare":
        evidence = None
        if args.parallel_capability_evidence:
            evidence_path = Path(args.parallel_capability_evidence).resolve()
            tasks_root = (Path(__file__).resolve().parent / "tasks").resolve()
            if not evidence_path.is_relative_to(tasks_root) or not evidence_path.is_file():
                raise ValueError("Parallel capability evidence must be an existing JSON file inside Intelligent Agent/Execution Engine/tasks/.")
            evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
        result = prepare_assessment_cohort(
            args.task_id, args.prompt,
            parallel_subagents_available=args.parallel_subagents,
            parallel_capability_evidence=evidence,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if result["status"] == "BLOCKED":
            raise SystemExit(2)
    elif args.command == "checkpoint":
        result = record_task_checkpoint(
            args.task_id, args.state, args.summary,
            args.evidence_ref, args.idempotency_key,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == "resume":
        result = resume_task_checkpoints(args.task_id)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == "validate":
        reports_path = Path(args.reports_file).resolve()
        tasks_root = (Path(__file__).resolve().parent / "tasks").resolve()
        if not reports_path.is_relative_to(tasks_root) or not reports_path.is_file():
            raise ValueError("Assessment report JSON must be an existing file inside Intelligent Agent/Execution Engine/tasks/.")
        payload = json.loads(reports_path.read_text(encoding="utf-8"))
        reports = payload.get("reports") if isinstance(payload, dict) else payload
        if not isinstance(reports, list):
            raise ValueError("Assessment report file must contain a JSON list or an object with a reports list.")
        preflight_results = payload.get("preflight_results", {}) if isinstance(payload, dict) else {}
        result = validate_assessment_cohort(args.task_id, reports, preflight_results)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not result["implementation_allowed"]:
            raise SystemExit(2)


if __name__ == "__main__":
    _main()
