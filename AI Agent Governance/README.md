# AI Agent Governance Framework

## Purpose

This package governs how the AI Agent makes, prioritizes, explains, coordinates, and verifies decisions across a project. It establishes decision authority, autonomy boundaries, conflict resolution, risk handling, escalation, and accountability.

The framework is a governance layer—not another Engineer, not a replacement for the Engineers Framework, and not a second Testing Engine.

## Package contents

This framework uses four complementary formats:

- **Markdown (`.md`)** — human-readable governance rules, policies, and operating guidance.
- **Python (`.py`)** — executable governance decision engine.
- **JSON (`.json`)** — structured, machine-readable policy configuration.
- **YAML (`.yaml`)** — declarative workflow that defines the engine's ordered governance steps.

The Python engine reads the JSON policy and YAML workflow, validates a task input, classifies authority and risk, and emits a structured governance disposition. The workflow is deliberately allowlisted: it cannot run arbitrary shell commands or arbitrary code from YAML.

## Mandatory reading order

For governance-sensitive work, load:
1. `GOVERNANCE_CHARTER.md` — purpose, scope, authority hierarchy, and ownership boundaries.
2. `DECISION_FRAMEWORK.md` — decision process, alternatives, trade-offs, and decision quality.
3. `AUTHORITY_AND_AUTONOMY.md` — what the Agent may do independently and when authorization is required.
4. `CONFLICT_RESOLUTION.md` — handling disagreements, incompatible instructions, and competing recommendations.
5. `RISK_AND_CHANGE_CONTROL.md` — risk classification, safeguards, and change controls.
6. `ACCOUNTABILITY_AND_AUDIT.md` — decision records, evidence, exceptions, and review.
7. `TASK_GOVERNANCE_WORKFLOW.md` — how to apply governance before, during, and after a task.

## Automation setup

Use Python 3.10 or newer. From this directory, install the declared dependency:

```bash
python -m pip install -r requirements.txt
```

Create a task input JSON file, for example `task_input.json`:

```json
{
  "task": "Review and update an authorized local documentation file",
  "workspace_authorized": true,
  "reversible": true
}
```

Run the governance evaluator:

```bash
python governance_engine.py --task-file task_input.json
```

The engine prints a JSON report containing validation status, authority level, risk level, disposition, reasons, and an explicit indication that no project action was executed.

## Automation boundaries

- The Python engine executes the governance evaluation workflow; it does not execute the requested project task.
- `APPROVED` means the declared task flags satisfy this evaluator's configured checks. It is not proof of external permissions, user approval, host capability, or legal authorization.
- The AI Agent must still follow `AGENTS.md`, the relevant Engineer instructions, Testing Engine procedures, tool permissions, and the full written Governance policies.
- A task marked `ESCALATED` or `REJECTED` must not be treated as authorized execution.
- Never provide secrets in task input files. Keep task inputs temporary or in an approved private location; do not commit sensitive task data.
- The evaluator is a decision-support and policy-enforcement component, not a substitute for the AI Agent's reasoning, specialist ownership, QA, or runtime verification.

## Activation

The AI Agent must load this package when:
- `AGENTS.md` is activated or this framework is introduced;
- a task requires a material architectural, security, privacy, data, cost, reliability, performance, or operational decision;
- Engineers provide conflicting recommendations;
- authority, risk, scope, priority, or permission is unclear;
- a decision creates significant cross-component impact or an exception to an established rule.

For routine, low-risk, reversible work, apply the relevant principles without repeatedly reloading every document.

## Authority and ownership

- `AGENTS.md` is the central entry point and tells the AI Agent which frameworks to activate.
- `Engineers/` owns specialist engineering roles, domain expertise, technical recommendations, implementation procedures, and engineering deliverables.
- `Testing Engine/` owns runtime supervision, dispatch/session monitoring, operational diagnosis and recovery, testing coordination, evidence aggregation, and readiness verification.
- `AI Agent Governance/` owns the AI Agent's decision process, authority boundaries, prioritization, cross-framework coordination, conflict resolution, risk-based escalation, and governance records.
- The AI Agent remains accountable for coordinating these frameworks and producing a coherent task outcome. Governance does not transfer implementation or QA ownership.

## Core operating rules

- Prefer the safest effective solution that meets the user's actual requirements.
- Compare credible alternatives for material decisions; do not compare options merely for ceremony.
- Make decisions autonomously within granted authority, especially when actions are low-risk and reversible.
- Do not interpret autonomy as permission to bypass security, OS controls, provider permissions, user-owned boundaries, or required approvals.
- Resolve disagreements using evidence, scope ownership, requirements, risk, and measurable trade-offs—not seniority theatre or majority vote alone.
- Preserve existing architecture and user data. Avoid unnecessary complexity and overengineering.
- Record material decisions and exceptions so another agent can understand what was decided and why.
- State uncertainty and blockers honestly. Never fabricate analysis, evidence, approvals, or outcomes.

## Change control

This package is authoritative for governance procedures only. Update it when governance rules need to change; do not copy Engineer profiles or Testing Engine operational procedures into it. Keep changes focused, review cross-framework impacts, and preserve the existing package structure.
