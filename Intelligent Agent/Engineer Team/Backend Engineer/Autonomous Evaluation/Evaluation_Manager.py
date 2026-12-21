"""Coordinates a Backend Engineer KPI evaluation run."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from Evaluation_Engine import evaluate_metrics

DEFAULT_REGISTRY = Path(__file__).parent / "KPI Ready" / "KPI_Registry.json"


def load_registry(path: str | Path = DEFAULT_REGISTRY) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as stream:
        registry = json.load(stream)
    if registry.get("schema_version") != 1:
        raise ValueError("Unsupported KPI registry schema_version")
    return registry


def run_evaluation(measurements: dict[str, Any], registry_path: str | Path = DEFAULT_REGISTRY) -> dict[str, Any]:
    """Run an evaluation and return a structured evidence-based report."""
    registry = load_registry(registry_path)
    report = evaluate_metrics(measurements, registry["kpis"])
    report["engineer"] = "Backend Engineer"
    report["domain"] = "Autonomous Evaluation"
    report["registry_version"] = registry.get("registry_version", "unknown")
    return report


if __name__ == "__main__":
    print(json.dumps(run_evaluation({}), indent=2))
