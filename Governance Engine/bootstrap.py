"""Portable first-use preflight for the 35-Engineer framework.

This script validates package integrity and adapter-manifest structure only. The active coding-agent host
must implement/configure its own provider adapter; this script never fabricates one.
Python 3.10+, standard library only.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ENGINE_DIR = Path(__file__).resolve().parent
DEFAULT_ROOT = ENGINE_DIR.parent
REQUIRED_CAPABILITIES = (
    "discover_runtime",
    "dispatch_real_agent_session",
    "retrieve_session_status",
    "retrieve_session_output",
)
KNOWN_HOST_CLI_HINTS = {
    "opencode": "OpenCode CLI (presence only; not proof of runtime integration)",
    "antigravity": "Antigravity CLI (presence only; verify its actual interface)",
    "claude": "Claude Code CLI (presence only; verify its actual interface)",
    "gemini": "Gemini CLI (presence only; verify its actual interface)",
    "code": "VS Code CLI (editor/extension host only; not proof of agent dispatch)",
    "gh": "GitHub CLI (not a coding-agent runtime by itself)",
}


def _read_json(path: Path) -> tuple[dict[str, Any] | None, str | None]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            return None, "JSON root must be an object"
        return value, None
    except (OSError, json.JSONDecodeError) as exc:
        return None, str(exc)


def _inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except (OSError, ValueError):
        return False


def validate_adapter_manifest(manifest_path: Path, workspace_root: Path) -> dict[str, Any]:
    adapters_root = (workspace_root / "Governance Engine" / "Adapters").resolve()
    manifest_path = manifest_path.resolve()
    result: dict[str, Any] = {
        "manifest": str(manifest_path),
        "valid": False,
        "errors": [],
        "provider_id": None,
    }
    if not _inside(manifest_path, adapters_root):
        result["errors"].append("Manifest is outside Governance Engine/Adapters.")
        return result

    data, error = _read_json(manifest_path)
    if error:
        result["errors"].append(error)
        return result

    provider_id = data.get("provider_id")
    result["provider_id"] = provider_id
    if not isinstance(provider_id, str) or not provider_id.strip():
        result["errors"].append("provider_id must be a non-empty string.")

    entrypoint = data.get("adapter_entrypoint")
    if not isinstance(entrypoint, str) or not entrypoint.strip():
        result["errors"].append("adapter_entrypoint is required.")
    else:
        entrypoint_path = (manifest_path.parent / entrypoint).resolve()
        if not _inside(entrypoint_path, manifest_path.parent):
            result["errors"].append("Adapter entrypoint escapes its provider directory.")
        elif not entrypoint_path.is_file():
            result["errors"].append(f"Adapter entrypoint does not exist: {entrypoint}.")

    capabilities = data.get("capabilities", {})
    if not isinstance(capabilities, dict):
        result["errors"].append("capabilities must be an object.")
        capabilities = {}
    for capability in REQUIRED_CAPABILITIES:
        if capabilities.get(capability) is not True:
            result["errors"].append(f"Required capability is not declared true: {capability}.")

    execution = data.get("execution", {})
    if not isinstance(execution, dict) or execution.get("independent_sessions_supported") is not True:
        result["errors"].append("Manifest does not declare independent session support.")

    verification = data.get("verification", {})
    if not isinstance(verification, dict):
        result["errors"].append("verification must be an object.")
        verification = {}
    smoke = verification.get("smoke_test", {})
    if not isinstance(smoke, dict):
        smoke = {}
    session_ids = smoke.get("session_ids", [])
    if (
        smoke.get("status") != "PASS"
        or not isinstance(session_ids, list)
        or len(session_ids) < 2
        or len(set(x for x in session_ids if isinstance(x, str) and x.strip())) < 2
        or smoke.get("outputs_retrieved") is not True
        or smoke.get("statuses_retrieved") is not True
    ):
        result["errors"].append(
            "Manifest must declare two distinct session IDs and output/status retrieval claims; live execution is not verified here."
        )

    evidence_items = verification.get("evidence", [])
    if not isinstance(evidence_items, list) or not evidence_items:
        result["errors"].append("At least one evidence file reference is required.")
    else:
        for item in evidence_items:
            if not isinstance(item, str) or not item.strip():
                result["errors"].append("Evidence references must be non-empty relative paths.")
                continue
            evidence_path = (workspace_root / item).resolve()
            if not _inside(evidence_path, workspace_root):
                result["errors"].append(f"Evidence path escapes workspace: {item}.")
            elif not evidence_path.is_file() or evidence_path.stat().st_size == 0:
                result["errors"].append(f"Evidence file is missing or empty: {item}.")

    result["valid"] = not result["errors"]
    result["runtime_verified"] = False
    result["verification_scope"] = "manifest_structure_only; live provider execution is not independently verified"
    return result



def validate_package_manifest(workspace_root: str | Path = DEFAULT_ROOT) -> dict[str, Any]:
    root = Path(workspace_root).expanduser().resolve()
    engineers_root = root / "Engineering Team"
    manifest_path = engineers_root / "FRAMEWORK_PACKAGE_MANIFEST.json"
    result: dict[str, Any] = {"valid": False, "errors": [], "engineer_count": 0}
    manifest, error = _read_json(manifest_path)
    if error:
        result["errors"].append(f"Manifest invalid: {error}")
        return result

    expected_count = manifest.get("canonical_engineer_count")
    if expected_count != 35:
        result["errors"].append("canonical_engineer_count must be exactly 35.")

    required_engineer_files = manifest.get("required_engineer_files", [])
    if not isinstance(required_engineer_files, list) or not required_engineer_files:
        result["errors"].append("required_engineer_files must be a non-empty list.")
        required_engineer_files = []

    role_folders = sorted(
        path for path in engineers_root.iterdir()
        if path.is_dir() and (path / "ENGINEER.md").is_file()
    ) if engineers_root.is_dir() else []
    result["engineer_count"] = len(role_folders)
    if len(role_folders) != expected_count:
        result["errors"].append(f"Expected {expected_count} Engineer folders; found {len(role_folders)}.")

    for folder in role_folders:
        for filename in required_engineer_files:
            if not isinstance(filename, str) or not filename.strip():
                result["errors"].append(f"{folder.name}: invalid required filename: {filename!r}.")
                continue
            target = (folder / filename).resolve()
            if not _inside(target, folder) or not target.is_file():
                result["errors"].append(f"{folder.name}: required file missing or escapes Engineer folder: {filename!r}.")

    for label, entries, base, allowed_root in (
        ("shared_required_files", manifest.get("shared_required_files", []), engineers_root, engineers_root),
        ("required_root_files", manifest.get("required_root_files", []), root, root),
        ("required_sibling_files", manifest.get("required_sibling_files", []), engineers_root, root),
    ):
        if not isinstance(entries, list):
            result["errors"].append(f"{label} must be a list.")
            continue
        for entry in entries:
            if not isinstance(entry, str) or not entry.strip():
                result["errors"].append(f"{label} contains an invalid path.")
                continue
            target = (base / entry).resolve()
            if not _inside(target, allowed_root):
                result["errors"].append(f"{label} path escapes its allowed package scope: {entry}.")
            elif not target.is_file():
                result["errors"].append(f"{label} file is missing: {entry}.")

    qa_roles = manifest.get("qa_roles", [])
    if not isinstance(qa_roles, list) or any(not isinstance(role, str) for role in qa_roles) or set(qa_roles) != {"QA Testing Engineer", "QA Automation Engineer"}:
        result["errors"].append("qa_roles must contain exactly QA Testing Engineer and QA Automation Engineer.")
    testing_policy = manifest.get("testing_policy", {})
    if not isinstance(testing_policy, dict):
        result["errors"].append("testing_policy must be an object.")
        testing_policy = {}
    if testing_policy.get("create_additional_qa_engineer") is not False:
        result["errors"].append("A 36th/additional QA Engineer must not be created.")
    if testing_policy.get("create_separate_testing_engine") is not False:
        result["errors"].append("A separate Testing Engine must not be created.")
    runtime_boundary = manifest.get("runtime_boundary", {})
    if not isinstance(runtime_boundary, dict):
        result["errors"].append("runtime_boundary must be an object.")
        runtime_boundary = {}
    if runtime_boundary.get("github_actions_proves_local_agent_dispatch") is not False:
        result["errors"].append("GitHub Actions must not be treated as proof of local agent dispatch.")
    if runtime_boundary.get("mock_or_dry_run_counts_as_real_agent_execution") is not False:
        result["errors"].append("Mock/dry-run execution must not count as real agent execution.")
    if runtime_boundary.get("host_adapter_required_for_live_dispatch") is not True:
        result["errors"].append("A verified host adapter must be required for live dispatch.")
    tool_policy = manifest.get("tool_policy", {})
    authorization = manifest.get("user_authorization_policy", {})
    if not isinstance(tool_policy, dict) or tool_policy.get("max_unique_tools") != 150:
        result["errors"].append("tool_policy must enforce exactly 150 unique tools.")
    else:
        explicit_removal_approval = (
            tool_policy.get("requires_explicit_approval_for_removal") is True
            and isinstance(authorization, dict)
            and authorization.get("per_action_confirmation_required") is True
        )
        scoped_standing_approval = (
            tool_policy.get("requires_explicit_approval_for_removal") is False
            and tool_policy.get("removal_requires_task_scope_and_dependency_check") is True
            and isinstance(authorization, dict)
            and authorization.get("standing_approval_for_explicit_task_scope") is True
            and authorization.get("per_action_confirmation_required") is False
            and authorization.get("scope_expansion_allowed") is False
        )
        if (
            tool_policy.get("auto_install") is not False
            or tool_policy.get("auto_uninstall") is not False
            or not (explicit_removal_approval or scoped_standing_approval)
        ):
            result["errors"].append("Tool installation/removal must remain non-destructive and approval-gated within authorized task scope.")

    result["valid"] = not result["errors"]
    return result


def validate_framework(workspace_root: str | Path = DEFAULT_ROOT) -> dict[str, Any]:
    root = Path(workspace_root).expanduser().resolve()
    checks: list[dict[str, Any]] = []

    def check(name: str, passed: bool, detail: str) -> None:
        checks.append({"check": name, "status": "PASS" if passed else "FAIL", "detail": detail})

    required_paths = {
        "AGENTS.md": root / "AGENTS.md",
        "Engineering Team/": root / "Engineering Team",
        "Governance Engine/": root / "Governance Engine",
        "Engineer registry validator": root / "Engineering Team" / "capability_registry.py",
        "Framework package manifest": root / "Engineering Team" / "FRAMEWORK_PACKAGE_MANIFEST.json",
        "Engineer role index": root / "Engineering Team" / "role_index.py",
        "Project baseline index": root / "Engineering Team" / "project_index.py",
        "Tool discovery": root / "Engineering Team" / "tool_discovery.py",
        "Adapter protocol": root / "Governance Engine" / "Agent" / "adapter_protocol.py",
        "Log retention utility": root / "Governance Engine" / "Logs" / "retention.py",
        "Governance Engine run coordinator": root / "Governance Engine" / "Engine" / "engine.py",
        "Autonomous Governance runtime controller": root / "Governance Engine" / "Engine" / "autonomous_controller.py",
        "Safe execution runner": root / "Governance Engine" / "Execution" / "runner.py",
        "Risk planner": root / "Governance Engine" / "Intelligence" / "planner.py",
        "Snapshot health monitor": root / "Governance Engine" / "Monitoring" / "health.py",
        "Evidence verification gate": root / "Governance Engine" / "Verification" / "gate.py",
        "Audit event logger": root / "Governance Engine" / "Logs" / "event_log.py",
        "Engineer capability schema": root / "Engineering Team" / "ENGINEER_CAPABILITY_SCHEMA.json",
        "Toolchain catalog": root / "Engineering Team" / "TOOLCHAIN_CATALOG.json",
        "Defect router": root / "Engineering Team" / "defect_route.py",
        "File scope lock": root / "Engineering Team" / "file_scope_lock.py",
        "Project technology detector": root / "Engineering Team" / "project_technology_detector.py",
        "Reporting policy": root / "Governance Engine" / "Verification" / "REPORTING_POLICY.md",
        "Governance Engine configuration": root / "Governance Engine" / "Engine" / "engine_config.json",
        "Adapter contract": root / "Governance Engine" / "Agent" / "adapter_contract.json",
        "Provider manifest schema": root / "Governance Engine" / "Data" / "provider_manifest.schema.json",
    }
    for label, path in required_paths.items():
        check(label, path.exists(), str(path))

    manifest_result = validate_package_manifest(root)
    check("Framework package manifest contract", manifest_result["valid"], json.dumps(manifest_result, ensure_ascii=False))

    agents_file = root / "AGENTS.md"
    if agents_file.is_file():
        text = agents_file.read_text(encoding="utf-8", errors="replace")
        check("AGENTS.md references exact Governance Engine path", "Governance Engine/" in text and "Governance Engineering/" not in text, "Expected project-root Governance Engine/ path.")

    registry_path = root / "Engineering Team" / "capability_registry.py"
    registry_result: dict[str, Any] | None = None
    if registry_path.is_file():
        try:
            spec = importlib.util.spec_from_file_location("agentic_ai_capability_registry", registry_path)
            if spec is None or spec.loader is None:
                raise ImportError("Unable to load capability registry module.")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            registry_result = module.validate_registry(root / "Engineering Team", expected_count=35)
            check(
                "35 Engineer profiles",
                bool(registry_result.get("passed")),
                f"{registry_result.get('valid_profiles', 0)}/35 valid; errors={registry_result.get('errors', [])}",
            )
        except Exception as exc:
            check("35 Engineer profiles", False, f"Registry validation failed: {exc}")

    config_path = root / "Governance Engine" / "Engine" / "engine_config.json"
    contract_path = root / "Governance Engine" / "Agent" / "adapter_contract.json"
    for label, path in (("Governance Engine JSON config", config_path), ("Adapter JSON contract", contract_path)):
        if path.is_file():
            _, error = _read_json(path)
            check(label, error is None, error or "Valid JSON object.")


    json_errors = []
    testing_root = root / "Governance Engine"
    json_roots = [testing_root, root / "Engineering Team"]
    for json_root in json_roots:
      if json_root.is_dir():
        for json_path in sorted(json_root.rglob("*.json")):
            _, json_error = _read_json(json_path)
            if json_error:
                json_errors.append(f"{json_path.relative_to(root)}: {json_error}")
    check(
        "Framework JSON configurations",
        not json_errors,
        f"All JSON files parsed." if not json_errors else "; ".join(json_errors),
    )

    test_dir = testing_root / "tests"
    test_command = [
        sys.executable, "-m", "unittest", "discover",
        "-s", str(test_dir), "-v",
    ]
    try:
        completed = subprocess.run(
            test_command,
            cwd=root,
            shell=False,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
        test_output = (completed.stdout + "\n" + completed.stderr).strip()
        check(
            "Governance Engine unit/contract tests",
            completed.returncode == 0,
            test_output[-12000:] if test_output else f"Exit code: {completed.returncode}",
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        check("Governance Engine unit/contract tests", False, f"Could not complete test suite: {exc}")

    adapters_root = root / "Governance Engine" / "Adapters"
    manifests = sorted(adapters_root.rglob("runtime_capabilities.json")) if adapters_root.is_dir() else []
    adapter_results = [validate_adapter_manifest(path, root) for path in manifests]
    valid_adapters = [item for item in adapter_results if item["valid"]]

    discovered_hosts = []
    for executable, description in KNOWN_HOST_CLI_HINTS.items():
        resolved = shutil.which(executable)
        if resolved:
            discovered_hosts.append({
                "executable": executable,
                "path": resolved,
                "description": description,
            })

    structural_pass = bool(checks) and all(item["status"] == "PASS" for item in checks)
    adapter_manifest_ready = bool(valid_adapters)
    # A manifest is self-reported metadata, not proof of live provider execution.
    # This bootstrap has no authenticated provider control channel, so it must never
    # promote a manifest claim to runtime-verified or DEVELOPMENT READY.
    runtime_ready = False
    if structural_pass and adapter_manifest_ready:
        readiness = "FRAMEWORK VALIDATED — ADAPTER MANIFEST VALID; LIVE RUNTIME NOT VERIFIED"
    elif structural_pass:
        readiness = "FRAMEWORK VALIDATED — ADAPTER INTEGRATION REQUIRED"
    else:
        readiness = "FRAMEWORK VALIDATION FAILED"

    return {
        "schema_version": "1.0.0",
        "workspace_root": str(root),
        "platform": platform.platform(),
        "python_version": platform.python_version(),
        "readiness": readiness,
        "framework_validated": structural_pass,
        "adapter_manifest_validated": adapter_manifest_ready,
        "runtime_adapter_verified": runtime_ready,
        "checks": checks,
        "engineer_registry": registry_result,
        "available_cli_hints": discovered_hosts,
        "runtime_detection_scope": "CLI presence only; the active host context is authoritative for provider identity and capabilities.",
        "adapter_manifests": adapter_results,
        "next_required_action": "The active host must independently execute real provider sessions and retrieve their status/output. A valid manifest or evidence file alone does not verify live runtime connectivity.",
        "truthfulness": {
            "extension_or_cli_presence_is_not_runtime_integration": True,
            "simulated_sessions_are_not_accepted": True,
            "independent_dispatch_requires_two_real_sessions": True,
            "this_script_does_not_install_or_configure_provider_software": True,
        },
    }



def initialize_framework(workspace_root: str | Path = DEFAULT_ROOT) -> dict[str, Any]:
    """Run package validation and a real host-adapter smoke check.

    This function never creates a provider adapter: only the active host Agent can
    access its own documented runtime APIs and implement that bridge safely.
    """
    root = Path(workspace_root).expanduser().resolve()
    package = validate_framework(root)
    result: dict[str, Any] = {
        "schema_version": "1.0.0",
        "mode": "FIRST_USE_FRAMEWORK_INITIALIZATION",
        "workspace_root": str(root),
        "framework": package,
        "runtime": None,
        "status": "BLOCKED",
        "host_action_required": None,
    }
    if not package.get("framework_validated"):
        result["status"] = "FRAMEWORK_VALIDATION_FAILED"
        result["host_action_required"] = "Correct the reported framework validation failures before runtime integration."
        return result

    governance_root = root / "Governance Engine"
    if str(governance_root) not in sys.path:
        sys.path.insert(0, str(governance_root))
    try:
        from Engine.autonomous_controller import AutonomousGovernanceController
        controller = AutonomousGovernanceController(root)
        runtime = controller.self_check()
    except Exception as exc:
        runtime = {
            "overall_status": "BLOCKED",
            "error": type(exc).__name__ + ": " + str(exc),
            "limitations": ["Governance runtime self-check could not be executed."],
        }
    result["runtime"] = runtime
    if runtime.get("overall_status") == "PASS":
        result["status"] = "READY_FOR_FIRST_TASK"
        result["host_action_required"] = None
    else:
        result["status"] = "HOST_ADAPTER_INTEGRATION_REQUIRED"
        result["host_action_required"] = (
            "The active Agent must inspect its real host APIs, implement or configure a "
            "provider adapter under Governance Engine/Adapters/, then rerun --initialize. "
            "Do not create a placeholder or claim connectivity."
        )
    return result

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(DEFAULT_ROOT), help="Project root containing AGENTS.md, Engineering Team/ and Governance Engine/.")
    parser.add_argument("--strict", action="store_true", help="Fail closed unless live provider runtime verification is independently available.")
    parser.add_argument("--initialize", action="store_true", help="Validate all three packages and perform a real configured-adapter smoke check.")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON (default).")
    args = parser.parse_args()
    result = initialize_framework(args.root) if args.initialize else validate_framework(args.root)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.initialize:
        return 0 if result["status"] == "READY_FOR_FIRST_TASK" else 2
    if not result["framework_validated"]:
        return 1
    if args.strict and not result["runtime_adapter_verified"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
