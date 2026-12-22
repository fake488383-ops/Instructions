"""QA Testing Engineer runtime contracts, permission checks, execution evidence and reporting."""
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "Governance" / "Configuration.json"
PERMISSIONS_PATH = ROOT / "Governance" / "Permissions.json"
CAPABILITIES_PATH = ROOT / "Identity" / "Capabilities.json"
INSTRUCTION_PATH = ROOT / "Identity" / "Instruction.md"
KNOWLEDGE_PATH = ROOT / "Knowledge"
LOGS_PATH = ROOT / "Logs"
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "NO_CHANGE", "PARTIAL"}


def _load(path):
    """Load a JSON file from an exact, case-sensitive project path."""
    target = Path(path)
    if not target.is_absolute():
        target = ROOT / target
    return json.loads(target.read_text(encoding="utf-8"))


def _has_items(value):
    return isinstance(value, list) and bool(value)


def _validate_configuration(config):
    if not config.get("enabled", False):
        raise RuntimeError("QA Testing Engineer is disabled")
    if config.get("autonomy") != "FULL_DOMAIN_AUTONOMY":
        raise RuntimeError("QA Testing Engineer autonomy is not configured")
    if config.get("verification", {}).get("evidence_required") is not True:
        raise RuntimeError("Evidence requirement cannot be disabled")
    expected = {
        "autonomy_and_skills": "Identity/Capabilities.json",
        "authorized_actions_and_boundaries": "Governance/Permissions.json",
        "operating_instructions": "Identity/Instruction.md",
        "runtime_contract_and_evidence_gate": "Runtime/Engine.py",
    }
    source_of_truth = config.get("source_of_truth", {})
    for key, filename in expected.items():
        if source_of_truth.get(key) != filename:
            raise RuntimeError("Configuration source-of-truth mismatch: " + key)
    testing = config.get("testing", {})
    if testing.get("enabled") is not True or testing.get("discovery") != "AUTO_DISCOVER_ENGINE_OWNED_TESTS" or testing.get("selection") != "FULL_ENGINEER_SUITE" or testing.get("runner") != "PYTHON_PYTEST":
        raise RuntimeError("Autonomous testing configuration is incomplete or unsafe")
    registry = config.get("capability_activation", {}).get("registry", {})
    registry_requirements = {
        "source": "Identity/Capabilities.json:domain_capabilities.discovered_capabilities",
        "writer": "Runtime/Engine.py:register_discovered_capability",
        "retrieval": "Runtime/Engine.py:get_verified_capabilities",
        "persist_discovered_capabilities": True,
        "reuse_verified_capabilities_in_task_assessment": True,
        "verified_requires_validation_evidence": True,
        "unverified_capabilities_must_not_be_treated_as_verified": True,
        "atomic_write_and_preserve_existing_registry_on_failure": True,
        "duplicate_detection": True,
        "permission_action": "record_discovered_capability",
    }
    for key, expected_value in registry_requirements.items():
        if registry.get(key) != expected_value:
            raise RuntimeError("Capability registry configuration mismatch: " + key)


def _validate_policy(permissions):
    if permissions.get("autonomy") != "FULL_DOMAIN_AUTONOMY":
        raise RuntimeError("Permission policy autonomy does not match the Engineer")
    for key in ("allow", "deny", "approval_required"):
        if not isinstance(permissions.get(key), list):
            raise RuntimeError("Permission policy " + key + " list is missing or invalid")
    if "*" in permissions["allow"]:
        raise RuntimeError("Wildcard permissions are not accepted")
    targets = permissions.get("self_improvement", {}).get("permitted_targets", [])
    expected_targets = ["Identity/Instruction.md", "Identity/Capabilities.json"]
    if targets != expected_targets:
        raise RuntimeError("Self-improvement targets must use the exact protected project paths")


def _validate_capabilities(capabilities):
    if capabilities.get("role") != "QA Testing Engineer":
        raise RuntimeError("Capabilities role does not match QA Testing Engineer")
    if capabilities.get("autonomy") != "FULL_DOMAIN_AUTONOMY":
        raise RuntimeError("Capabilities autonomy is not configured")
    domain = capabilities.get("domain_capabilities", {})
    if domain.get("mode") != "SELF_DISCOVERING_AND_EXPANDING":
        raise RuntimeError("Engineer capability discovery is not enabled")
    categories = domain.get("starter_capability_categories")
    if not isinstance(categories, dict) or not categories:
        raise RuntimeError("QA Testing starter capability categories are missing")
    if not _has_items(domain.get("discovery_workflow")):
        raise RuntimeError("Capability discovery workflow is missing")
    expansion = domain.get("expansion_policy", {})
    required_expansion = {
        "discover_on_demand": True,
        "manual_exhaustive_catalogue_required": False,
        "record_only_relevant_capabilities": True,
        "validate_before_marking_verified": True,
        "unverified_discoveries_must_be_labelled_unverified": True,
        "preserve_existing_verified_capabilities": True,
        "permission_escalation_allowed": False,
        "permission_file_modification_allowed": False,
        "cross_domain_capability_ownership_allowed": False,
        "runtime_persistence_required": True,
        "atomic_write_required": True,
        "verified_capabilities_reused": True,
        "duplicate_capabilities_rejected": True,
    }
    for key, expected in required_expansion.items():
        if expansion.get(key) is not expected:
            raise RuntimeError("Capability expansion policy mismatch: " + key)
    records = domain.get("discovered_capabilities", [])
    if not isinstance(records, list):
        raise RuntimeError("Discovered capability registry must be a list")
    seen_ids, seen_names = set(), set()
    for record in records:
        if not isinstance(record, dict):
            raise RuntimeError("Every discovered capability must be a JSON object")
        required_fields = ("capability_id", "name", "category", "description", "source", "status")
        if any(not isinstance(record.get(key), str) or not record[key].strip() for key in required_fields):
            raise RuntimeError("Discovered capability record has missing or invalid required fields")
        capability_id = record["capability_id"]
        normalized_name = record["name"].strip().casefold()
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,79}", capability_id):
            raise RuntimeError("Discovered capability has an invalid stable capability_id")
        if record["category"] not in categories:
            raise RuntimeError("Discovered capability category is outside QA Testing domain")
        if record["status"] not in {"UNVERIFIED", "VERIFIED"}:
            raise RuntimeError("Discovered capability status must be UNVERIFIED or VERIFIED")
        evidence = record.get("validation_evidence", [])
        if not isinstance(evidence, list) or any(not isinstance(item, str) or not item.strip() for item in evidence):
            raise RuntimeError("Discovered capability validation_evidence must be a list of references")
        if record["status"] == "VERIFIED" and not evidence:
            raise RuntimeError("VERIFIED capability must include validation evidence")
        if capability_id in seen_ids or normalized_name in seen_names:
            raise RuntimeError("Discovered capability registry contains duplicate IDs or names")
        seen_ids.add(capability_id)
        seen_names.add(normalized_name)
    return domain


def load_capability_catalogue(path=None):
    """Return the capability document and its validated QA Testing domain registry."""
    document = _load(path or CAPABILITIES_PATH)
    domain = _validate_capabilities(document)
    return document, domain


def get_verified_capabilities(path=None):
    """Return only previously validated, reusable capability records."""
    _, domain = load_capability_catalogue(path)
    return [
        item for item in domain.get("discovered_capabilities", [])
        if item.get("status") == "VERIFIED"
    ]


def register_discovered_capability(record, policy, path=None):
    """Atomically persist a validated, domain-scoped capability record.

    The connected AI Agent supplies the proposed record and evidence. This runtime
    validates the record and writes it; it does not discover skills or execute tools.
    """
    authorize_action("record_discovered_capability", policy)
    if not isinstance(record, dict):
        raise TypeError("capability record must be a dictionary")
    required = ("capability_id", "name", "category", "description", "source")
    if any(not isinstance(record.get(key), str) or not record[key].strip() for key in required):
        raise ValueError("capability record requires non-empty id, name, category, description and source")
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,79}", record["capability_id"]):
        raise ValueError("capability_id must be a lowercase stable slug")
    target = Path(path or CAPABILITIES_PATH)
    document, domain = load_capability_catalogue(target)
    if record["category"] not in domain["starter_capability_categories"]:
        raise ValueError("capability category is outside QA Testing domain catalogue")
    evidence = record.get("validation_evidence", [])
    if not isinstance(evidence, list) or any(not isinstance(item, str) or not item.strip() for item in evidence):
        raise ValueError("validation_evidence must be a list of non-empty evidence references")
    requested_status = record.get("status", "UNVERIFIED")
    if requested_status not in {"UNVERIFIED", "VERIFIED"}:
        raise ValueError("capability status must be UNVERIFIED or VERIFIED")
    if requested_status == "VERIFIED" and not evidence:
        raise ValueError("VERIFIED capability requires reproducible validation evidence")
    existing = domain.setdefault("discovered_capabilities", [])
    capability_id = record["capability_id"]
    normalized_name = record["name"].strip().casefold()
    for item in existing:
        if item.get("capability_id") != capability_id and item.get("name", "").strip().casefold() == normalized_name:
            raise ValueError("duplicate capability name already exists under another id")
    previous = next((item for item in existing if item.get("capability_id") == capability_id), None)
    if previous and (previous.get("category") != record["category"] or previous.get("name", "").casefold() != normalized_name):
        raise ValueError("capability id cannot be reassigned to a different capability")
    clean_record = {
        "capability_id": capability_id,
        "name": record["name"].strip(),
        "category": record["category"],
        "description": record["description"].strip(),
        "source": record["source"].strip(),
        "status": requested_status,
        "validation_evidence": evidence,
        "limitations": record.get("limitations", []),
        "confidence": record.get("confidence", "not_assessed"),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    if not isinstance(clean_record["limitations"], list):
        raise ValueError("limitations must be a list")
    if previous:
        clean_record["created_at"] = previous.get("created_at", previous.get("updated_at"))
        clean_record["version"] = int(previous.get("version", 1)) + 1
        existing[existing.index(previous)] = clean_record
    else:
        clean_record["created_at"] = clean_record["updated_at"]
        clean_record["version"] = 1
        existing.append(clean_record)
    _validate_capabilities(document)
    target.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(document, indent=2, ensure_ascii=False) + "\n"
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=str(target.parent),
            prefix=target.name + ".", suffix=".tmp", delete=False
        ) as temp_file:
            temp_name = temp_file.name
            temp_file.write(serialized)
            temp_file.flush()
            os.fsync(temp_file.fileno())
        # Parse and validate the staged document before replacing the live registry.
        staged = json.loads(Path(temp_name).read_text(encoding="utf-8"))
        _validate_capabilities(staged)
        os.replace(temp_name, target)
        temp_name = None
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)
    return clean_record




def discover_relevant_tests(changed_files=None):
    """Discover this Engineer's tests and select a safe domain-scoped test set."""
    test_root = (ROOT / "Tests").resolve()
    excluded = {".git", ".venv", "venv", "__pycache__", "node_modules"}
    discovered = []
    for candidate in sorted(test_root.rglob("*.py")):
        # Accept the repository's existing Test_engine.py capitalization on every OS.
        if not candidate.name.casefold().startswith("test_"):
            continue
        if any(part in excluded for part in candidate.parts):
            continue
        resolved = candidate.resolve()
        if test_root not in resolved.parents or not resolved.is_file():
            continue
        discovered.append(resolved)
    return {
        "test_files": discovered, "selection": "FULL_ENGINEER_SUITE",
        "reason": "Run every discovered test owned by this Engineer because runtime, configuration, permissions and capability contracts are interdependent.",
        "changed_files_considered": [str(item) for item in (changed_files or [])],
    }


def run_autonomous_tests(policy, changed_files=None, timeout=300):
    """Discover and execute this Engineer's full local pytest suite."""
    authorize_action("run_domain_checks", policy)
    plan = discover_relevant_tests(changed_files)
    test_files = plan["test_files"]
    if not test_files:
        return {"status": "NO_TESTS", "summary": "No in-scope pytest files were discovered.", "checks": [], "evidence": [], "selection": plan}
    command = [
        sys.executable, "-m", "pytest", "-q",
        "-o", "python_files=Test_*.py,test_*.py,*_test.py",
    ] + [str(path.relative_to(ROOT)) for path in test_files]
    try:
        completed = subprocess.run(command, cwd=str(ROOT), capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired as exc:
        return {
            "status": "TIMEOUT", "summary": "Autonomous test execution exceeded its configured timeout.",
            "checks": command,
            "evidence": [{"command": command, "cwd": str(ROOT), "timeout_seconds": timeout, "stdout": exc.stdout or "", "stderr": exc.stderr or ""}],
            "selection": plan,
        }
    except OSError as exc:
        return {
            "status": "RUNNER_ERROR",
            "summary": "The configured Python/pytest runner could not be started.",
            "checks": command,
            "evidence": [{"command": command, "cwd": str(ROOT), "error": str(exc)}],
            "selection": plan,
        }
    evidence = {"command": command, "cwd": str(ROOT), "exit_code": completed.returncode, "stdout": completed.stdout, "stderr": completed.stderr}
    passed = completed.returncode == 0
    return {
        "status": "PASS" if passed else "FAIL",
        "summary": "All discovered in-scope tests passed." if passed else "One or more discovered in-scope tests failed.",
        "checks": [str(path.relative_to(ROOT)) for path in test_files], "evidence": [evidence], "selection": plan,
    }


def build_assessment_request(task, role, domain, capabilities=None, configuration=None):
    capabilities = capabilities or {}
    domain_policy = _validate_capabilities(capabilities)
    instructions = [
        "Independently inspect the authorized project workspace, qa testing, conventions, dependencies and runtime.",
        "Infer QA Testing-domain responsibilities, task scope, complexity, risks and dependencies without step-by-step prompting.",
        "Identify the QA Testing capabilities required for this task; treat starter categories as guidance, not an exhaustive limit.",
        "Discover relevant skills, knowledge and existing MCP tools; evaluate sources and validate new capabilities before recording them as verified.",
        "Choose and justify qa testing approaches, component boundaries, interfaces, dependency direction and verification strategy.",
        "Use only actions explicitly listed in Governance/Permissions.json; requested_actions must contain exact permission action identifiers.",
        "The connected IDE AI Agent invokes MCP host tools; this module does not pretend to execute host operations itself.",
        "Check shared Intelligent Agent/Tools and compatible host installations first. For a missing managed Python package, request it through MCP request_tool; Intelligent Brain validates and returns a host-install contract, Kilo Code installs it into Intelligent Agent/Tools/<tool-id>/, verifies version and invocation, and submits evidence through submit_tool_install_result. Never create Engineer-local Tools folders or duplicate managed packages.",
        "Own implementation and quality within QA Testing; coordinate cross-domain changes with the owning Engineer before any write.",
        "Discover the Engineer-owned test suite automatically; select and execute the full in-domain suite after changes because its contracts are interdependent.",
        "If tests fail, inspect actual failure output, correct only authorized QA Testing issues and rerun the complete suite until it passes or a real blocker is identified.",
        "Improve domain knowledge and capabilities from validated evidence without changing governance or expanding permissions.",
        "Preserve working behavior; avoid unnecessary files, dependencies and qa testing complexity.",
        "Never claim actions, tests, installations, builds or launches without inspectable execution evidence.",
        "Permanent domain ownership: " + str(domain) + ".",
        "Report decisions, changed files, action categories, tools, checks, evidence, recovery attempts and unresolved issues."
    ]
    return {
        "role": role, "domain": domain, "task": task, "instructions": instructions,
        "capability_mode": domain_policy["mode"],
        "capability_categories": list(domain_policy["starter_capability_categories"].keys()),
        "verified_discovered_capabilities": [item for item in domain_policy.get("discovered_capabilities", []) if item.get("status") == "VERIFIED"],
        "capability_discovery_workflow": domain_policy["discovery_workflow"],
        "quality_stage": "ENGINEER_SELF_TEST", "qa_kind": None,
        "decision_owner": "Engineer decides within domain permissions; connected IDE AI Agent invokes MCP tools; Intelligent Agent orchestrates; Intelligent Engine monitors and verifies"
    }


def authorize_action(action, policy, approval_provider=None, task=None):
    if not isinstance(action, str) or not action.strip():
        raise ValueError("action must be a non-empty permission action identifier")
    if not isinstance(policy, dict):
        raise TypeError("policy must be a permissions dictionary")
    denied, approval_required, allowed = (
        policy.get("deny", []), policy.get("approval_required", []), policy.get("allow", [])
    )
    if not all(isinstance(items, list) for items in (denied, approval_required, allowed)):
        raise TypeError("permissions allow, deny and approval_required must be lists")
    if action in denied:
        raise PermissionError("Action denied by Engineer policy: " + action)
    if action in approval_required:
        if approval_provider is None or approval_provider(action, task or {}) is not True:
            raise PermissionError("Explicit approval required for protected action: " + action)
        return True
    if action not in allowed:
        raise PermissionError("Action is outside granted domain permissions: " + action)
    return True


def execute(payload, policy, execution_result, approval_provider=None):
    """Validate action categories and evidence; MCP execution belongs to the connected IDE AI Agent."""
    if not isinstance(payload, dict):
        raise TypeError("payload must be a dictionary")
    if not isinstance(execution_result, dict):
        raise TypeError("connected IDE AI Agent must return structured execution evidence")
    task = payload.get("task", {})
    if not isinstance(task, dict):
        raise TypeError("payload.task must be a dictionary")
    requested = task.get("requested_actions", [])
    if not isinstance(requested, list):
        raise TypeError("task.requested_actions must be a list of permission action identifiers")
    for action in requested:
        authorize_action(action, policy, approval_provider, task)
    status = execution_result.get("status")
    if status in {"APPROVAL_REQUIRED", "BLOCKED"}:
        return {
            "status": "BLOCKED", "summary": "Connected MCP host operation did not execute",
            "evidence": [execution_result],
            "limitations": [execution_result.get("message", "Permission or host capability blocked execution")]
        }
    if status not in VALID_STATUSES:
        raise ValueError("execution_result.status is missing or invalid")
    return execution_result


def verify_result(result, role=None):
    if not isinstance(result, dict):
        raise TypeError("result must be a dictionary")
    status = result.get("status")
    if status not in VALID_STATUSES:
        raise ValueError("invalid execution status")
    if not isinstance(result.get("summary"), str) or not result["summary"].strip():
        raise ValueError("summary is required")
    if status == "PASS":
        if not _has_items(result.get("checks_executed")) or not _has_items(result.get("evidence")):
            raise ValueError("PASS requires executed checks and inspectable evidence")
        if role is not None and role not in {"QA Automation Engineer", "QA Testing Engineer"}:
            test = result.get("self_test")
            if not isinstance(test, dict) or test.get("outcome") != "PASS":
                raise ValueError("Engineer PASS requires self_test.outcome=PASS")
            if not _has_items(test.get("checks")) or not _has_items(test.get("evidence")):
                raise ValueError("Engineer PASS requires self-test checks and evidence")
        if role == "QA Automation Engineer":
            qa = result.get("final_qa")
            if not isinstance(qa, dict) or qa.get("kind") != "AUTOMATED_FINAL_QA" or qa.get("outcome") != "PASS":
                raise ValueError("QA Automation Engineer PASS requires automated final QA evidence")
            if not _has_items(qa.get("checks")) or not _has_items(qa.get("evidence")):
                raise ValueError("Automated final QA requires checks and evidence")
        if role == "QA Testing Engineer":
            qa = result.get("final_qa")
            if not isinstance(qa, dict) or qa.get("kind") != "MANUAL_FINAL_QA" or qa.get("outcome") != "PASS":
                raise ValueError("QA Testing Engineer PASS requires manual final QA evidence")
            if not _has_items(qa.get("checks")) or not _has_items(qa.get("evidence")):
                raise ValueError("Manual final QA requires checks and evidence")
            assessment = qa.get("scope_assessment")
            if not isinstance(assessment, dict) or assessment.get("decision") not in ("APPLICABLE", "NOT_APPLICABLE"):
                raise ValueError("QA Testing must independently assess project-context applicability.")
            if not isinstance(assessment.get("reason"), str) or not assessment["reason"].strip():
                raise ValueError("QA Testing scope assessment requires a project-specific reason.")
            if assessment["decision"] == "NOT_APPLICABLE" and not _has_items(assessment.get("evidence")):
                raise ValueError("QA Testing NOT_APPLICABLE requires discovery evidence.")
            if assessment["decision"] == "APPLICABLE" and not _has_items(qa.get("checks")):
                raise ValueError("Applicable QA Testing requires executed checks.")
            discovery = qa.get("application_discovery")
            if (not isinstance(discovery, dict) or discovery.get("complete") is not True
                    or not isinstance(discovery.get("targets"), list)
                    or not _has_items(discovery.get("searched_paths"))):
                raise ValueError("QA Testing PASS requires complete application/target discovery evidence.")
            if assessment["decision"] == "NOT_APPLICABLE" and discovery["targets"]:
                raise ValueError("QA Testing NOT_APPLICABLE requires no relevant discovered target.")
            application_validation = qa.get("application_validation")
            desktop_targets = []
            for target in discovery["targets"]:
                if not isinstance(target, dict):
                    continue
                target_path = target.get("path") or target.get("executable") or target.get("target_path") or ""
                target_kind = str(target.get("kind", target.get("type", ""))).lower()
                if (isinstance(target_path, str) and target_path.lower().endswith(".exe")) or target_kind in ("desktop", "desktop_app", "windows_executable", "exe"):
                    desktop_targets.append(target_path)
            if desktop_targets:
                if not isinstance(application_validation, dict) or application_validation.get("status") != "PASS":
                    raise ValueError("A discovered desktop EXE must be launched and manually verified before QA Testing PASS.")
                if application_validation.get("target_path") not in desktop_targets:
                    raise ValueError("Desktop launch evidence must identify a discovered EXE target.")
                command = application_validation.get("command")
                if not isinstance(command, str) or not command.strip() or command not in (qa.get("commands") or []):
                    raise ValueError("Actual desktop launch command must be included in QA Testing command evidence.")
                if not _has_items(application_validation.get("checks")) or not _has_items(application_validation.get("evidence")):
                    raise ValueError("Desktop launch PASS requires manual checks and inspectable launch evidence.")
            elif application_validation is not None:
                if not isinstance(application_validation, dict) or application_validation.get("status") not in ("PASS", "NOT_APPLICABLE"):
                    raise ValueError("Application validation must have an explicit result.")
                if application_validation.get("status") == "NOT_APPLICABLE" and not (
                    isinstance(application_validation.get("reason"), str)
                    and application_validation["reason"].strip()
                    and _has_items(application_validation.get("evidence"))
                ):
                    raise ValueError("Application validation NOT_APPLICABLE requires reason and evidence.")
                if application_validation.get("status") == "PASS" and not (
                    _has_items(application_validation.get("checks"))
                    and _has_items(application_validation.get("evidence"))
                ):
                    raise ValueError("Application validation PASS requires checks and evidence.")
    if status == "NO_CHANGE" and not result.get("rationale"):
        raise ValueError("NO_CHANGE requires technical rationale")
    if status in {"FAIL", "BLOCKED", "PARTIAL"} and not (
        result.get("rationale") or result.get("limitations") or result.get("unresolved_issues")
    ):
        raise ValueError("non-PASS result requires a reason, limitation, or unresolved issue")
    recovery = result.get("recovery_attempts", [])
    if not isinstance(recovery, list):
        raise ValueError("recovery_attempts must be a list")
    return {
        "valid": True, "status": status, "quality_stage": "ENGINEER_SELF_TEST",
        "evidence_count": len(result.get("evidence", [])),
        "recovery_attempt_count": len(recovery)
    }


def build_report(task, result, policy, assessment=None):
    assessment = assessment or {}
    role = policy["role"]
    return {
        "task_id": task["task_id"], "engineer": role, "domain": policy["domain"],
        "autonomy": policy.get("autonomy"), "capability_mode": assessment.get("capability_mode"),
        "capability_categories": assessment.get("capability_categories", []),
        "status": result["status"], "summary": result["summary"],
        "rationale": result.get("rationale", ""), "decisions": result.get("decisions", []),
        "changed_files": result.get("changed_files", []), "tools_used": result.get("tools_used", []),
        "tool_changes": result.get("tool_changes", []), "checks_executed": result.get("checks_executed", []),
        "evidence": result.get("evidence", []), "recovery_attempts": result.get("recovery_attempts", []),
        "dependencies": result.get("dependencies", []), "unresolved_issues": result.get("unresolved_issues", []),
        "limitations": result.get("limitations", []), "learning_notes": result.get("learning_notes", []),
        "verification": verify_result(result, role), "self_test": result.get("self_test", {})
    }


def _build_autonomy_contract(permissions, capabilities, config):
    domain_policy = _validate_capabilities(capabilities)
    coordination = config.get("coordination", {})
    return {
        "mode": permissions["autonomy"], "domain_scope": permissions["scope"],
        "capability_discovery": {
            "enabled": True, "mode": domain_policy["mode"],
            "instruction": domain_policy.get("instruction", ""),
            "boundaries": domain_policy.get("boundaries", ""),
            "starter_categories": list(domain_policy["starter_capability_categories"].keys()),
            "workflow": domain_policy["discovery_workflow"],
            "expansion_policy": domain_policy["expansion_policy"],
            "manual_skill_list_required": False
        },
        "self_improvement": {
            "enabled": True,
            "allowed_files": permissions.get("self_improvement", {}).get("permitted_targets", []),
            "require_evidence": True, "cannot_expand_permissions": True
        },
        "lifecycle": [
            "inspect_context", "understand_task_and_domain", "discover_skills_knowledge_and_tools",
            "analyze", "decide", "plan", "execute_authorized_actions_via_connected_agent",
            "self_test", "diagnose_and_correct_authorized_domain_issues", "retest", "report_evidence"
        ],
        "operational_orchestrator": coordination.get("operational_orchestration", "Intelligent Agent"),
        "monitoring_and_verification": coordination.get("monitoring_and_verification", "Intelligent Engine"),
        "execution_transport": "Connected IDE AI Agent invokes MCP host tools and supplies structured evidence",
        "permission_enforcement_required": True,
        "completion_rule": "PASS only when required operations and checks actually executed and inspectable evidence is supplied"
    }


def run_task(task, execution_result, approval_provider=None):
    """Validate connected-agent execution evidence and produce the Engineer report."""
    config = _load(CONFIG_PATH)
    permissions = _load(PERMISSIONS_PATH)
    capabilities = _load(CAPABILITIES_PATH)
    _validate_configuration(config)
    _validate_policy(permissions)
    _validate_capabilities(capabilities)
    if not isinstance(task, dict) or not task.get("task_id") or not task.get("prompt"):
        raise ValueError("task must include task_id and prompt")
    if not isinstance(execution_result, dict):
        raise RuntimeError("No structured result from connected IDE AI Agent MCP execution; work cannot be claimed")
    assessment = build_assessment_request(
        task, permissions["role"], permissions["domain"], capabilities, config
    )
    contract = _build_autonomy_contract(permissions, capabilities, config)
    payload = {
        "task": task, "engineer": permissions["role"], "domain": permissions["domain"],
        "autonomy": permissions["autonomy"], "autonomy_contract": contract,
        "assessment_request": assessment, "capabilities": capabilities,
        "permissions": permissions, "configuration": config,
        "execution_result": execution_result,
        "knowledge_directory": str(KNOWLEDGE_PATH), "logs_directory": str(LOGS_PATH),
        "instruction": INSTRUCTION_PATH.read_text(encoding="utf-8")
    }
    result = execute(payload, permissions, execution_result, approval_provider)
    self_test_result = run_autonomous_tests(
        permissions, changed_files=result.get("changed_files", [])
    )
    self_test = {
        "outcome": "PASS" if self_test_result["status"] == "PASS" else "FAIL",
        "checks": self_test_result.get("checks", []),
        "evidence": self_test_result.get("evidence", []),
        "status": self_test_result["status"],
        "summary": self_test_result["summary"],
        "selection": self_test_result.get("selection", {}),
    }
    result["self_test"] = self_test
    if self_test_result["status"] == "PASS":
        result.setdefault("checks_executed", []).append("QA Testing Engineer autonomous pytest suite")
        result.setdefault("evidence", []).extend(self_test_result.get("evidence", []))
    elif result.get("status") == "PASS":
        result["status"] = "FAIL"
        result["rationale"] = "Task execution was completed, but mandatory autonomous self-testing did not pass: " + self_test_result["status"]
        result.setdefault("unresolved_issues", []).append(self_test_result["summary"])
    return build_report(task, result, permissions, assessment)
