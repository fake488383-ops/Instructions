# Intelligent Brain — Meta-Intelligence Domain

Intelligent Brain is the single central decision, governance, learning and verification authority of Intelligent Agent. Its governing architecture is the **Meta-Intelligence Domain**: one top-level intelligence domain that owns the Brain's integrated cognitive and operational capabilities. The migration does not pre-create child domains; child-domain folders are created only after the user's explicit instruction. There is no separate Self-Evolution architecture, Monitor or Evaluation Engine.

## Architecture and capabilities

The architecture contains one integrated capability set:
- Autonomous reasoning, context analysis and evidence interpretation.
- Independent decision-making, strategy selection, planning and adaptation.
- Self-monitoring, state tracking, audit and evidence verification.
- Self-diagnosis and self-repair coordination for Intelligent Agent operational defects.
- Self-learning from evidence-verified outcomes, with revalidation before reuse.
- Self-evolution and self-optimization as capabilities inside this architecture, not separate architectures.
- Capability discovery, proposal, development coordination, verification and controlled integration of new capabilities.

Runtime implementation:
- `Meta-Intelligence Domain/Domain.json` — root-domain identity, hierarchy and growth policy.
- `Meta-Intelligence Domain/Domain.py` — root-domain status entry point.
- `Runtime/MetaIntelligenceDomain.py` — domain registry, gap proposals and explicitly authorized child-domain creation.
- `Runtime/CognitiveArchitecture.py` — integrated capability registry and evidence-gated capability lifecycle.
- `Runtime/AutonomousExecutionController.py` — execution contract, durable action evidence and repeated-failure strategy-change guard.
- `Runtime/RecoveryController.py` — local MCP configuration preflight.

Get the Brain-owned host execution contract with:

```powershell
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --autonomy-contract
```

Record each actual host action outcome so the Brain can checkpoint and prevent unchanged retries:

```powershell
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --record-action-result ACTION_ID STRATEGY_FINGERPRINT PASS "actual command/tool evidence"
```

The connected IDE AI Agent must inspect the actual MCP tools exposed in its current session, pass that exact inventory with `--autonomy-mcp-tools`, and execute the Brain's next directive. A generated contract is not proof that any host action ran.

Query the current architecture and registered capabilities with:

```powershell
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --meta-intelligence-status
```

## Meta-Intelligence hierarchy and controlled growth

The root `Meta-Intelligence Domain/` folder is the only domain folder created by this migration. It starts with zero child domains, as explicitly requested. The Brain can identify and propose a missing child domain from evidence, but `Runtime/MetaIntelligenceDomain.py` refuses to create its folder without an explicit user authorization reference. Each future child domain receives its own `Domain.json`; capabilities remain abilities managed by the capability registry and are not automatically promoted into domains.

## Controlled capability growth

The Brain must identify a genuine capability gap from task evidence, assess whether an extension is necessary, compare possible approaches, select a permitted strategy, and create a reviewable capability proposal. The connected IDE AI Agent performs authorized implementation; the Brain does not execute arbitrary generated code.

A new capability is not active merely because it was proposed or its files exist. Activation requires:
1. A recorded capability proposal with gap evidence, implementation approach, test plan and rollback plan.
2. Authorized implementation and a concrete implementation reference.
3. Focused tests PASS with inspectable evidence.
4. Relevant regression tests PASS with inspectable evidence.
5. Independent QA PASS with inspectable evidence.
6. Fresh Intelligent Brain audit PASS with inspectable evidence.
7. A rollback reference and successful registration in the single capability registry.

Failed gates keep the capability inactive. The Brain must diagnose, revise the approach or roll back; it must never silently change its own source, bypass security, permissions, protected policy or `AGENTS.md`.

## Core responsibilities

- Receive and analyze the user's task brief, clarify goal, constraints and expected outcome, and maintain task identity, lifecycle, checkpoints and evidence.
- Activate all exactly 25 Engineers together for every normal development task and collect their independent assessments before implementation. No implementation starts until the complete 25/25 assessment gate passes. Each APPLICABLE Domain Engineer creates its own technical plan, planned_files and explicit execution_dependencies; after the global gate, Intelligent Agent coordinates the plans into a dependency graph and issues per-deliverable READY_TO_START clearance.
- Require every Domain Engineer to independently decide APPLICABLE/NOT_APPLICABLE for its own domain.
- Coordinate Engineer-owned plans without rewriting them; validate architecture/interface/resource prerequisites, serialize conflicting writes, issue per-deliverable execution clearance, and coordinate domain ownership, file claims and approved file placement.
- Coordinate task-scoped tool discovery and installation requests through Tool Manager.
- Track progress, validate reports, enforce permissions and domain boundaries, inspect test/build/launch evidence, and make evidence-backed PASS/FAIL/BLOCKED decisions.
- Classify every defect using one primary ownership keyword: `PROJECT_DEFECT` means the relevant Domain Engineer owns product/application repair and self-test; `INTELLIGENT_AGENT_DEFECT` means Intelligent Brain owns framework/operational diagnosis, repair decisions, dispatch, verification and closure. The connected IDE AI Agent executes authorized host operations; MCP Server remains passive.
- Coordinate Engineer self-tests, both QA roles, evidence-backed repairs and regression retests through an unbounded evidence-driven recovery controller. Every failed attempt requires new diagnosis/strategy, durable checkpointing, targeted/regression QA and a fresh Brain audit. Pause only for a proven external/authority/safety hard blocker.
- Run Follow AGENTS.md in READINESS_ONLY mode without product development changes.
- During READINESS_ONLY, broadcast activation to all 25 Engineers simultaneously. Each independently submits one report: ACTIVATED/ACTIVATION_FAILED, read-only domain inspection, and findings/evidence. Collect and validate all 25 separate reports (25/25).
- Produce a truthful Task Final Report as a Markdown pipe table.

## Boundaries

- Intelligent Brain owns reasoning directives, decisions, authorization policy, workflow, recovery and verification. The connected IDE AI Agent supplies model inference and performs authorized host operations, commands, builds, tests and GUI interactions through actually exposed MCP capabilities. Brain never pretends to have executed host actions.
- Engineers perform actual technical work only inside their assigned domains.
- MCP Server is only the connection, permission-gated capability and passive raw-evidence gateway. It contains no orchestration or business decisions.
- Tool Manager remains the shared tool-management component.
- Monitoring, audit and verification are internal Brain mechanisms.

## Autonomous execution and loop protection

The Brain must not stop after producing a plan or a next-action JSON object. The connected IDE AI Agent must execute the returned action using the exact tools available in its session, return the real result to Brain, persist the result, and immediately request the next Brain decision. After a failure, the Brain must diagnose from fresh evidence and choose a materially different strategy. `AutonomousExecutionController.py` checkpoints outcomes and rejects an unchanged failed strategy for the same action, preventing an identical retry loop.

Routine project-scoped file operations and declared test/build/diagnostic commands are standing grants in the Brain permission policy; the host MCP gateway still enforces its actual tool scopes. The Brain must not claim that changing its policy file automatically changes MCP server enforcement. If a required MCP tool is absent, run recovery preflight and use only an already exposed authorized client capability. If the unavailable operation is client-side reload/restart and no such capability exists, preserve state and report that precise external boundary.

## MCP recovery

- `Runtime/RecoveryController.py` performs safe local MCP preflight and checkpoints.
- Run `python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --recovery-preflight` when MCP tools are absent.
- A valid local config is not a live handshake. Only actual client-side tool exposure and successful invocation prove the session connection.
- The controller cannot force-restart an unavailable IDE client; it preserves a checkpoint and reports the exact client-side recovery action.

## Layout

- `Runtime/Brain.py` — central runtime, decision gates, workflow and recovery.
- `Runtime/CognitiveArchitecture.py` — unified Meta-Intelligence architecture and verified capability lifecycle.
- `Runtime/RecoveryController.py` — safe MCP configuration preflight and recovery checkpoint.
- `Identity/` — identity, instructions and capability contract.
- `Governance/` — configuration and permission boundaries.
- `Knowledge/` — evidence-verified reusable lessons.
- `Tests/` — Brain, workflow, recovery, cognitive architecture, autonomous execution controller and approval manager regression suites.
- `runtime/` — generated operational state, capability registry and checkpoints.

Plans, file presence and PASS labels are not proof of execution. Every claimed operation requires fresh, inspectable host/MCP evidence.


## One-time standing authorization

The Brain initializes a persistent, revocable standing grant in `runtime/approvals/standing_authorization.json`. Covered actions proceed without repeated YES/NO prompts:

- Project-scoped development, file operations, refactors, architecture changes and migrations, with checkpoints and rollback evidence.
- Task-relevant tools/packages installed only into project-local or Intelligent Agent managed tool environments.
- Project-bound MCP configuration changes in the user's OpenCode/Kilo/VS Code configuration.
- User-level launch/stop/restart of the connected IDE and user-level environment changes, only through capabilities actually exposed by the host.

Inspect or revoke the grant:

```powershell
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --standing-authorization-status
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --standing-authorization-revoke
```

This grant is not Windows administrator permission. Repository policy cannot silently grant UAC elevation, full-disk access, global software installation, firewall/Defender changes, credential access, or bypass MCP/OS controls. Windows and the connected IDE/MCP client continue enforcing those boundaries. The Brain must use the standing grant to repair project-bound MCP configuration or restart the IDE only when the corresponding host capability is actually exposed. If not exposed, it must checkpoint and report the precise host limitation rather than claim success.


## Brain-owned Autonomous Recovery Lifecycle

The Intelligent Brain owns the complete recovery lifecycle through `Runtime/AutonomousRecoveryController.py`. This is an internal Brain mechanism, not a separate authority and not an MCP Server responsibility.

Lifecycle: `DETECT → DIAGNOSE → PLAN → EXECUTE → FOCUSED/REGRESSION TESTS → INDEPENDENT QA → BRAIN AUDIT → COMPLETE`. Failed actions return to diagnosis and require a materially different strategy; repeated identical failed strategies are rejected. Recovery state is checkpointed under `Intelligent Brain/runtime/recovery/` and can resume by case ID.

The connected IDE AI Agent performs actual host/file/command operations and returns evidence. If its execution capability is unavailable, Brain preserves the case and reports `WAITING_FOR_EXECUTOR_CAPABILITY`; it must not pretend that it can restart an unavailable client. Only a structured, evidence-backed external hard blocker can enter `HARD_BLOCKED`. Recovery attempts are bounded to prevent infinite unsafe loops.

CLI: `--recovery-start "failure description" INTELLIGENT_AGENT_FRAMEWORK`, then `--recovery-case-next CASE_ID`; after the IDE agent executes the directive, submit the actual result with `--recovery-record CASE_ID ACTION STRATEGY STATUS "evidence" "{...details...}"`. Use `--recovery-case-status CASE_ID` to inspect the checkpoint.
