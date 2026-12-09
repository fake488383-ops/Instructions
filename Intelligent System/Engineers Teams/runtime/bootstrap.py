"""One-command first-run initialization and readiness gate."""
from __future__ import annotations
import argparse, hashlib, json, platform, subprocess, sys, time
from pathlib import Path
from typing import Any
HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path: sys.path.insert(0, str(HERE))
from capability_registry import validate_registry
from role_index import build_role_index
from project_technology_detector import detect_project
from host_adapter import load_adapter
from connection_bridge import ConnectionBridge
from self_heal import repair_framework_state

def _sha256_files(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(root.glob("*/CAPABILITY_PROFILE.json")):
        digest.update(path.parent.name.encode()); digest.update(path.read_bytes())
        charter = path.parent / "ENGINEER.md"
        digest.update(charter.read_bytes())
    return digest.hexdigest()

def _run_tests(root: Path) -> dict[str, Any]:
    test_dirs = [
        root / "tests",
        root / "QA Testing Engineer" / "tests",
        root.parent / "Agent Adapters" / "Tests",
        root.parent / "Connection Bridge" / "Tests",
        root.parent / "Governance Engine" / "tests",
        root.parent / "MCP Server" / "tests",
    ]
    existing = [p for p in test_dirs if p.is_dir()]
    reports=[]
    quality_runner=root / "QA Automation Engineer" / "scripts" / "test_runner.py"
    if quality_runner.is_file():
        proc=subprocess.run([sys.executable,str(quality_runner)],cwd=str(root),capture_output=True,text=True,timeout=300)
        reports.append({"directory":"QA Automation Engineer/scripts/test_runner.py","returncode":proc.returncode,
                        "passed":proc.returncode==0,"output":(proc.stdout+proc.stderr)[-12000:]})
    for test_dir in existing:
        proc=subprocess.run([sys.executable,"-m","unittest","discover","-s",str(test_dir),"-p","test_*.py"],
                            cwd=str(root),capture_output=True,text=True,timeout=300)
        try:
            relative_directory = str(test_dir.relative_to(root))
        except ValueError:
            relative_directory = str(test_dir.relative_to(root.parent))
        reports.append({
            "directory": relative_directory,
            "returncode": proc.returncode,
            "passed": proc.returncode == 0,
            "output": (proc.stdout + proc.stderr)[-12000:],
        })
    total=len(reports)
    return {"status":"PASS" if total and all(x["passed"] for x in reports) else "FAIL",
            "suites":reports,"suite_count":total}

def run_bootstrap(project_root: str | Path, *, force_full_check: bool = False, skip_host_dispatch: bool = False) -> dict[str, Any]:
    project = Path(project_root).expanduser().resolve()
    if not project.is_dir(): raise ValueError(f"Project root does not exist: {project}")
    runtime_dir = HERE / ".runtime"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    state_file = runtime_dir / "bootstrap_state.json"
    report_file = runtime_dir / "latest_readiness_report.json"
    started=time.time(); checks=[]
    manifest=json.loads((HERE/"FRAMEWORK_PACKAGE_MANIFEST.json").read_text(encoding="utf-8"))
    expected=int(manifest.get("canonical_engineer_count",14))
    registry=validate_registry(HERE,expected)
    checks.append({"name":"canonical_engineer_registry","status":"PASS" if registry["passed"] else "FAIL","details":registry})
    required_paths=[HERE/name for name in manifest.get("shared_required_files",[])]
    # Sibling components are relative to the Intelligent System framework root.
    required_paths += [HERE.parent / name for name in manifest.get("required_sibling_files", [])]
    # Root-level entry files belong to the host project root, not inside Intelligent System/.
    required_paths += [project / name for name in manifest.get("required_root_files", [])]
    missing_required=[str(path) for path in required_paths if not path.is_file()]
    checks.append({"name":"required_framework_files","status":"PASS" if not missing_required else "FAIL","details":{"checked":len(required_paths),"missing":missing_required}})
    if registry["passed"]:
        index=build_role_index(HERE,cache_path=runtime_dir/"role_index.json",expected_count=expected)
        checks.append({"name":"role_index","status":"PASS","details":{"count":index["engineer_count"],"cache":index["cache_status"]}})
    else: checks.append({"name":"role_index","status":"BLOCKED","details":"Registry must pass first."})
    try:
        tech=detect_project(project)
        checks.append({"name":"project_discovery","status":"PASS","details":{"platform":tech["platform"],"files_scanned":tech["files_scanned"],"scan_truncated":tech["scan_truncated"],"technologies":tech["detected_technologies"]}})
    except Exception as exc:
        checks.append({"name":"project_discovery","status":"FAIL","details":f"{type(exc).__name__}: {exc}"})
    tests=_run_tests(HERE)
    checks.append({"name":"framework_unit_tests","status":tests["status"],"details":tests})
    fingerprint=_sha256_files(HERE)
    previous={}
    if state_file.is_file():
        try: previous=json.loads(state_file.read_text(encoding="utf-8"))
        except (OSError,json.JSONDecodeError): previous={}
    adapter_result = load_adapter({"project_root": str(project), "engineers_root": str(HERE)})
    full_check = (
        force_full_check
        or previous.get("profile_fingerprint") != fingerprint
        or previous.get("provider") != adapter_result.provider
        or previous.get("status") != "READY"
    )
    bridge_report={"status":"BLOCKED","reason":adapter_result.reason,"provider":adapter_result.provider}
    local_prechecks_pass=all(item["status"]=="PASS" for item in checks)
    if not local_prechecks_pass:
        bridge_report={"status":"BLOCKED","provider":adapter_result.provider,"reason":"Local framework gates failed; host dispatch is withheld until local checks pass."}
    elif skip_host_dispatch:
        bridge_report={"status":"NOT RUN","reason":"Host dispatch explicitly skipped."}
    elif adapter_result.adapter is not None:
        try:
            bridge=ConnectionBridge(adapter_result.adapter)
            handshake=bridge.handshake()
            if full_check:
                role_checks=bridge.verify_all(HERE)
                bridge_report={"status":role_checks["status"],"provider":adapter_result.provider,"handshake":handshake,"role_verification":role_checks}
            else:
                bridge_report={"status":"PASS","provider":adapter_result.provider,"handshake":handshake,
                               "role_verification":{"status":"SKIPPED_UNCHANGED","reason":"Role profile/charter fingerprint unchanged since verified first run."}}
        except Exception as exc:
            bridge_report={"status":"BLOCKED","provider":adapter_result.provider,"reason":f"{type(exc).__name__}: {exc}"}
    checks.append({"name":"connection_bridge","status":bridge_report["status"],"details":bridge_report})
    if registry["passed"]:
        try:
            repairs = repair_framework_state(HERE, runtime_dir)
        except Exception as exc:
            repairs = {
                "status": "FAIL",
                "repairs": [],
                "error": f"{type(exc).__name__}: {exc}",
                "safety": "Repair failed; no project source or user data was intentionally modified.",
            }
    else:
        repairs = {
            "status": "BLOCKED",
            "repairs": [],
            "safety": "Skipped because the canonical registry is invalid.",
        }
    checks.append({"name": "safe_self_repair", "status": repairs["status"], "details": repairs})
    local_pass = all(
        item["status"] == "PASS"
        for item in checks
        if item["name"] != "connection_bridge"
    )
    # A skipped provider check is diagnostic only and can never establish readiness.
    ready = (
        local_pass
        and not skip_host_dispatch
        and bridge_report["status"] in ("PASS", "SKIPPED_UNCHANGED")
    )
    report={"schema_version":1,"framework":"Engineers Teams + Connection Bridge","status":"READY" if ready else "BLOCKED",
            "first_run_full_role_check":full_check,"engineer_count":registry["engineer_folders"],
            "host_provider":bridge_report.get("provider"),"checks":checks,"duration_seconds":round(time.time()-started,3),
            "python":sys.version,"platform":platform.platform(),"project_root":str(project),
            "limitations":["A CLI being installed does not prove host dispatch capability.",
                           "Independent Engineer activation is PASS only after real host session IDs, completed states and retrievable outputs.",
                           "Product build/EXE/manual GUI tests are task-specific and run during development; framework bootstrap does not fabricate them."]}
    report_file.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    if ready and full_check:
        # Preserve the last full 14-role readiness evidence; latest_readiness_report.json
        # is overwritten on every startup, which would otherwise lose the session IDs.
        (runtime_dir / "readiness_last_full.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8"
        )
    if ready:
        state_file.write_text(
            json.dumps(
                {
                    "status": "READY",
                    "profile_fingerprint": fingerprint,
                    "verified_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    "provider": bridge_report.get("provider"),
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
        )
    else:
        # Never retain a stale READY receipt after a failed or skipped verification.
        if state_file.exists():
            state_file.unlink()
    return report

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root",default=".")
    parser.add_argument("--force-full-check",action="store_true")
    parser.add_argument("--skip-host-dispatch",action="store_true",help="Local framework checks only; never reports full readiness.")
    args=parser.parse_args()
    try: report=run_bootstrap(args.project_root,force_full_check=args.force_full_check,skip_host_dispatch=args.skip_host_dispatch)
    except Exception as exc:
        print(json.dumps({"status":"FAIL","error":f"{type(exc).__name__}: {exc}"},indent=2));return 1
    print(json.dumps(report,indent=2))
    return 0 if report["status"]=="READY" else 2
if __name__=="__main__": raise SystemExit(main())
