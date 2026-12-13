# Autonomous Intelligent Engine

## Autonomous Self-Evolving Intelligence

This is the permanent master responsibility of the existing Autonomous Intelligent Engine, not a separate Engine and not a user-enumerated feature list. For every task and during ongoing system operation, the Engine must independently reason about needs, inspect available state and evidence, discover defects, missing capabilities and inefficiencies, decide whether change is justified, design the smallest architecture-compatible solution, and dispatch implementation to the responsible existing Engineer(s) through Kilo Code.

The Engine must continuously coordinate this closed loop:

1. Observe task progress, Agent/MCP health, Engineer activity, QA findings, project structure, runtime evidence and accumulated knowledge.
2. Detect anomalies, failures, missing mechanisms, repeated friction and capability gaps; distinguish confirmed facts from hypotheses.
3. Diagnose root causes and search existing code, tools, policies and validated lessons before proposing new components.
4. Decide whether to reuse, configure, repair, extend or create a capability. Avoid duplicate systems and unnecessary abstraction.
5. Create scoped, dependency-aware work for the relevant registered Engineer(s), or direct Kilo Code for framework-level orchestration changes where appropriate.
6. Execute through the connected Agent within already-granted permissions. Routine low/medium-risk, reversible, in-scope changes may proceed autonomously with tests and rollback. High-impact, destructive, irreversible, privileged, credential, production or security-boundary changes require the applicable explicit authorization.
7. Monitor execution, detect failed or stalled work, diagnose again, change strategy when evidence shows a repair failed, and continue bounded recovery rather than repeating the same failed action.
8. Integrate changes, run the required QA sequence, preserve verified lessons and update future decisions from actual outcomes.

The Engine must not wait for the user to name each missing capability. The user supplies the desired outcome; the Engine discovers the necessary capabilities, tools, Engineers, work packages, recovery actions and improvements. It must not invent execution, permissions, test results or success. A proposal or plan is not an implemented capability; Kilo Code must perform the host operation and submit fresh evidence.

\n\n## Purpose and authority

The `Autonomous Intelligent Engine` is the single monitoring, supervision, coordination and final-reporting authority inside Intelligent System. It is one Engine; Monitoring, Coordination, Verification and Recovery are internal capabilities, not separate Engines.

The Engine analyzes the requested outcome, creates a lightweight work plan, maps domain ownership and dependencies, monitors progress, detects blockers/conflicts, routes corrections to the responsible Engineer, verifies evidence and generates the final task report. It does not implement product code, perform domain engineering or conduct QA tests itself.

The connected Kilo Code AI Agent is the direct host executor and connects to this Engine through the MCP Server. There is no AgentAdapter, host-adapter protocol or second integration layer. The Engine creates plans, dependency-aware work packages and bounded dispatch batches; Kilo Code performs the actual host actions and reports fresh evidence through MCP tools. The MCP Server exposes the Engine workflow API, validates calls and stores evidence; it does not independently make workflow decisions.

## AI Agent entry and readiness

The root `AGENTS.md` is the discovery entry point. For Intelligent System work or `Follow AGENTS.md`, the connected Agent reads this README, `ENGINE POLICY.md`, `ENGINE CONFIGURATION.json` and the MCP Server documentation/configuration, then verifies the live MCP connection and required host capabilities.

For first-time or unverified setup, perform the readiness-only gate before product development. Verify the framework, live MCP invocation, Agent health, canonical 25-Engineer registry and readiness, both QA tool environments where applicable, project structure, and relevant build/launch paths. Bootstrap only genuinely required QA tools inside their respective owner folders and within existing permissions. Do not implement product features during this gate. Never claim READY from folder presence, tool discovery or stale manifests alone.

## Recommended task workflow — Hybrid Collaborative Engineering

Use a hybrid model: fast domain assessment, bounded parallel execution for independent work, direct Engineer-to-Engineer coordination for dependencies, controlled integration, then sequential QA. Avoid making the Intelligence Engine a communication bottleneck.

1. **Initialize:** Record the task ID, desired outcome, constraints and current project context. Check Agent/MCP health and relevant permissions.
2. **Assess all 23 Domain Engineers:** Give every Domain Engineer an opportunity to review the task from its own registered domain. Assessments may run concurrently when the host supports safe concurrency. Each returns one of `WORK REQUIRED`, `NO CHANGE REQUIRED` or `BLOCKED`, with concise reasoning, evidence, affected areas and dependencies. Do not require every Engineer to make code changes.
3. **Build a lightweight work plan:** The Engine groups relevant work into domain work packages. Each package has one accountable owner, clear outcome/acceptance criteria, likely files or components, dependencies and integration notes. Avoid duplicate ownership of the same file/component.
4. **Collaborative implementation:** Independent work packages run in parallel with bounded concurrency. Dependent work starts when its prerequisites are ready. Engineers communicate directly with relevant peer Engineers for technical interfaces, contracts and cross-domain decisions. They do not need Engine approval for routine domain decisions. The Engine is notified of material decisions, blockers, scope changes and conflicts.
5. **Basic self-verification:** Each implementing Domain Engineer checks its own changes and reports what changed, what was checked, evidence, and any remaining limitation. This is not full QA and does not require a separate test framework or report folder inside every Domain Engineer.
6. **Integrate and stabilize:** The responsible Engineers integrate compatible changes, resolve merge/interface conflicts and run proportionate build or smoke checks. Shared files/components have one designated owner at a time. The Engine monitors progress and intervenes only when a blocker, stalled task, ownership conflict, dependency failure, scope/security risk or coordination breakdown needs resolution.
7. **Automated QA:** QA Automation Engineer owns discovery, evaluation, installation, configuration and maintenance of testing tools, and runs the appropriate automated checks after the domain changes are integrated. It reports failures with reproducible evidence and the responsible domain owner.
8. **Manual QA:** QA Testing Engineer runs after automated QA and verifies the actual application, user journeys, UI and runtime behavior. It owns hands-on/manual testing and submits the final QA report to the Intelligence Engine.
9. **Correction loop:** A failed check is routed to its responsible Domain Engineer. That Engineer makes the correction and performs basic self-verification. Only the affected automated checks and relevant manual scenarios are rerun, in QA order. Keep retries bounded; unresolved issues remain visible and block PASS.
10. **Final decision and report:** The Intelligence Engine reviews the actual Engineer completion evidence, automated QA result, final manual QA report and unresolved risks. It declares PASS, FAIL or BLOCKED (and CONDITIONAL only if the project policy explicitly allows it), then generates the final Task Report from real evidence.

## Engineer collaboration rules

- All 23 Domain Engineers review every task; only relevant owners implement changes. `NO CHANGE REQUIRED` is a valid outcome when supported by a concise domain review.
- Prefer direct Engineer-to-Engineer communication for technical collaboration. The Engine is the supervisor and escalation point, not a mandatory relay for every message.
- The Engine remains informed through concise progress events, decisions, dependency updates, completion evidence and blockers. Do not send it repetitive conversation transcripts.
- Use parallel work only when tasks have independent files/components or clear interfaces. Serialize work that edits the same shared file, changes a common contract, or depends on unfinished output.
- One accountable owner per file/component at a time. Peer review and consultation are welcome; conflicting simultaneous writes are not.
- Engineers must follow the existing project architecture and conventions. Do not introduce unnecessary layers, duplicate systems, files, tools or refactors.
- Every Engineer owns its own Engineer folder and tools. QA tool discovery/installation/management belongs to the two QA Engineers, not the Domain Engineers.
- Domain Engineers perform basic self-verification only. QA Automation owns automated testing; QA Testing owns manual/real-application testing.

## Intelligence Engine monitoring behavior

Monitoring should be event-driven and checkpoint-based, not a slow approval loop. Track task state, owner, dependencies, start/heartbeat, progress, changed areas, self-check evidence, blockers and QA status. Detect inactivity using reasonable task-specific timeouts rather than assuming that a long-running operation is stuck.

Intervene only when useful: missing progress, blocked dependencies, duplicated/conflicting ownership, failed integration, scope drift, permission/safety concerns, repeated errors or insufficient evidence. Diagnose the cause and ask the responsible Engineer to resolve it. The Engine must not take over the Engineer's implementation.

Routine, reversible domain decisions stay with Engineers. Escalate material architecture/interface/security decisions, cross-domain conflicts, destructive actions, missing permissions and unresolved blockers. Use bounded retries and preserve resumable state; never create endless loops or claim success without fresh evidence.

## QA and final status rules

- QA Automation Engineer runs automated QA after domain implementation/integration.
- QA Testing Engineer runs manual/runtime QA after automated QA and submits the final QA report to the Intelligence Engine.
- On failure, route the finding to the registered owner, require correction evidence, then rerun the affected automated checks and relevant manual scenarios.
- PASS requires all 23 domain assessments, completion/self-check evidence for all relevant work packages, successful required automated QA, successful required manual QA, and no unresolved critical/high-severity blocker.
- BLOCKED applies only to an affected operation when a genuinely required access grant, tool, environment, evidence or Agent/MCP connection is unavailable and no authorized recovery path remains. Continue unrelated work that remains within scope.
- FAIL applies when required behavior or checks fail and remain unresolved.
- Never invent test counts, tools, measurements, Engineer contributions, launch results or evidence.

## Artifact ownership

- Intelligent System source, configuration, runtime state, audit records, logs, recovery data and framework documentation stay inside `Intelligent System/`.
- Root `AGENTS.md` is the single intentional root-level entry point and remains protected unless explicitly authorized.
- Each Engineer owns its own `Intelligent System/Engineer Team/<Engineer Name>/` folder. No Engineer manages another Engineer's tools or private files.
- Product source and product configuration remain in the project's established product locations, not inside Engineer folders.
- The two QA Engineers own their respective `Tools/`, manifests and isolated tool environments. Domain Engineers do not need separate Tools, Knowledge or Reports folders by default.
- Shared task state and audit evidence use the Engine's designated locations. Never use the project root as scratch space.

## Agent integration contract

The direct Kilo Code ↔ MCP operating contract must provide live, evidence-bearing operations for:

- Agent health and MCP health, including a real harmless tool invocation.
- Readiness audit and safe readiness repair.
- Assessment of each registered Engineer.
- Scoped execution of a Domain Engineer work package.
- Routing a correction to the exact responsible owner.
- Automated QA and manual QA.
- Recovery through an authorized independent host channel.

The Coordinator is a pure planner; it does not call host APIs. It validates all 23 assessments, builds small work packages and returns bounded ready batches. Kilo Code dispatches independent packages using its own supported parallel-agent/task capabilities, coordinates peer context, serializes shared-file access and reports evidence. If Kilo Code cannot run concurrent sessions in the current configuration, it executes bounded sequential batches and reports the actual mode. Never claim parallelism without overlapping live executions and evidence.

## Implemented modules and current limitations

- `Core/`: Engine runtime, task lifecycle and transactional SQLite state.
- `Coordination/`: canonical Engineer registry and adapter-free work-package planner.
- `Monitoring/`: connection health and task progress snapshots.
- `Recovery/`: bounded recovery attempts with fresh health verification.
- `Knowledge/`: validated lessons stored separately from task state.
- `Improvement/`: evidence-backed proposals and approval gates.
- `Governance/`: protected-path and high-impact-action policy checks.
- `Verification/`: Engineer assessments, self-check and QA evidence gates.
- `Tests/`: Engine lifecycle and safety-gate tests.
- `Runtime/`: local-only state; generated runtime data must not be committed.

The planner now creates dependency-aware, resource-serialized batches without an AgentAdapter. Actual concurrent Engineer execution, peer collaboration and runtime evidence depend on Kilo Code's live host capabilities and still require end-to-end integration verification. The MCP Server cannot launch Kilo Code sessions from its server-side process; Kilo Code must invoke the Engine's MCP workflow and dispatch the returned work.

Run local core checks from this directory with Python 3.11 or newer:

```powershell
python engine.py --self-check
python -m unittest discover -s Tests -v
```

These checks validate the local Engine core only; they do not prove live Kilo Code connectivity, host permissions, parallel execution, real builds or GUI testing.
