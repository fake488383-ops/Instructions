"""Tool inventory assessment; no installation or removal is performed."""
from typing import Any

def assess_inventory(items: list[dict[str, Any]], max_tools: int = 150) -> dict[str, Any]:
    names = [str(x.get("name", "")).strip() for x in items]
    duplicates = sorted({n for n in names if n and names.count(n) > 1})
    unnamed = sum(1 for n in names if not n)
    return {"count": len(items), "limit": max(1, int(max_tools)), "within_limit": len(items) <= max_tools,
            "duplicate_names": duplicates, "unnamed_entries": unnamed,
            "recommendation": "REVIEW_UNUSED_TOOLS" if len(items) > max_tools or duplicates or unnamed else "INVENTORY_OK",
            "mutations_performed": False}
