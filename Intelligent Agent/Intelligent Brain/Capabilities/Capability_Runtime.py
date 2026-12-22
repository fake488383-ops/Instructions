"""Load and invoke only registered, hash-verified Brain capabilities."""
from __future__ import annotations
import hashlib
import importlib.util
import json
from pathlib import Path

CAPABILITY = "Capability_Runtime"
DOMAIN = "Intelligent Brain"
BRAIN_DIR = Path(__file__).resolve().parents[1]
REGISTRY_PATH = Path(__file__).resolve().parent / "Capability_Registry.json"

def _registry():
    if not REGISTRY_PATH.is_file():
        raise ValueError("Brain capability registry is missing.")
    value=json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    if not isinstance(value,dict) or not isinstance(value.get("capabilities"),list):
        raise ValueError("Brain capability registry schema is invalid.")
    return value

def load_capability(name):
    if not isinstance(name,str) or not name.strip():
        raise ValueError("Capability name is required.")
    matches=[x for x in _registry()["capabilities"] if x.get("name")==name and x.get("status")=="ACTIVE"]
    if len(matches)!=1:
        raise ValueError("Capability is not uniquely registered as ACTIVE.")
    manifest=matches[0]
    relative=Path(str(manifest.get("module","")).replace(chr(92),"/"))
    if relative.is_absolute() or ".." in relative.parts or relative.parent!=Path("Autonomous Evolution"):
        raise ValueError("Capability module must be a direct file inside Autonomous Evolution/.")
    source=(BRAIN_DIR/relative).resolve()
    if not source.is_relative_to(BRAIN_DIR.resolve()) or not source.is_file():
        raise ValueError("Capability source is missing or outside Intelligent Brain.")
    expected=str(manifest.get("source_hash","")).removeprefix("sha256:").lower()
    actual=hashlib.sha256(source.read_bytes()).hexdigest()
    if expected!=actual:
        raise ValueError("Capability source hash does not match its approved manifest.")
    spec=importlib.util.spec_from_file_location("brain_capability_"+name,source)
    if spec is None or spec.loader is None:
        raise RuntimeError("Capability module cannot be loaded.")
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if getattr(module,"CAPABILITY",None)!=name or getattr(module,"DOMAIN",None)!="Intelligent Brain":
        raise ValueError("Capability module identity validation failed.")
    entrypoint=manifest.get("entrypoint")
    function=getattr(module,entrypoint,None)
    if not callable(function):
        raise ValueError("Registered capability entrypoint is not callable.")
    return function,manifest

def invoke(name,arguments=None):
    if arguments is None: arguments={}
    if not isinstance(arguments,dict):
        raise ValueError("Capability arguments must be a JSON object.")
    function,manifest=load_capability(name)
    result=function(**arguments)
    try:
        json.dumps(result,ensure_ascii=False)
    except (TypeError,ValueError) as exc:
        raise ValueError("Capability result must be JSON serializable.") from exc
    return {"status":"EXECUTED","capability":name,"version":manifest["version"],
            "result":result,"source_hash":manifest["source_hash"],
            "execution_boundary":"Brain invoked an explicitly registered capability."}
