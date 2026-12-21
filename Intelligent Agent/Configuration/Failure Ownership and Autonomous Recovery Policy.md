# Failure Ownership and Autonomous Recovery Policy

## 1. Mandatory ownership decision

### Canonical failure keywords

Every detected defect MUST be classified into exactly one primary ownership category before repair:

- **PROJECT_DEFECT** (also recorded as `PROJECT_DOMAIN_DEFECT`): the defect is in the user's actual application/product deliverables. The exact responsible Domain Engineer owns diagnosis, implementation repair and domain self-test.
- **INTELLIGENT_AGENT_DEFECT** (also recorded as `INTELLIGENT_AGENT_OPERATIONAL_DEFECT`): the defect is in the Intelligent Agent framework or its operation, including Intelligent Brain, Engineer profiles/activation, dispatcher, internal tests/configuration, evidence/state/readiness mechanisms, MCP Server/gateway integration or Tool Manager coordination. Intelligent Brain owns diagnosis, repair decisions, dispatch, verification and closure.

The deciding factor is **what component is defective**, not where the symptom appeared or which tool reported it. A product defect is never assigned to Intelligent Brain for implementation; a framework defect is never offloaded to a product Domain Engineer.

If Intelligent Brain itself cannot start or execute its recovery logic, the connected IDE AI Agent performs only the authorized restricted bootstrap operation needed to restore/check Brain. This temporary execution fallback does not transfer ownership: once restored, Intelligent Brain resumes diagnosis, control, verification and closure. For an MCP Server/framework-code defect, the connected IDE AI Agent executes authorized code/configuration changes while Intelligent Brain remains the repair owner. MCP Server never gains orchestration authority.

Intelligent Brain MUST classify every failure before assigning repair work. Classify by the underlying root cause and the component/domain that owns the failed behavior, not merely by the tool or file that exposed the symptom.

### A. Project and application engineering defects — Domain Engineer owns the repair

A defect belongs to a Domain Engineer when the underlying fault is in the user's project/application deliverables: application source code, features, business logic, UI, APIs, schemas, data, integrations, project architecture, product-specific build/packaging logic, or product behavior/performance/security/reliability/compatibility.

The relevant Domain Engineer diagnoses, designs and implements the correction only within its own domain, runs domain self-tests and submits inspectable evidence. QA Automation Engineer and QA Testing Engineer independently retest as applicable. Intelligent Brain coordinates, enforces ownership and verifies evidence; it must not take over the Engineer's product-code repair.

### B. Intelligent Agent operational/framework defects — Intelligent Brain owns recovery

A failure belongs to Intelligent Brain when the underlying fault is in operating the Intelligent Agent system itself, including:
- MCP connection, handshake, server/tool discovery, invocation or evidence transport;
- Engineer profile discovery, loading, activation, identity/acknowledgement, activation order or activation-state persistence;
- Brain startup, dispatcher, task/session state, readiness plan/status, workflow routing or recovery-loop control;
- internal evidence schemas, validation contracts, runtime checks, report gates or stale/missing operational evidence;
- Intelligent Agent-owned tests, fixtures, runtime configuration, internal paths, logs, state or Tool Manager coordination;
- handoff/coordination failures between Brain, connected IDE AI Agent and MCP gateway.

Intelligent Brain diagnoses these issues, selects the narrowest system-owned repair path and drives the correction through its authorized operational workflow. If a code/configuration change to Intelligent Agent-owned components is needed, the connected IDE AI Agent executes the authorized workspace operation; Brain remains the decision-maker, repair owner and verifier. MCP Server remains a passive connection/capability/evidence gateway and must not gain orchestration logic.

Do not misroute an internal activation or connection failure to a product Domain Engineer merely because a role such as Networking or DevOps exists. A Domain Engineer is involved only if root-cause evidence proves the issue is in that Engineer's project-domain deliverable.

## 2. Host execution boundary

"Intelligent Agent khud repair kare" means Intelligent Brain autonomously owns diagnosis, repair decisions, sequencing, dispatch, evidence collection and re-audit. It does not mean Brain bypasses the connected host or directly performs unavailable OS operations.

- Connected IDE AI Agent: executes authorized file edits, commands, builds, tests, launches and MCP calls.
- Intelligent Brain: decides what must happen, who owns it, checks returned operation results, persists/validates evidence and dispatches the next step.
- MCP Server: transports MCP requests and exposes bounded authorized host capabilities; it performs no workflow decisions, Engineer routing or retry orchestration.

If the connected IDE AI Agent or MCP is unavailable, Brain uses only an already available authorized recovery channel. It never claims an operation happened when it did not. If no authorized execution channel exists, mark the exact operation BLOCKED and state the capability/authority needed.

## 3. Required recovery lifecycle

Every recoverable issue follows this persisted lifecycle:

1. DETECT: capture exact failure, timestamp, task/session ID and source operation.
2. CLASSIFY: choose PROJECT_DOMAIN_DEFECT or INTELLIGENT_AGENT_OPERATIONAL_DEFECT; record evidence and rationale.
3. ASSIGN: project defect → exact owning Domain Engineer; operational defect → Intelligent Brain recovery queue. Host actions are executed by the connected IDE AI Agent through MCP.
4. DIAGNOSE: identify a demonstrated root cause; hypotheses remain unconfirmed.
5. PLAN: define the smallest safe correction, affected files/operations, permissions, dependencies, rollback and verification criteria.
6. REPAIR: owning Engineer repairs its own domain; Brain coordinates/repairs its own operational workflow through authorized host execution.
7. OWNER SELF-TEST: Domain Engineer tests its change; for Brain-owned repairs, Brain runs internal targeted verification and the connected host executes required commands.
8. QA RETEST: project/application repairs go to relevant independent QA role(s). Intelligent Agent framework repairs go through QA Automation and relevant operational/activation checks; QA Testing is used where a real application/UI behavior is affected.
9. REGRESSION: rerun affected tests and relevant regression suites.
10. RE-AUDIT: Brain validates fresh operation evidence, ownership, scope, state consistency and dependent gates.
11. CONTINUE: if any check still fails, update the issue with new evidence and a materially improved diagnosis/strategy. Do not repeat an unchanged failed action.
12. CLOSE: close only when acceptance criteria and retests pass; recompute overall readiness/completion from fresh evidence.

Persist checkpoints so interrupted recovery resumes from the last verified state. Use per-operation timeouts, exponential backoff, duplicate-failure/no-progress detection, resource limits, attempt evidence and safe rollback. Do not impose a fixed retry count for recoverable failures. Every retry must be based on a fresh diagnosis and materially revised repair or verification strategy; never repeat an unchanged failed action. The connected IDE AI Agent must keep executing the next Brain-dispatched action and re-auditing until all required checks pass or a genuine hard blocker is proven. Self-evolution of Brain-owned runtime/policy/schema/tests requires a pre-change checkpoint, minimal reversible diff, targeted tests, relevant full regression, independent QA, and retain-or-rollback decision. Pause only for a genuine hard blocker: unavailable credentials/authority, missing host capability, external service/hardware dependency, unsafe action or an explicit user decision that is actually required.

## 4. Readiness-only restrictions

During the first Follow AGENTS.md READINESS_ONLY run:
- Brain may autonomously repair Intelligent Agent/MCP/activation/evidence/QA framework infrastructure within existing authorization.
- The connected IDE AI Agent may execute those framework-only repairs.
- Domain Engineers may diagnose product/application build defects, but must not modify product/application source.
- If the product itself requires a code correction, record a precise BLOCKED finding and wait for a separately authorized development task.
- All 25 Engineers are individually activated for verification only; activation does not authorize product implementation.
- AGENTS.md is protected and must remain unchanged.

## 5. Completion and reporting gate

A status report is a checkpoint, not a substitute for recovery. Brain may emit a truthful NOT_READY/BLOCKED checkpoint when it has an actual hard blocker or the user needs visibility, but recoverable internal failures remain in the active recovery queue and the dispatcher continues. Rendering a report must not make the workflow terminal.

The dispatcher may return COMPLETE only when the fresh readiness/completion evaluator explicitly returns its required ready/completed state and all mandatory gates pass. Empty missing-check lists alone are insufficient. Every report distinguishes repaired and retested, still in progress, blocked by a proven external/authority limitation, and unverified/missing evidence.

No fake PASS, fabricated command output, silent abandonment, or weakening/deleting tests to obtain PASS.

## 6. Ownership decision examples

| Observed symptom | Root cause | Repair owner |
|---|---|---|
| App API returns incorrect data | Product backend implementation | Backend Engineer |
| UI crashes on a project screen | Product frontend implementation | Frontend Engineer |
| Project schema migration is wrong | Product data model/migration | Database Engineer |
| MCP handshake fails | Intelligent Agent connectivity/runtime | Intelligent Brain; host execution by connected IDE AI Agent |
| Engineer profile exists but cannot activate | Intelligent Agent activation workflow/profile contract | Intelligent Brain |
| Dispatcher skips a failed check | Brain orchestration/state logic | Intelligent Brain |
| Evidence payload rejected by Brain schema | Internal evidence contract | Intelligent Brain |
| Product tests fail due to application defect | Product defect | Owning Domain Engineer repairs; QA retests |
| Intelligent Agent's own test fixture/API contract is stale | Framework/test ownership | Intelligent Brain coordinates narrowest internal repair; host executes changes |

## 7. Non-negotiable invariants

- Product/application implementation defects are repaired by the owning Domain Engineer, never silently by Intelligent Brain or QA.
- Intelligent Agent operational/framework/connection/activation/recovery defects are owned and driven by Intelligent Brain, not offloaded to unrelated Domain Engineers.
- Connected IDE AI Agent is the authorized host execution actor; it does not replace Brain's orchestration authority.
- MCP Server remains passive.
- QA verifies independently and does not implement product fixes.
- Every repair has inspectable before/after evidence and targeted/regression retest results.
- development_ready/task completion is true only after a fresh full gate, never from an empty queue or a generated report.
