"""Evidence-gated experience memory for Adaptive Intelligence Engine."""
from __future__ import annotations
import json, re, uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VALID_OUTCOMES = {"PASS", "FAIL", "BLOCKED", "NOT_VERIFIED"}

def _now() -> str:
    return datetime.now(timezone.utc).isoformat()

def _tokens(value: str) -> set[str]:
    return {x for x in re.findall(r"[a-zA-Z0-9_+#.-]{2,}", value.lower())}

def _read(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            item = json.loads(line)
            if isinstance(item, dict) and item.get("experience_id"):
                rows.append(item)
        except json.JSONDecodeError:
            continue
    return rows

def _write(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text("".join(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for x in rows), encoding="utf-8")
    temp.replace(path)

def record_experience_entry(path: Path, task_summary: str, category: str, outcome: str, lesson: str, evidence_reference: str = "") -> dict[str, Any]:
    if not all(isinstance(x, str) and x.strip() for x in (task_summary, category, outcome, lesson)):
        raise ValueError("Task summary, category, outcome aur lesson required hain.")
    outcome = outcome.strip().upper()
    if outcome not in VALID_OUTCOMES:
        raise ValueError("Outcome PASS, FAIL, BLOCKED ya NOT_VERIFIED hona chahiye.")
    if len(task_summary) > 2000 or len(lesson) > 3000 or len(evidence_reference) > 1000:
        raise ValueError("Experience field allowed length se zyada hai.")
    item = {"experience_id": str(uuid.uuid4()), "created_at": _now(), "task_summary": task_summary.strip(),
            "category": category.strip(), "outcome": outcome, "lesson": lesson.strip(),
            "evidence_reference": evidence_reference.strip(), "learning_status": "PENDING", "validation": None}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n")
    return {"status": "RECORDED_PENDING_VALIDATION", "experience_id": item["experience_id"], "learning_status": "PENDING"}

def search_experience_entries(path: Path, query: str, category: str = "", include_pending: bool = False) -> dict[str, Any]:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query required hai.")
    terms, matches = _tokens(query), []
    for item in _read(path):
        state = item.get("learning_status")
        if state != "VERIFIED" and not (include_pending and state == "PENDING"):
            continue
        if category and item.get("category", "").casefold() != category.casefold():
            continue
        text = " ".join(str(item.get(k, "")) for k in ("task_summary", "category", "lesson"))
        score = len(terms & _tokens(text))
        if score:
            matches.append((score, item))
    matches.sort(key=lambda pair: (pair[0], pair[1].get("created_at", "")), reverse=True)
    return {"status": "READY", "count": len(matches), "experiences": [{**x, "relevance_score": s} for s, x in matches[:20]], "trusted_only": not include_pending}

def validate_experience_entry(path: Path, experience_id: str, verification_status: str, verification_evidence: str, verifier: str) -> dict[str, Any]:
    status = verification_status.strip().upper()
    if status not in VALID_OUTCOMES or not verification_evidence.strip() or not verifier.strip():
        raise ValueError("Valid verification status, evidence aur verifier required hain.")
    rows = _read(path)
    item = next((x for x in rows if x["experience_id"] == experience_id), None)
    if item is None:
        raise ValueError("Experience ID nahi mila.")
    if item.get("learning_status") != "PENDING":
        raise ValueError("Sirf PENDING experience validate ho sakta hai.")
    item["validation"] = {"status": status, "evidence": verification_evidence.strip(), "verifier": verifier.strip(), "validated_at": _now()}
    item["learning_status"] = "VERIFIED" if status == "PASS" else "REJECTED"
    _write(path, rows)
    return {"status": item["learning_status"], "experience_id": experience_id}
