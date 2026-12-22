# Intelligent Brain — Responsibility Boundary

## Purpose

Intelligent Brain is responsible for activating, monitoring, coordinating, and recovering the Intelligent Agent system itself. It is not a project architect, repository analyst, dependency analyst, product implementer, or owner of VS Code project quality.

The connected IDE AI Agent (for example, Kilo Code) is the host execution actor. MCP Server is only the connection and capability gateway.

## 1. Task intake — Brain responsibilities

When a user submits a development task, Intelligent Brain must:

1. Validate that the task brief is present and preserve the user's original intent.
2. Create a task ID and persist the task lifecycle state.
3. Broadcast the same task brief to all exactly 25 canonical Engineers.
4. Collect and validate one independent assessment from each Engineer.
5. Enforce the mandatory 25/25 assessment gate. No implementation is authorized before all 25 valid assessments arrive.
6. Receive and organize assessment outcomes and the plans/dependency declarations supplied by Engineers; do not independently inspect the project or discover technical dependencies.
7. Enforce the 25/25 gate and coordinate workflow release using Engineer-supplied prerequisites. Engineers remain responsible for identifying technical dependencies and file ownership within the project.
8. Track activation, report receipt, workflow progress, QA status, system-internal recovery and consolidated reporting.

Brain may perform only the minimum task classification needed to activate and route Engineers. It must not perform project structure, architecture, dependency, security, build, source, or application analysis in place of Engineers.

## 2. Engineer-owned technical analysis

Each Engineer performs its own domain analysis and owns its technical conclusions and plan.

- Architecture Engineer: inspect project structure, architecture, module boundaries, component relationships and architecture impact; propose architecture changes.
- Frontend Engineer: inspect frontend assets and plan frontend implementation.
- Backend Engineer: inspect backend assets and plan backend implementation.
- AI-ML Engineer: inspect AI/model/inference integration and plan its domain work.
- Every other Engineer: inspect only its own domain and report applicability, findings, risks, missing requirements, proposals, planned files and execution dependencies.
- QA Automation Engineer and QA Testing Engineer: assess their verification scope and perform independent final QA after implementation.

Brain must not duplicate an Engineer's repository inspection, technical design, domain decisions or implementation plan. Brain can request clarification when a report is incomplete or contradictory, and can reject invalid plans or conflicting file ownership.

## 3. What Brain is allowed to inspect

Brain may inspect and validate workflow metadata that it owns:

- Task ID, lifecycle status and persisted assessment count.
- Canonical Engineer identities and report completeness.
- Whether every required assessment is present.
- Whether a plan includes valid file paths and dependency declarations.
- Dependency cycles, unresolved prerequisites and overlapping planned-file claims.
- Evidence shape, provenance fields and gate state.
- QA result scope and repair-owner identity.\n- Individual activation acknowledgements and report-receipt status for each of the 25 Engineers and both QA roles.
- Tool request metadata and actual invocation evidence.

This is workflow validation, not project architecture analysis. Any actual project source, folder layout, build definition, application behavior or architecture inspection belongs to the relevant Engineer or QA owner. QA Testing owns project/build/application discovery; QA Automation owns automation strategy and automated checks. Brain validates submitted evidence structure and consistency only, and returns incomplete/contradictory reports to their owners rather than performing the missing project inspection.

## 4. Tool discovery and installation boundary

Brain may:

- Receive tool requests from Engineers.
- Validate the requester's identity, task-specific reason, package/tool identity and version pin.
- Check the shared registry for an existing tool.
- Create a persisted installation request and return an execution contract to the connected IDE AI Agent.
- Receive and validate the actual installation result and invocation evidence.
- Update workflow state only after real host evidence is supplied.

Brain must not execute `pip install`, package managers, shell commands, installers or host processes itself. It validates the request and returns a pinned install contract to Kilo Code. Kilo Code executes the command and installs every package file directly into `Intelligent Agent/Tools/<tool-id>/`; Engineer-local tool folders and duplicate managed copies are forbidden. Kilo Code verifies the exact version and a real import/invocation, creates `intelligent-tool.json`, and submits command, exit code, target path, version, invocation and artifact evidence through `submit_tool_install_result`. Brain validates that evidence and only then records the verified tool in `Tools/Registry.json`. A request or execution contract is never proof of installation.

## 5. Execution and file-change boundary

Brain does not directly edit project or host files, execute product code, run builds, launch applications or perform Engineer implementation. It issues workflow decisions and execution contracts. The connected IDE AI Agent performs authorized host operations. Domain Engineers remain accountable for product changes in their domains.

System/infrastructure defects inside Intelligent Agent, Brain, dispatcher, internal communication or MCP integration remain Brain-owned for diagnosis and recovery coordination; the connected IDE AI Agent performs authorized host-side repair operations. Every VS Code project defect—including architecture, dependency, source, build, application and project security/integrity issues—belongs to the relevant Domain Engineer or QA Engineer.

## 6. Required development lifecycle

`Task intake → 25-Engineer parallel broadcast → 25/25 validated assessment gate → consolidate reports → dependency/file-ownership coordination → per-Engineer READY_TO_START → parallel domain implementation → Engineer self-tests → integration → independent QA Automation and QA Testing → targeted owner-routed recovery if needed → fresh evidence → Brain re-audit → Task Final Report`

No implementation before 25/25. Independent work runs in parallel; only real dependencies wait. Localized failures must not reset unrelated successful work.

## 7. Explicit non-responsibilities

Brain must not:

- Deeply analyze project structure or architecture instead of Architecture Engineer.
- Decide domain-specific technical solutions instead of the relevant Engineer.
- Create Engineer implementation plans on their behalf.
- Implement product features or fix product defects.
- Install tools or dependencies directly on the host.
- Claim a command, installation, test, repair or application launch happened without host-observed evidence.
- Treat MCP tool discovery as proof that Brain runtime or the full system is healthy.

## 8. Activation and recovery proof\n\nA dispatch request, Engineer folder, MCP tool listing, or aggregate response count is not proof that an Engineer is live and activated. Readiness requires one individually attributable activation acknowledgement and domain/readiness report from each of the exactly 25 Engineers, plus separate reports from QA Automation and QA Testing. Development assessment completion (25/25) is a separate gate from readiness activation.\n\nIf Brain or MCP becomes unavailable, the connected IDE AI Agent may use only an already available, authorized host-side bootstrap route to restore the internal service. Brain must verify the restored API, MCP handshake and actual tool invocation after it returns. If no alternate route or permission exists, preserve the checkpoint and report the exact blocker; do not claim self-recovery.\n\n## 9. Project structure and cleanliness audit ownership

- Architecture Engineer leads inspection of project structure, file placement, ownership boundaries, approved paths and root cleanliness.
- Governance Engineer independently checks protected-file boundaries and verifies that `AGENTS.md` remains unchanged; no Engineer or Brain may edit it without the user's explicit specific permission.
- Sustaining Engineer checks project hygiene and unnecessary/generated artifacts.
- These Engineers inspect the actual VS Code project, report their findings and attach inspectable evidence. Brain only validates the report schema, owner identity, evidence references and workflow state. The Brain must not open, scan, classify, modify or repair project files for this check.
- The readiness baseline's `file_ownership_cleanliness` action is owned by Architecture Engineer and depends on the 25-Engineer activation report, not merely workspace discovery.

## 10. Engineer-discovered dynamic readiness checks

- Every one of the 25 live Engineer activation reports must include `domain_readiness_checks`; an Engineer with no additional domain verification must explicitly submit an empty list.
- A proposed check must have a unique ID prefixed with `domain_<engineer_slug>_`, a title, an actionable verification instruction and non-empty evidence references. Each Engineer may submit no more than 10 proposals in one readiness run.
- The Engineer that proposes a check remains its owner and must execute it and submit the result/evidence. QA Engineers own QA-specific checks. A dynamic check PASS requires matching owner, executor, session ID, actual commands, zero exit code, inspectable artifacts and named PASS checks in `details.domain_check_execution`; a proposal or test plan is never proof of execution.
- After validating all 25 reports, Brain registers valid proposals as additional pending checks, includes them in dependency-aware parallel waves and tracks their evidence. Brain may reject malformed/duplicate proposals but must not invent checks or perform the project inspection.
- The fixed baseline remains mandatory; dynamic checks extend it and cannot replace or bypass any baseline gate.

## 11. Completion and audit

Brain reports only persisted, inspectable evidence. It must distinguish completed, pending, failed, blocked and not-applicable work. It may declare task completion only after all required Engineer and QA gates pass. A static documentation update does not prove runtime enforcement; runtime tests and connected-host verification are still required.

## 10. Protected files

The project-root `AGENTS.md` is protected and must not be modified, moved, renamed or deleted without the owner's explicit, specific permission.
