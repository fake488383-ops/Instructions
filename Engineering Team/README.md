# 35-Engineer Framework

## Purpose
35 specialist roles provide domain ownership, implementation guidance, collaboration and verification. The configured coding-agent runtime performs execution; the Governance Engine coordinates and supervises it.

## Package layout
Keep `Engineering Team/` and `Governance Engine/` as sibling folders in the project root. Preserve the host project's existing structure.

## Operating rules
- For every task, provide all 35 canonical capability profiles for Governance Engine to evaluate. Governance independently selects and activates only relevant Engineers through real runtime sessions; non-selected roles remain inactive.
- Load the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for each Governance-selected Engineer before activation and implementation.
- `role_selector.py` provides deterministic capability-based ranking; it is advisory and does not itself start an agent session.
- Give each work item one accountable domain owner. Engineers stay within their specialist boundaries.
- Use real host/runtime sessions for independent Engineer execution. A profile read, mock, dry run or parent-agent summary is not dispatch evidence.
- Governance coordinates selection, dispatch, monitoring, recovery and evidence; it is not Engineer #36 and does not replace product QA.
- Development Engineers perform domain self-checks. QA Testing Engineer independently verifies product behavior; QA Automation Engineer owns repeatable automated tests and CI.
- Report unsupported dispatch, missing output, unrun tests and inaccessible diagnostics honestly as BLOCKED or NOT VERIFIED. Never fabricate PASS.

## Authoritative documents
- [Engineering governance](./ENGINEERING_GOVERNANCE.md) — ownership and boundaries.
- [Coding-agent integration contract](./AGENT_INTEGRATION_CONTRACT.md) — host integration and dispatch evidence.
- [Multi-agent execution architecture](./MULTI_AGENT_EXECUTION_ARCHITECTURE.md) — independent runtime execution.
- [Continuous engineering workflow](./CONTINUOUS_ENGINEERING_WORKFLOW.md) — task lifecycle and QA.
- [Engineer capabilities](./ENGINEER_CAPABILITIES.md) — capability discovery and shared utilities.
- [Agent capabilities](./AGENT_CAPABILITIES.md) — system-level capability catalog.
- [Project integration guide](./PROJECT_INTEGRATION_GUIDE.md) — package installation and synchronization.
- [Framework package manifest](./FRAMEWORK_PACKAGE_MANIFEST.json) — package requirements.
- [Governance reporting policy](../Governance%20Engine/Verification/REPORTING_POLICY.md) — report format and status rules.

## Project-specific configuration
`PROJECT_PROFILE.json` and `AGENTIC_AI_ENGINEERING_MAP.md` are optional project overlays. Verify them against the target project before reuse; never assume this repository's example stack applies universally.

Each of the 35 canonical Engineer folders contains `ENGINEER.md`, `README.md` and `CAPABILITY_PROFILE.json`.

## Efficient execution
- Give Engineers scoped tasks, only the context/files they need, clear acceptance criteria and explicit dependencies.
- Reuse verified components and prior evidence only when source and dependency versions still match.
- Independent work may run in parallel when file ownership and interfaces do not conflict; coordinate shared files and dependent work sequentially.
- Each Engineer performs focused self-checks and records evidence. QA Automation selects impacted regression tests; unknown impact requires broader coverage.
- Do not assign implementation changes to irrelevant Engineers or sacrifice domain ownership, security or QA for speed. A full 35-role runtime assessment is reserved for explicit full-team audit/readiness mode; routine tasks use Governance-owned profile evaluation and selective activation.
