"""Trusted local administrator for MCP permission requests.
This module is intentionally not registered as an MCP tool. Run it from the
trusted host terminal; a connected MCP client cannot approve its own request.
"""
from __future__ import annotations
import argparse, json, os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

def review_request(policy_path: Path, request_id: str, decision: str, reason: str = "") -> dict[str, Any]:
    path = Path(policy_path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("requests"), list):
        raise ValueError("Permission policy file has an invalid structure.")
    item = next((r for r in data["requests"] if r.get("request_id") == request_id), None)
    if item is None or item.get("status") != "PENDING":
        raise ValueError("Pending permission request not found.")
    normalized = decision.strip().upper()
    if normalized not in {"APPROVE", "DENY"}:
        raise ValueError("decision must be APPROVE or DENY.")
    item["status"] = "APPROVED" if normalized == "APPROVE" else "DENIED"
    item["reviewed_at"] = datetime.now(timezone.utc).isoformat()
    item["reason"] = reason[:1000]
    grants = data.setdefault("grants", [])
    if normalized == "APPROVE" and item["scope"] not in grants: grants.append(item["scope"])
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\\n", encoding="utf-8")
    os.replace(temporary, path)
    return {"status": item["status"], "scope": item["scope"], "granted_scopes": sorted(grants)}

def main() -> int:
    parser = argparse.ArgumentParser(description="Review a pending MCP permission request locally.")
    parser.add_argument("--policy", required=True, type=Path)
    parser.add_argument("--request-id", required=True)
    parser.add_argument("--decision", required=True, choices=("APPROVE", "DENY"))
    parser.add_argument("--reason", default="")
    args = parser.parse_args()
    print(json.dumps(review_request(args.policy, args.request_id, args.decision, args.reason), indent=2))
    return 0

if __name__ == "__main__": raise SystemExit(main())
