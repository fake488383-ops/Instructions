# Autonomous Engine

**One unified engine owns autonomous engineering execution, self-optimization and evidence-based learning.** Its Python modules are internal capabilities, not separate top-level engines or additional agents.

## Mission

The engine interprets the requested outcome through the assigned project's architecture, conventions, dependencies, history and verified runtime context. It independently chooses the appropriate investigation, implementation coordination, capabilities and verification scope. It expands work when impact, uncertainty, shared dependencies, failures or health signals justify it, and avoids indiscriminate audits, unrelated refactoring and overengineering.

## Responsibilities

- Understand the task, inspect relevant project context and coordinate an evidence-based plan.
- Discover and prioritize credible defects, missing tests, configuration problems, structural weaknesses, performance bottlenecks, reliability risks, security concerns and workflow inefficiencies.
- Determine appropriate file placement, naming, implementation conventions and project organization from actual repository patterns.
- Discover required skills, tools and host capabilities; reuse verified capabilities and arrange only genuinely needed missing capabilities within authorized scope.
- Have the connected AI Agent perform actual project edits, commands, builds, launches and repairs; the engine itself does not pretend to be the local executor.
- Coordinate focused automated checks followed by real-application/manual QA where applicable.
- Diagnose failures, select a distinct safe repair strategy, and continue verification until evidence-backed PASS or a genuine blocker.
- Measure before/after results where meaningful and retain only independently verified learning.

## Mandatory operating loop

1. Inspect the task, relevant project context, current framework/MCP/QA health and applicable verified lessons.
2. Perform contextual read-only inspection and impact analysis. Expand to a wider audit only when risk, uncertainty, shared impact or health evidence justifies it.
3. Rank confirmed findings and improvement opportunities by impact, confidence, urgency and risk; distinguish facts from heuristics.
4. Coordinate safe, in-scope implementation through the connected AI Agent. Use backups or rollback plans for risky edits.
5. Select focused tests, static/build checks and risk-based regression based on the actual project and change.
6. Run QA Automation Engineer first, then QA Testing Engineer for real application/runtime behavior when applicable.
7. Reassess failures, repair using a distinct evidence-based strategy, and rerun affected checks. Never convert unknown or unexecuted checks into PASS.
8. Compare before/after evidence, record outcomes and retain only verified lessons.

## Canonical supporting policies

- [AUTONOMOUS_SELF_HEALING_ENGINE.md](../Core%20Configuration/AUTONOMOUS_SELF_HEALING_ENGINE.md) — authoritative recovery cycle, retry behavior, evidence and approval boundaries.
- [UNIVERSAL_MCP_AGENT_COMPATIBILITY.md](../Core%20Configuration/UNIVERSAL_MCP_AGENT_COMPATIBILITY.md) — host capabilities and MCP readiness contract.
- [Core Configuration/README.md](../Core%20Configuration/README.md) — central governance, project architecture, workflow stages and reporting.
- [QA Automation Engineer policy](../QA%20Automation%20Engineer/AUTOMATION_AUTONOMY_POLICY.md) — automated verification.
- [QA Testing Engineer policy](../QA%20Testing%20Engineer/QA_AUTONOMY_POLICY.md) — real application/manual verification.

Do not copy those policies into this file. This README owns the unified engine's mission, coordination loop and module map only.

## Internal modules

- autonomous_engine.py — contextual inspection, prioritization and execution plan.
- self_optimization_engine.py — read-only weakness discovery and audit.
- self_healing_engine.py — recovery support; detailed policy remains in the canonical self-healing document.
- project_impact_analyzer.py — changed-file impact and test selection support.
- health_monitor.py — read-only framework/runtime health checks.
- self_improvement_engine.py — evidence-based improvement analysis.
- adaptive_learning_engine.py — task experience, VERIFIED lesson retrieval and validation.
- evidence_verifier.py — evidence manifest and artifact integrity checks.

## Permissions and execution boundary

The connected AI Agent may perform routine, reversible actions inside the assigned project and authorized isolated environments, using only capabilities actually exposed by its host. Elevated/admin actions, system-wide or user-profile changes, security-control changes, secrets, paid services, production data, irreversible/destructive actions, user-data/history deletion and out-of-project changes remain approval-gated.

The engine coordinates policy and workflow; the connected MCP AI Agent performs actual file edits, shell commands, builds, tests, application launches and desktop interaction. MCP connectivity does not automatically grant those host capabilities. Never claim an action, runtime result, QA result or performance gain without actual evidence.

## Tool and capability management

There is **no fixed numerical tool-count ceiling**. Tool selection and retention are governed by actual task need, compatibility, trust, licensing/cost, security, resource impact, ownership, dependencies and maintenance burden. Reuse verified tools; install only missing tools that materially improve the task; keep tools in their owning isolated QA environment; and remove only obsolete QA-owned tools after confirming no active task or dependency needs them. Never remove shared, project-runtime, user-owned or uncertain resources.

## Evidence-based learning

- adaptive_learning_engine.py records task experiences and retrieves relevant VERIFIED lessons.
- New lessons remain pending until independent verification evidence supports them.
- Revalidate every retrieved lesson against the current project, versions, dependencies and failure context before reuse.
- This is evidence-gated experience retrieval, not model training or blind action replay.
- Do not store secrets, credentials, personal data or unrestricted source dumps.

## Local checks

```powershell
python "Intelligent System/Autonomous Engine/autonomous_engine.py" --project-root .
python -m unittest discover -s "Intelligent System/Autonomous Engine/tests" -v
```

Repository presence is not runtime verification. Windows execution, live MCP behavior, actual QA, and measured performance gains remain NOT_VERIFIED until run in the target environment with evidence.
