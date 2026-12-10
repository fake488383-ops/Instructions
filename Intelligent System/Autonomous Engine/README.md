# Autonomous Engine

**One engine. Two inseparable capabilities: autonomous execution and continuous self-optimization.**

This folder replaces the former separate `Autonomy Engine` and `Self-Optimization Engine`. There must be only one engine responsible for these capabilities.

## Mission

The engine must not wait for the user to enumerate checks, files, defects or improvements. At the start of every task, and whenever QA/health signals indicate degradation, it proactively inspects the assigned project and Intelligent System, discovers relevant issues, plans work, and directs the already-connected MCP AI Agent to implement safe improvements.

## Responsibilities

- Understand the task, inspect relevant project context and plan execution.
- Proactively discover unlisted defects, missing tests, configuration errors, structural problems, performance bottlenecks, reliability risks, security weaknesses and workflow inefficiencies.
- Analyze changed-file impact, runtime health, verified history and project audit findings.
- Prioritize by impact, confidence, urgency and risk.
- Have the connected AI Agent implement safe in-scope improvements; never stop at recommendations.
- Coordinate focused tests, regression, QA Automation Engineer and QA Testing Engineer.
- Diagnose failures, choose a distinct safe repair strategy, and repeat verification.
- Measure before/after performance and reliability, record evidence, and reuse only independently verified lessons.

## Mandatory autonomous operating loop

1. Inspect the assigned project and Intelligent System at every task start. Do not wait for a checklist from the user.
2. Retrieve relevant verified lessons and inspect framework/MCP/QA health.
3. Run the read-only project audit and impact analysis; discover additional checks based on detected technologies and project structure.
4. Rank all credible findings and improvement opportunities by impact, confidence and risk.
5. Implement all high-value safe in-scope improvements through the connected AI Agent. Create backups/rollback plans for risky changes.
6. Run focused tests, static analysis, build checks and risk-based regression selected from the actual project.
7. Run QA Automation Engineer first, then QA Testing Engineer for actual application/runtime behavior.
8. Re-audit, compare before/after measurements and record exact evidence.
9. For failures, diagnose root cause, use a new safe strategy, repair and repeat affected checks. Continue until verified PASS or a genuine external/approval blocker. Never hide failures or turn unknown into PASS.

## Capabilities in this single engine

- `autonomous_engine.py`: unified inspection, prioritization and execution plan.
- `self_optimization_engine.py`: read-only weakness discovery and audit.
- `self_healing_engine.py`: recovery/retry policy.
- `project_impact_analyzer.py`: changed-file impact and test selection.
- `health_monitor.py`: read-only framework and runtime health checks.
- `self_improvement_engine.py`: evidence-based learning recommendations.
- `evidence_verifier.py`: evidence manifest and artifact integrity checks.

These are internal modules of ONE engine, not independent top-level engines.

## Permissions

### Standing permission — assigned project scope

Without asking repeatedly, the connected AI Agent may read and analyze all files inside the assigned project; inspect configuration, dependencies, Git history, builds, tests, logs and available runtime metrics; run project-local builds/tests/linters/profilers/trusted security scanners; create, update, refactor or remove project-owned source/tests/docs/project-local configuration when safe; install/update/remove task-relevant dependencies in project-local or isolated environments; create backups and rollback plans; and repeat safe diagnose/implement/test/repair cycles.

### Approval remains required

Administrator/elevated access; system-wide or user-profile changes; firewall/antivirus/security-control changes; credentials/tokens/secrets access; paid services/licenses; production data changes; irreversible/destructive operations; deleting user data or project history; changing governance/approval/security policy; and modifying anything outside the assigned project.

**All project permissions are broad and standing, but they are not unrestricted computer/account permissions.** Never silently escalate, weaken security, exfiltrate secrets, delete uncertain dependencies or user data, or claim an unperformed action. Unknown scope or material risk means stop that action and request approval.

## Execution ownership and limitation

The engine coordinates and supplies policy/tools; the connected MCP AI Agent performs actual file edits, commands, builds and runtime actions. A repository instruction cannot force an incompatible host to execute tools or bypass its own permission model. If the host cannot perform an action, report the exact blocker. Never claim autonomous execution, QA or improvement without actual evidence.

## Local checks

```powershell
python "Intelligent System/Autonomous Engine/autonomous_engine.py" --project-root .
python -m unittest discover -s "Intelligent System/Autonomous Engine/tests" -v
```

Repository presence is not runtime verification. Tests, Windows execution, live MCP behavior and real performance gains remain NOT VERIFIED until run in the target environment.


## Adaptive learning (integrated capability)

- `adaptive_learning_engine.py` records task experiences, retrieves relevant VERIFIED lessons, and validates new lessons.
- `experience_history.jsonl` is created locally on first use; it is not committed as runtime history.
- New lessons remain PENDING until independent QA evidence confirms PASS. Only VERIFIED lessons are reused by default.
- This is evidence-gated experience retrieval, not model training; it never blindly replays actions or changes governance automatically.
