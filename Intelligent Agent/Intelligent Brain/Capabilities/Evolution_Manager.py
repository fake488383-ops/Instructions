"""Persistent, evidence-gated lifecycle for Intelligent Brain self-evolution."""
from __future__ import annotations
import ast, hashlib, json, re, sqlite3, uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CAPABILITY = "Evolution_Manager"
DOMAIN = "Intelligent Brain"
BRAIN_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BRAIN_DIR / "Runtime" / "brain_evolution.sqlite3"
REGISTRY_PATH = Path(__file__).resolve().parent / "Capability_Registry.json"
DOMAIN_ENGINEERS = {"Architecture Engineer","UI-UX Engineer","AI-ML Engineer","Backend Engineer","Blockchain Engineer","Cross-Platform Engineer","Database Engineer","DevOps Engineer","Digital Twin Engineer","Frontend Engineer","Geospatial Engineer","Governance Engineer","Knowledge Engineer","Networking Engineer","Observability Engineer","Performance Engineer","Privacy Engineer","Quantum Computing Engineer","Release Engineer","Reliability Engineer","Robotics Engineer","Security Engineer","Sustaining Engineer"}
QA_ENGINEERS = {"QA Automation Engineer","QA Testing Engineer"}

def _now(): return datetime.now(timezone.utc).isoformat()
@contextmanager
def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db=sqlite3.connect(DB_PATH, timeout=20); db.row_factory=sqlite3.Row
    try:
        db.execute("PRAGMA busy_timeout=20000")
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("CREATE TABLE IF NOT EXISTS evolution_requests (request_id TEXT PRIMARY KEY, state TEXT NOT NULL, payload TEXT NOT NULL)")
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
def _load(db, rid):
    row=db.execute("SELECT payload FROM evolution_requests WHERE request_id=?",(rid,)).fetchone()
    if row is None: raise ValueError("Unknown evolution request.")
    return json.loads(row["payload"])
def _save(db, item):
    item["updated_at"]=_now()
    db.execute("UPDATE evolution_requests SET state=?, payload=? WHERE request_id=?",(item["status"],json.dumps(item,ensure_ascii=False),item["request_id"]))
def _text(v,label):
    if not isinstance(v,str) or not v.strip(): raise ValueError(label+" is required.")
    return v.strip()

def propose_capability(name, rationale, expected_behavior, owner, planned_files, acceptance_checks, evidence_refs, risk_level="LOW"):
    name=_text(name,"name")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{2,79}",name): raise ValueError("Invalid capability identifier.")
    if owner not in DOMAIN_ENGINEERS: raise ValueError("A domain Engineer must own implementation.")
    if not isinstance(planned_files,list) or not planned_files or not all(isinstance(x,str) and x.strip() for x in planned_files): raise ValueError("planned_files required.")
    normalized_files = [x.replace(chr(92), "/") for x in planned_files]
    if any(Path(x).name.lower()=="agents.md" for x in normalized_files): raise ValueError("AGENTS.md is protected.")
    if any(x.startswith("/") or ".." in Path(x).parts or not x.startswith("Intelligent Agent/Intelligent Brain/") for x in normalized_files):
        raise ValueError("Self-evolution file changes must remain inside Intelligent Agent/Intelligent Brain/.")
    if not isinstance(acceptance_checks,list) or not acceptance_checks or not all(isinstance(x,str) and x.strip() for x in acceptance_checks): raise ValueError("Acceptance checks required.")
    if not isinstance(evidence_refs,list) or not evidence_refs or not all(isinstance(x,str) and x.strip() for x in evidence_refs): raise ValueError("Evidence references required.")
    if risk_level not in {"LOW","MEDIUM","HIGH","CRITICAL"}: raise ValueError("Invalid risk level.")
    item={"schema_version":1,"request_id":uuid.uuid4().hex,"capability":name,"rationale":_text(rationale,"rationale"),
      "expected_behavior":_text(expected_behavior,"expected_behavior"),"owner":owner,"planned_files":list(dict.fromkeys(planned_files)),
      "acceptance_checks":list(dict.fromkeys(acceptance_checks)),"evidence_refs":list(dict.fromkeys(evidence_refs)),
      "risk_level":risk_level,"status":"PROPOSED","assessments":{},"implementation":None,"validation":None,"qa":{},
      "integration":None,"history":[],"created_at":_now(),"updated_at":_now(),
      "safety":{"protected_paths":["AGENTS.md"],"brain_self_execution":False,"connected_ide_agent_executes":True,"rollback_required_on_regression":True}}
    with _connect() as db:
        db.execute("INSERT INTO evolution_requests VALUES (?,?,?)",(item["request_id"],item["status"],json.dumps(item,ensure_ascii=False))); db.commit()
    return item

def record_assessments(request_id, assessments):
    if not isinstance(assessments,list) or len(assessments)!=25: raise ValueError("All 25 independent Engineer assessments are required.")
    expected=DOMAIN_ENGINEERS|QA_ENGINEERS
    names=[x.get("engineer") for x in assessments if isinstance(x,dict)]
    if len(names)!=25 or set(names)!=expected: raise ValueError("Each canonical Engineer must appear exactly once.")
    if any(x.get("decision") not in {"APPLICABLE","REVIEW_ONLY","NOT_APPLICABLE"} or not isinstance(x.get("reason"),str) or not x["reason"].strip() for x in assessments): raise ValueError("Every assessment requires a decision and reason.")
    with _connect() as db:
        item=_load(db,request_id)
        if item["status"]!="PROPOSED": raise ValueError("Request is not awaiting assessment.")
        item["assessments"]={x["engineer"]:{"decision":x["decision"],"reason":x["reason"].strip()} for x in assessments}
        item["status"]=("IMPLEMENTATION_READY" if item["risk_level"] in {"LOW","MEDIUM"} else "BLOCKED") if item["assessments"][item["owner"]]["decision"]=="APPLICABLE" else "REJECTED"
        item["history"].append({"event":"25_ENGINEER_ASSESSMENTS_RECORDED","at":_now()}); _save(db,item); db.commit(); return item

def approve_high_risk(request_id, approval_ref):
    approval_ref=_text(approval_ref,"explicit approval reference")
    with _connect() as db:
        item=_load(db,request_id)
        if item["status"]!="BLOCKED" or item["risk_level"] not in {"HIGH","CRITICAL"}:
            raise ValueError("No high-risk approval is pending.")
        if item["assessments"].get(item["owner"],{}).get("decision")!="APPLICABLE":
            raise ValueError("The owning Engineer must assess APPLICABLE.")
        item["risk_approval"]={"approval_ref":approval_ref,"approved_at":_now()}
        item["status"]="IMPLEMENTATION_READY"
        item["history"].append({"event":"HIGH_RISK_APPROVED","at":_now()})
        _save(db,item); db.commit(); return item

def mark_implementation_started(request_id, execution_ref):
    with _connect() as db:
        item=_load(db,request_id)
        if item["status"]!="IMPLEMENTATION_READY": raise ValueError("25/25 assessment gate and owner applicability required.")
        if item.get("qa"):
            item.setdefault("qa_history",[]).append(item["qa"])
        item["qa"]={}
        item["validation"]=None
        item["status"]="IMPLEMENTATION_IN_PROGRESS"; item["implementation"]={"execution_ref":_text(execution_ref,"execution_ref"),"started_at":_now()}
        item["history"].append({"event":"IMPLEMENTATION_STARTED","at":_now()}); _save(db,item); db.commit(); return item

def record_validation(request_id,evidence):
    if not isinstance(evidence,dict): raise ValueError("Validation evidence object required.")
    result=evidence.get("result","PASS")
    if result not in {"PASS","FAIL"}: raise ValueError("Validation result must be PASS or FAIL.")
    commands=evidence.get("commands"); artifacts=evidence.get("artifacts")
    if not isinstance(commands,list) or not commands or not all(isinstance(x,str) and x.strip() for x in commands): raise ValueError("Actual command evidence required.")
    if not isinstance(artifacts,list) or not artifacts or not all(isinstance(x,str) and x.strip() for x in artifacts): raise ValueError("Inspectable validation artifacts required.")
    checks=evidence.get("checks")
    if not isinstance(checks,list) or not checks or any(not isinstance(x,dict) for x in checks): raise ValueError("Validation check evidence required.")
    if result=="PASS" and (evidence.get("exit_code")!=0 or any(x.get("status")!="PASS" for x in checks)):
        raise ValueError("Validation PASS requires exit_code=0 and all checks PASS.")
    if result=="FAIL" and not any(x.get("status")=="FAIL" for x in checks):
        raise ValueError("Validation FAIL requires at least one explicit failing check.")
    with _connect() as db:
        item=_load(db,request_id)
        if item["status"]!="IMPLEMENTATION_IN_PROGRESS": raise ValueError("Implementation must be started before validation.")
        expected=set(item["acceptance_checks"])
        observed={x.get("name") for x in checks}
        if expected-observed: raise ValueError("Missing acceptance checks: "+", ".join(sorted(expected-observed)))
        item.setdefault("validation_attempts",[]).append({"result":result,"evidence":evidence,"at":_now()})
        if result=="FAIL":
            item["status"]="IMPLEMENTATION_IN_PROGRESS"
            item["history"].append({"event":"VALIDATION_FAILED_REPAIR_REQUIRED","at":_now()})
        else:
            item["validation"]=evidence; item["status"]="QA_PENDING"
            item["history"].append({"event":"FOCUSED_VALIDATION_PASS","at":_now()})
        _save(db,item); db.commit(); return item

def record_qa(request_id,engineer,result,evidence):
    if engineer not in QA_ENGINEERS or result not in {"PASS","FAIL"}: raise ValueError("Only the two QA Engineers can submit PASS/FAIL.")
    if not isinstance(evidence,dict) or not evidence.get("commands") or not evidence.get("artifacts"): raise ValueError("QA requires actual commands and inspectable artifacts.")
    checks=evidence.get("checks")
    if not isinstance(checks,list) or not checks or any(not isinstance(x,dict) for x in checks): raise ValueError("QA check evidence is required.")
    if result=="PASS" and (evidence.get("exit_code")!=0 or any(not isinstance(x,dict) or x.get("status")!="PASS" for x in checks)):
        raise ValueError("QA PASS requires exit_code=0 and all checks PASS.")
    if result=="FAIL" and not any(isinstance(x,dict) and x.get("status")=="FAIL" for x in checks):
        raise ValueError("QA FAIL requires at least one explicit failing check.")
    with _connect() as db:
        item=_load(db,request_id)
        if item["status"]!="QA_PENDING": raise ValueError("QA is not pending.")
        if engineer in item["qa"]: raise ValueError("Duplicate QA result.")
        item["qa"][engineer]={"result":result,"evidence":evidence,"at":_now()}
        if result=="FAIL": item["status"]="ROLLBACK_REQUIRED"
        elif set(item["qa"])==QA_ENGINEERS: item["status"]="INTEGRATION_READY"
        _save(db,item); db.commit(); return item

def integrate(request_id,manifest):
    required={"name","module","version","entrypoint","test_command","source_hash"}
    if not isinstance(manifest,dict) or not required.issubset(manifest): raise ValueError("Complete capability manifest required.")
    if any(not isinstance(manifest[key],str) or not manifest[key].strip() for key in required): raise ValueError("Manifest fields must be non-empty strings.")
    if not re.fullmatch(r"[A-Fa-f0-9]{64}", manifest["source_hash"].removeprefix("sha256:")): raise ValueError("source_hash must be a SHA-256 hex digest.")
    normalized_module=manifest["module"].replace(chr(92),"/")
    module_path=Path(normalized_module)
    if module_path.is_absolute() or ".." in module_path.parts or module_path.parent!=Path("Autonomous Evolution"):
        raise ValueError("Registered capability module must be a direct file inside Autonomous Evolution/.")
    source_path=(BRAIN_DIR/module_path).resolve()
    if not source_path.is_relative_to(BRAIN_DIR.resolve()) or not source_path.is_file():
        raise ValueError("Capability source file must exist inside Intelligent Brain before integration.")
    actual_hash=hashlib.sha256(source_path.read_bytes()).hexdigest()
    if actual_hash.lower()!=manifest["source_hash"].removeprefix("sha256:").lower():
        raise ValueError("Capability source hash does not match the integration manifest.")
    try:
        syntax_tree=ast.parse(source_path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError) as exc:
        raise ValueError("Capability source must be readable and syntactically valid.") from exc
    identity={}
    functions=set()
    for node in syntax_tree.body:
        if isinstance(node,(ast.Assign,ast.AnnAssign)):
            targets=node.targets if isinstance(node,ast.Assign) else [node.target]
            for target in targets:
                if isinstance(target,ast.Name) and target.id in {"CAPABILITY","DOMAIN"}:
                    value=node.value
                    if isinstance(value,ast.Constant): identity[target.id]=value.value
        elif isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
            functions.add(node.name)
    with _connect() as db:
        item=_load(db,request_id)
        if identity.get("CAPABILITY")!=item["capability"] or identity.get("DOMAIN")!="Intelligent Brain":
            raise ValueError("Capability source identity must match its name and Intelligent Brain domain.")
        if manifest["entrypoint"] not in functions:
            raise ValueError("Capability entrypoint must be a top-level function in the module.")
        if item["status"]!="INTEGRATION_READY" or any(item["qa"][q]["result"]!="PASS" for q in QA_ENGINEERS): raise ValueError("Validation and both independent QA PASS results required.")
        if manifest["name"]!=item["capability"]: raise ValueError("Manifest identity mismatch.")
        REGISTRY_PATH.parent.mkdir(parents=True,exist_ok=True)
        registry=json.loads(REGISTRY_PATH.read_text(encoding="utf-8")) if REGISTRY_PATH.exists() else {"schema_version":1,"managed_by":"Intelligent Brain","capabilities":[]}
        if any(x.get("name")==item["capability"] and x.get("status")=="ACTIVE" for x in registry["capabilities"]): raise ValueError("An active capability with this name is already registered.")
        entry={**manifest,"status":"ACTIVE","request_id":request_id,"activated_at":_now()}
        registry["capabilities"].append(entry); temp=REGISTRY_PATH.with_suffix(".tmp")
        temp.write_text(json.dumps(registry,indent=2),encoding="utf-8"); temp.replace(REGISTRY_PATH)
        item["integration"]=entry; item["status"]="ACTIVE"; item["history"].append({"event":"CAPABILITY_REGISTERED","at":_now()})
        _save(db,item); db.commit(); return item

def rollback(request_id,evidence):
    if not isinstance(evidence,dict) or not evidence.get("rollback_ref") or not evidence.get("verification_artifacts"): raise ValueError("Verified rollback evidence required.")
    with _connect() as db:
        item=_load(db,request_id)
        if item["status"] not in {"ROLLBACK_REQUIRED","ACTIVE"}: raise ValueError("Rollback is not valid in current state.")
        if item["status"]=="ACTIVE" and REGISTRY_PATH.exists():
            registry=json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
            for entry in registry["capabilities"]:
                if entry.get("request_id")==request_id: entry.update({"status":"ROLLED_BACK","rolled_back_at":_now()})
            temp=REGISTRY_PATH.with_suffix(".tmp"); temp.write_text(json.dumps(registry,indent=2),encoding="utf-8"); temp.replace(REGISTRY_PATH)
        item["status"]="IMPLEMENTATION_READY"; item["rollback"]=evidence
        item["history"].append({"event":"ROLLBACK_VERIFIED_RETRY_ALLOWED","at":_now()})
        _save(db,item); db.commit(); return item

def get_request(request_id):
    with _connect() as db: return _load(db,request_id)
def list_requests():
    with _connect() as db: return [json.loads(x["payload"]) for x in db.execute("SELECT payload FROM evolution_requests ORDER BY rowid DESC").fetchall()]
def capability_status():
    registry=json.loads(REGISTRY_PATH.read_text(encoding="utf-8")) if REGISTRY_PATH.exists() else {"capabilities":[]}
    return {"capability":CAPABILITY,"domain":DOMAIN,"status":"AVAILABLE","active_capabilities":[x for x in registry.get("capabilities",[]) if x.get("status")=="ACTIVE"],
      "pending_evolutions":[x for x in list_requests() if x["status"] not in {"ACTIVE","REJECTED","ROLLED_BACK"}],
      "execution_boundary":"Brain governs; connected IDE Agent executes."}
