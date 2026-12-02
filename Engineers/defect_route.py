"""Deterministic defect triage and ownership routing for the 35 Engineers."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path
from typing import Any

RULES = [
 (("requirement","scope","acceptance","user story"), "Requirements Engineer"),
 (("architecture","design pattern","component boundary","dependency direction"), "Architecture Engineer"),
 (("ui","ux","layout","usability","interaction","visual"), "UI UX Engineer"),
 (("frontend","browser","javascript","css","html","render"), "Frontend Engineer"),
 (("backend","service","endpoint","business logic","server"), "Backend Engineer"),
 (("ai","model","llm","prompt","inference","machine learning"), "AI ML Engineer"),
 (("data pipeline","ingestion","etl","transform"), "Data Engineer"),
 (("database","sql","query","index","migration","schema"), "Database Engineer"),
 (("api","webhook","integration","oauth","rate limit"), "API Integration Engineer"),
 (("configuration","config","environment variable","feature flag"), "Configuration Engineer"),
 (("knowledge base","retrieval","document index","taxonomy"), "Knowledge Engineer"),
 (("translation","locale","localization","rtl"), "Localization Engineer"),
 (("accessibility","screen reader","keyboard navigation","wcag"), "Accessibility Engineer"),
 (("security","vulnerability","threat","injection","authentication"), "Security Engineer"),
 (("privacy","personal data","retention","consent"), "Privacy Engineer"),
 (("network","dns","tls","connectivity","firewall"), "Network Engineer"),
 (("cloud","infrastructure","iam","region"), "Cloud Engineer"),
 (("ci/cd","pipeline","deployment","devops"), "DevOps Engineer"),
 (("compiler","cmake","build","linker","toolchain"), "Build Toolchain Engineer"),
 (("asset","resource bundle","icon","font","packaging resource"), "Resources Engineer"),
 (("performance","latency","memory","cpu","profil"), "Performance Engineer"),
 (("scalability","capacity","throughput","load distribution"), "Scalability Engineer"),
 (("reliability","resilience","timeout","failover","recovery"), "Reliability Engineer"),
 (("logging","metrics","tracing","observability","dashboard alert"), "Observability Engineer"),
 (("backup","restore","disaster recovery","rpo","rto"), "Backup Recovery Engineer"),
 (("robot","sensor","actuator","control loop"), "Robotics Engineer"),
 (("analytics","reporting","metric definition","data analysis"), "Data Analysis Engineer"),
 (("statistics","experiment","predictive model","data science"), "Data Science Engineer"),
 (("code review","refactor","maintainability","lint"), "Code Review-Edit Engineer"),
 (("incident","outage","production failure","triage"), "Operations Incident Engineer"),
 (("test","qa","regression","functional","bug","defect"), "QA Testing Engineer"),
 (("automation test","test runner","pytest","unittest","quality gate"), "QA Automation Engineer"),
 (("release","version","installer","release notes","rollback"), "Release Engineer"),
 (("technical direction","engineering coordination"), "Technical Lead Engineer"),
 (("system integration","end-to-end system","subsystem"), "Systems Engineer"),
]

def classify(description: str, roles_root: str | Path | None = None) -> dict[str, Any]:
    text = description.lower()
    scores: dict[str, int] = {}
    for terms, role in RULES:
        score = sum(1 for term in terms if term in text)
        if score:
            scores[role] = scores.get(role, 0) + score
    ranked = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    available = None
    if roles_root:
        available = {p.name for p in Path(roles_root).iterdir() if p.is_dir()}
        ranked = [item for item in ranked if item[0] in available]
    selected = [name for name, _ in ranked[:8]]
    if "QA Testing Engineer" not in selected:
        if available is None or "QA Testing Engineer" in available:
            selected.append("QA Testing Engineer")
    return {"classification": "heuristic_candidate_routing", "requires_orchestrator_review": True,
            "selected_engineers": selected, "scores": dict(ranked),
            "reason": "Keyword-based candidate routing only; inspect project context and Engineer charters before assigning work.",
            "unmatched": not bool(selected)}

def route_defect(defect: dict[str, Any], roles_root: str | Path | None = None) -> dict[str, Any]:
    title = str(defect.get("title", ""))
    description = str(defect.get("description", ""))
    result = classify(f"{title}\n{description}", roles_root)
    return {"defect_id": defect.get("id"), "status": "TRIAGED_PENDING_OWNER_ACCEPTANCE",
            "severity": defect.get("severity", "unclassified"),
            "primary_candidate": result["selected_engineers"][0] if result["selected_engineers"] else None,
            "candidate_engineers": result["selected_engineers"],
            "qa_retest_owner": "QA Testing Engineer",
            "automation_candidate": "QA Automation Engineer",
            "requires_human_or_orchestrator_review": True, "routing_basis": result}

def main() -> int:
    parser = argparse.ArgumentParser(description="Classify and route a defect from JSON")
    parser.add_argument("input", help="JSON file containing id/title/description/severity")
    parser.add_argument("--roles-root")
    parser.add_argument("--output")
    args = parser.parse_args()
    try:
        payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
        result = route_defect(payload, args.roles_root)
        rendered = json.dumps(result, indent=2)
        if args.output: Path(args.output).write_text(rendered + "\n", encoding="utf-8")
        print(rendered); return 0
    except Exception as exc:
        print(f"ERROR: {exc}"); return 2

if __name__ == "__main__":
    raise SystemExit(main())
