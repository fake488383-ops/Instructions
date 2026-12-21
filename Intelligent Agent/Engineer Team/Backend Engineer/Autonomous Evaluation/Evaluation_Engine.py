"""Evidence-based KPI evaluation for the Backend Engineer."""
from __future__ import annotations
from typing import Any


def _passes(value: float, threshold: float, comparator: str) -> bool:
    if comparator == "min":
        return value >= threshold
    if comparator == "max":
        return value <= threshold
    raise ValueError(f"Unsupported comparator: {comparator}")


def evaluate_metrics(measurements: dict[str, Any], definitions: list[dict[str, Any]]) -> dict[str, Any]:
    """Evaluate supplied measurements; missing evidence is never treated as success."""
    results = []
    measured_weight = 0.0
    earned_weight = 0.0
    missing_required = False
    failed_required = False

    for definition in definitions:
        key = definition["key"]
        required = bool(definition.get("required", True))
        weight = float(definition.get("weight", 1.0))
        threshold = float(definition["threshold"])
        comparator = definition.get("comparator", "min")
        supplied = measurements.get(key)
        value = None
        evidence = None

        if supplied is not None:
            if isinstance(supplied, dict):
                value = supplied.get("value")
                evidence = supplied.get("evidence")
            else:
                value = supplied

        if value is None or evidence in ("", []):
            status = "NOT_MEASURED"
            if required:
                missing_required = True
        else:
            numeric_value = float(value)
            passed = _passes(numeric_value, threshold, comparator)
            status = "PASS" if passed else "FAIL"
            measured_weight += weight
            if passed:
                earned_weight += weight
            elif required:
                failed_required = True

        results.append({
            "key": key, "status": status, "value": value,
            "threshold": threshold, "comparator": comparator,
            "required": required, "weight": weight, "evidence": evidence
        })

    score = round(earned_weight / measured_weight * 100, 2) if measured_weight else None
    if failed_required:
        readiness = "NOT_READY"
    elif missing_required:
        readiness = "NEEDS_EVIDENCE"
    else:
        readiness = "KPI_READY"

    return {
        "readiness": readiness,
        "weighted_score_percent": score,
        "measured_kpi_count": sum(r["status"] in ("PASS", "FAIL") for r in results),
        "passed_kpi_count": sum(r["status"] == "PASS" for r in results),
        "failed_kpi_count": sum(r["status"] == "FAIL" for r in results),
        "not_measured_kpi_count": sum(r["status"] == "NOT_MEASURED" for r in results),
        "results": results
    }
