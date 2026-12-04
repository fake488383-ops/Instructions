# Optional Root AGENTS.md Integration Template

> Optional reference only. Use when creating or updating a project's root `AGENTS.md`; do not load this template as active instructions when a root `AGENTS.md` already exists. Preserve project-specific rules.

## 1. Engineer Framework Entry

Keep the root file concise: point to the canonical framework and load detailed documents incrementally. This template does not replace the root `AGENTS.md` or integration contract.
- The canonical specialist framework is the complete `Engineering Team/` directory at the project root.
- Before substantial implementation, read:
  - If present, `Engineering Team/PROJECT_PROFILE.json` and the project responsibility map; treat them as project-specific overlays and verify they match the current project.
  - `Engineering Team/ENGINEERING_GOVERNANCE.md`
  - `Engineering Team/AGENT_INTEGRATION_CONTRACT.md`
  - `Engineering Team/AUTONOMOUS_DOMAIN_OWNERSHIP.md`
  - `Engineering Team/CONTINUOUS_ENGINEERING_WORKFLOW.md`
  - `Engineering Team/MULTI_AGENT_EXECUTION_ARCHITECTURE.md`
- Discover the actual project structure and inspect relevant existing components before planning edits.
- For every activated Engineer, read its complete `ENGINEER.md` and `CAPABILITY_PROFILE.json`; do not rely on folder names or summaries alone.
- Apply the autonomous responsibility-discovery standard to every activated Engineer. Its listed duties are not an exhaustive checklist; it must infer and own all relevant work in its domain.

## 2. Engineer Coordination
- Use the existing Engineering Coordination Engine and configured adapters. Do not create duplicate orchestrators, execution adapters, or a separate Governance Engine.
- Assess the canonical 35 roles for task relevance. For normal tasks activate the smallest sufficient team based on scope, risk, and dependencies; do not launch all 35 for every localized change.
- Assign one accountable domain owner per work item, with explicit acceptance criteria, dependencies, and file boundaries.
- Each Engineer independently analyzes the task, project context, implicit domain duties, edge cases, risks, applicable standards, dependencies, and downstream/lifecycle impacts. It chooses and executes the best proportionate solution within its role and granted permissions, then verifies and reports its work.
- Independent Engineer execution requires a real runtime session, runtime-generated session ID, retrievable output, and role-specific evidence. Parent-agent analysis, dry-runs, mocks, and role-labelled summaries do not count.
- Use full 35-role mode only for an explicit or justified project-wide health audit. All 35 must have distinct completed, verifiable sessions for a PASS.

## 3. Continuous Engineering and QA
- Follow `Engineering Team/CONTINUOUS_ENGINEERING_WORKFLOW.md` throughout development.
- Engineers self-check their own domain changes during implementation.
- QA Automation Engineer owns repeatable automated tests, test harnesses, and CI quality gates.
- QA Testing Engineer independently verifies behavior, integration, regression, and user journeys; it routes defects to the responsible Engineer and independently retests fixes.
- Do not create another QA Engineer or a separate Governance Engine.
- Involve Release Engineer for release-bound work.
- Run relevant checks during implementation, after integration, and before completion; scale checks to task risk.
- Do not report a feature complete while required QA, regression, build, or runtime checks remain failed or blocked.

## 4. Evidence and Honest Status
- Record activated roles, work-item ownership, runtime session IDs, changed files, commands, tests, logs, artifacts, defects, retests, and unresolved risks.
- Distinguish DISCOVERED, LOADED, ASSESSED, DISPATCHED, RUNNING, COMPLETED, VERIFIED, and INTEGRATED.
- Use PASS, FAIL, PARTIAL, BLOCKED, NOT RUN, NOT VERIFIED, and NOT APPLICABLE accurately.
- Never claim an agent ran, a test passed, a build succeeded, or an executable launched without direct evidence.
- Provider quota exhaustion, missing credentials, unavailable runtime features, and permission denials must be reported as blockers, not bypassed.

## 5. Safety and Project Integrity
- Follow the existing project architecture and its verified technology profile. Never impose the example Qt/C++/Python stack on another project.
- Do not introduce or prohibit technologies based on another project's profile; follow the current project's verified requirements.
- Protect unrelated files, user data, secrets, and external systems.
- Use least privilege. Obtain applicable authorization for destructive, irreversible, privileged, deployment, or externally consequential actions.
- Do not create duplicate framework copies or arbitrary root-level files.
