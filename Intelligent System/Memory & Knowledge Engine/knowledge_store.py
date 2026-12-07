"""Evidence-backed durable project knowledge with local lexical retrieval."""
from __future__ import annotations

import json
import os
import re
import tempfile
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

_ALLOWED_CATEGORIES = {"architecture", "convention", "decision", "integration", "verified_setup", "quality"}
_SECRET_PATTERNS = [
    re.compile(r"(?i)\b(password|passwd|api[_-]?key|access[_-]?token|client[_-]?secret)\s*[:=]"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
]
_LOCK = threading.RLock()


def _read(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"schema_version": 1, "facts": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("facts"), list):
        raise ValueError("Knowledge store schema is invalid.")
    return data


def remember_fact(store_path: str | Path, category: str, fact: str, evidence: str) -> dict[str, Any]:
    """Persist a verified project fact; refuse secrets and unsupported claims."""
    category = category.casefold().strip()
    fact, evidence = fact.strip(), evidence.strip()
    if category not in _ALLOWED_CATEGORIES:
        return {"status": "FAIL", "reason": f"Allowed categories: {sorted(_ALLOWED_CATEGORIES)}"}
    if not fact or not evidence:
        return {"status": "FAIL", "reason": "A fact and its evidence reference are required."}
    if any(pattern.search(fact) for pattern in _SECRET_PATTERNS):
        return {"status": "FAIL", "reason": "Potential secret detected; credentials must never enter project knowledge."}

    path = Path(store_path)
    with _LOCK:
        data = _read(path)
        record = {
            "id": uuid.uuid4().hex,
            "category": category,
            "fact": fact,
            "evidence": evidence,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        data["facts"].append(record)
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                         prefix="knowledge-", suffix=".tmp", delete=False) as stream:
            json.dump(data, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
            temporary = Path(stream.name)
        os.replace(temporary, path)
    return {"status": "PASS", "fact_id": record["id"], "category": category, "evidence": evidence}


def search_facts(store_path: str | Path, query: str, limit: int = 5) -> dict[str, Any]:
    """Retrieve evidence-backed facts using transparent lexical token overlap."""
    if not query.strip():
        return {"status": "FAIL", "reason": "Search query is required.", "results": []}
    limit = max(1, min(int(limit), 20))
    terms = set(re.findall(r"[a-z0-9+#./-]+", query.casefold()))
    with _LOCK:
        data = _read(Path(store_path))
    ranked = []
    for item in data["facts"]:
        text = f"{item.get('category', '')} {item.get('fact', '')}".casefold()
        matched = terms & set(re.findall(r"[a-z0-9+#./-]+", text))
        if matched:
            ranked.append((len(matched), item))
    ranked.sort(key=lambda pair: (-pair[0], pair[1].get("created_at", "")), reverse=False)
    return {"status": "PASS", "retrieval": "lexical", "results": [item for _, item in ranked[:limit]],
            "total_matches": len(ranked)}
