"""Rule-based architecture and layout assessment; suggestions only."""
from typing import Any

def assess_layout(entries: list[dict[str, Any]]) -> dict[str, Any]:
    paths = [str(item.get("path", "")) for item in entries]
    issues = []
    if any(p.lower().endswith(("main.qml", ".qml")) for p in paths):
        issues.append({"type": "QML_PRESENT", "severity": "REVIEW", "paths": [p for p in paths if p.lower().endswith((".qml", "main.qml"))]})
    names = [p.rsplit("/", 1)[-1].casefold() for p in paths]
    duplicates = sorted({n for n in names if n and names.count(n) > 1})
    if duplicates:
        issues.append({"type": "REPEATED_BASENAMES", "severity": "REVIEW", "names": duplicates})
    return {"status": "REVIEW_REQUIRED" if issues else "NO_RULE_BASED_FINDINGS", "issues": issues,
            "limitation": "Static path heuristics only; no source-code or dependency graph analysis."}
