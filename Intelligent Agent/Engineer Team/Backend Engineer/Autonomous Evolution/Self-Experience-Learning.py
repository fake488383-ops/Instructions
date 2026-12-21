"""Executable capability module template; filename selects one domain capability."""
from pathlib import Path

CAPABILITY = Path(__file__).stem
DOMAIN = Path(__file__).resolve().parents[1].name.removesuffix(" Engineer")

CAPABILITY_DEFINITIONS = {
    "Self-Testing": {
        "purpose": "Design and inspect domain-specific test coverage.",
        "inputs": [
            "test_results",
            "tests",
            "acceptance_criteria"
        ]
    },
    "Self-Debugging": {
        "purpose": "Analyze errors, logs and reproduction details to isolate likely defects.",
        "inputs": [
            "errors",
            "logs",
            "reproduction_steps"
        ]
    },
    "Self-Code-Review": {
        "purpose": "Inspect proposed code changes for correctness, security and maintainability.",
        "inputs": [
            "diff",
            "changed_files",
            "code"
        ]
    },
    "Self-Refactoring": {
        "purpose": "Identify behavior-preserving refactoring opportunities and required safeguards.",
        "inputs": [
            "code",
            "diff",
            "tests"
        ]
    },
    "Self-Training": {
        "purpose": "Identify knowledge gaps and define focused learning exercises.",
        "inputs": [
            "skill_gaps",
            "learning_resources"
        ]
    },
    "Self-Learning": {
        "purpose": "Retrieve and apply verified lessons relevant to the current task.",
        "inputs": [
            "verified_lessons",
            "task"
        ]
    },
    "Self-Experience-Learning": {
        "purpose": "Compare prior task outcomes to identify reusable patterns.",
        "inputs": [
            "experiences",
            "feedback"
        ]
    },
    "Self-Adaptation": {
        "purpose": "Assess changes in requirements or constraints and propose safe adaptation.",
        "inputs": [
            "constraints",
            "changed_requirements"
        ]
    },
    "Self-Optimization": {
        "purpose": "Identify measurable domain improvements against a baseline.",
        "inputs": [
            "metrics",
            "baseline",
            "target"
        ]
    },
    "Self-Correction": {
        "purpose": "Propose bounded corrections for identified defects or inconsistencies.",
        "inputs": [
            "findings",
            "errors"
        ]
    },
    "Self-Validation": {
        "purpose": "Validate outputs against requirements, evidence and domain boundaries.",
        "inputs": [
            "outputs",
            "acceptance_criteria",
            "evidence"
        ]
    },
    "Self-Automation": {
        "purpose": "Identify repeatable steps suitable for safe automation.",
        "inputs": [
            "workflow",
            "preconditions"
        ]
    },
    "Self-Evolution": {
        "purpose": "Convert verified outcomes into prioritized improvement proposals.",
        "inputs": [
            "verified_lessons",
            "performance_metrics"
        ]
    },
    "Self-Planning": {
        "purpose": "Build an ordered domain plan with dependencies and acceptance checks.",
        "inputs": [
            "requirements",
            "dependencies",
            "acceptance_criteria"
        ]
    },
    "Self-Prioritization": {
        "purpose": "Rank actions by impact, urgency, risk and dependency.",
        "inputs": [
            "tasks",
            "risks",
            "dependencies"
        ]
    },
    "Self-Parallelization": {
        "purpose": "Identify independent work that can safely run concurrently.",
        "inputs": [
            "tasks",
            "dependencies",
            "shared_resources"
        ]
    },
    "Self-Context-Management": {
        "purpose": "Select and summarize only task-relevant context.",
        "inputs": [
            "context",
            "task",
            "history"
        ]
    },
    "Self-Tool-Selection": {
        "purpose": "Select the smallest suitable available toolset for the task.",
        "inputs": [
            "available_tools",
            "requirements"
        ]
    },
    "Self-Execution": {
        "purpose": "Prepare authorized domain actions and report execution evidence accurately.",
        "inputs": [
            "authorized_actions",
            "permissions",
            "execution_results"
        ]
    },
    "Self-Error-Recovery": {
        "purpose": "Classify failures and define bounded recovery and retry conditions.",
        "inputs": [
            "errors",
            "diagnostics",
            "retry_history"
        ]
    },
    "Self-Dependency-Analysis": {
        "purpose": "Map prerequisites, versions, interfaces and blockers.",
        "inputs": [
            "dependencies",
            "versions",
            "interfaces"
        ]
    },
    "Self-Fast-Execution": {
        "purpose": "Remove unnecessary steps while preserving required safeguards.",
        "inputs": [
            "workflow",
            "acceptance_criteria"
        ]
    },
    "Self-Workflow-Optimization": {
        "purpose": "Improve repeatable domain workflows using observed evidence.",
        "inputs": [
            "workflow",
            "metrics",
            "feedback"
        ]
    },
    "Self-Bottleneck-Detection": {
        "purpose": "Detect processing, resource or dependency bottlenecks.",
        "inputs": [
            "metrics",
            "logs",
            "queue"
        ]
    },
    "Self-Task-Decomposition": {
        "purpose": "Split work into small, independently verifiable units.",
        "inputs": [
            "task",
            "requirements",
            "dependencies"
        ]
    },
    "Self-Workload-Balancing": {
        "purpose": "Balance assigned work across available authorized capacity.",
        "inputs": [
            "workload",
            "capacity",
            "priorities"
        ]
    },
    "Self-Queue-Optimization": {
        "purpose": "Sequence pending work to reduce waiting and idle time.",
        "inputs": [
            "queue",
            "dependencies",
            "priorities"
        ]
    },
    "Self-Duplicate-Work-Prevention": {
        "purpose": "Detect overlapping tasks and reuse existing validated results.",
        "inputs": [
            "tasks",
            "completed_work"
        ]
    },
    "Self-Decision-Optimization": {
        "purpose": "Compare feasible actions using evidence, constraints and risk.",
        "inputs": [
            "options",
            "evidence",
            "constraints"
        ]
    },
    "Self-Root-Cause-Analysis": {
        "purpose": "Trace symptoms to evidence-supported underlying causes.",
        "inputs": [
            "errors",
            "logs",
            "findings"
        ]
    },
    "Self-Pattern-Recognition": {
        "purpose": "Identify recurring patterns in current and verified historical data.",
        "inputs": [
            "observations",
            "experiences"
        ]
    },
    "Self-Anomaly-Detection": {
        "purpose": "Compare observations with explicit baselines and detect deviations.",
        "inputs": [
            "observations",
            "baseline",
            "metrics"
        ]
    },
    "Self-Requirement-Analysis": {
        "purpose": "Extract requirements, assumptions, omissions and acceptance criteria.",
        "inputs": [
            "task",
            "requirements"
        ]
    },
    "Self-Conflict-Detection": {
        "purpose": "Identify conflicting requirements, decisions and concurrent changes.",
        "inputs": [
            "requirements",
            "decisions",
            "changes"
        ]
    },
    "Self-Alternative-Generation": {
        "purpose": "Generate feasible alternative approaches with prerequisites.",
        "inputs": [
            "requirements",
            "constraints"
        ]
    },
    "Self-Tradeoff-Analysis": {
        "purpose": "Compare alternatives across quality, cost, speed, complexity and risk.",
        "inputs": [
            "options",
            "criteria"
        ]
    },
    "Self-Predictive-Analysis": {
        "purpose": "Estimate likely risks or capacity issues and label uncertainty.",
        "inputs": [
            "history",
            "metrics",
            "risks"
        ]
    },
    "Self-Regression-Prevention": {
        "purpose": "Identify affected behavior and define targeted regression checks.",
        "inputs": [
            "changes",
            "tests",
            "dependencies"
        ]
    },
    "Self-Edge-Case-Detection": {
        "purpose": "Identify boundary inputs and unusual failure scenarios.",
        "inputs": [
            "requirements",
            "inputs",
            "interfaces"
        ]
    },
    "Self-Compatibility-Checking": {
        "purpose": "Check runtime, platform, version and interface compatibility.",
        "inputs": [
            "runtime",
            "platform",
            "versions",
            "dependencies"
        ]
    },
    "Self-Consistency-Checking": {
        "purpose": "Check artifacts for consistency with approved requirements and conventions.",
        "inputs": [
            "artifacts",
            "requirements",
            "standards"
        ]
    },
    "Self-Change-Impact-Analysis": {
        "purpose": "Map affected components, interfaces, tests and downstream dependencies.",
        "inputs": [
            "changes",
            "components",
            "dependencies"
        ]
    },
    "Self-Risk-Prediction": {
        "purpose": "Identify plausible risks, triggers, severity and mitigations.",
        "inputs": [
            "context",
            "risks",
            "dependencies"
        ]
    },
    "Self-Knowledge-Management": {
        "purpose": "Organize knowledge with provenance, scope and confidence.",
        "inputs": [
            "knowledge",
            "evidence",
            "metadata"
        ]
    },
    "Self-Lesson-Extraction": {
        "purpose": "Extract reusable lessons only from supported outcomes.",
        "inputs": [
            "completed_outcome",
            "evidence"
        ]
    },
    "Self-Skill-Gap-Detection": {
        "purpose": "Identify skill gaps that block or reduce task quality.",
        "inputs": [
            "requirements",
            "skills",
            "performance"
        ]
    },
    "Self-Capability-Discovery": {
        "purpose": "Discover relevant capabilities from trusted available sources.",
        "inputs": [
            "available_capabilities",
            "requirements"
        ]
    },
    "Self-Capability-Validation": {
        "purpose": "Validate discovered capabilities with reproducible checks.",
        "inputs": [
            "capability",
            "validation_results",
            "evidence"
        ]
    },
    "Self-Feedback-Integration": {
        "purpose": "Convert user, QA and runtime feedback into traceable actions.",
        "inputs": [
            "feedback",
            "qa_findings",
            "runtime_results"
        ]
    },
    "Self-Performance-Tracking": {
        "purpose": "Track measurable outcomes against baselines and targets.",
        "inputs": [
            "metrics",
            "baseline",
            "target"
        ]
    },
    "Self-Improvement-Prioritization": {
        "purpose": "Rank improvement opportunities by benefit, evidence, effort and risk.",
        "inputs": [
            "improvements",
            "metrics",
            "risks"
        ]
    }
}

def analyze(context):
    """Run this capability's bounded analysis and return a structured, evidence-aware result."""
    if not isinstance(context, dict):
        raise TypeError("context must be a dictionary")
    if context.get("domain", DOMAIN) != DOMAIN:
        raise ValueError("Cross-domain capability invocation rejected")
    definition = CAPABILITY_DEFINITIONS.get(CAPABILITY)
    if definition is None:
        raise RuntimeError(f"Unknown capability module: {CAPABILITY}")
    task = context.get("task", "")
    evidence = context.get("evidence", [])
    missing = [key for key in definition["inputs"] if key not in context]
    observations = [definition["purpose"]]
    if task:
        observations.append(f"Task scope received: {str(task)[:500]}")
    if evidence:
        observations.append(f"Evidence references supplied: {len(evidence) if isinstance(evidence, list) else 1}")
    actions = [{
        "action": definition["purpose"],
        "required_inputs": definition["inputs"],
        "missing_inputs": missing,
        "next_step": "Use supplied domain evidence to complete this capability's analysis; do not claim implementation or tests without execution records."
    }]
    return {
        "capability": CAPABILITY,
        "domain": DOMAIN,
        "status": "READY_FOR_ANALYSIS" if not missing else "NEEDS_INPUT",
        "purpose": definition["purpose"],
        "observations": observations,
        "actions": actions,
        "missing_inputs": missing,
        "evidence_references": evidence if isinstance(evidence, list) else [evidence] if evidence else [],
        "execution_claimed": False
    }
