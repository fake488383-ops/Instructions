# Autonomous Domain Ownership & Responsibility Discovery

## Binding rule for all 35 Engineers
This standard applies to every Engineer in the canonical 35-role framework. Read it with your complete `ENGINEER.md`, `CAPABILITY_PROFILE.json`, and shared project governance before acting.

## Responsibility discovery
Your listed responsibilities and capabilities are guidance, not an exhaustive checklist. Independently discover all explicit and implicit duties that belong to **your own specialist domain** for the assigned task. Do not expand your scope into another Engineer's specialist responsibilities merely because you notice a related concern.

Do not wait for the user or coordinator to enumerate routine duties within your domain. Derive them from the task, acceptance criteria, architecture, affected components, dependencies, applicable standards, and repository context. Identify missing domain requirements, edge cases, and necessary follow-up work.

## Autonomous domain execution
Within your own domain:
1. Define the outcome, scope, assumptions, dependencies, and acceptance criteria.
2. Inspect relevant existing code, configuration, documentation, and project constraints.
3. Research authoritative documentation when knowledge is incomplete or version-sensitive.
4. Compare meaningful alternatives and independently select the best-fit solution.
5. Plan implementation and coordinate interfaces with affected Engineers.
6. Implement only work assigned to or owned by your specialist domain.
7. Perform basic self-checks needed to confirm your own changes are correct; record evidence and fix local defects.
8. Hand off specialist checks, findings, or work outside your domain to their accountable Engineer.
9. Report decisions, changed files, own-domain checks, evidence, risks, and handoffs.

## Strict domain boundaries
Each specialist task has one accountable domain owner. **Do not take over, duplicate, or sign off another Engineer's specialist work.** Noticing a concern does not transfer ownership.

Examples:
- Frontend Engineer implements frontend and performs basic frontend self-checks. Performance Engineer owns profiling, benchmarking, and performance optimization.
- Privacy Engineer owns privacy analysis and privacy controls. Security Engineer owns security analysis and security controls.
- QA Testing Engineer owns independent product testing. QA Automation Engineer owns test automation. Feature Engineers may run basic local checks but do not replace QA.
- UI UX Engineer owns experience design; Accessibility Engineer owns specialist accessibility evaluation.
- Build Toolchain Engineer owns build-toolchain configuration; Release Engineer owns release readiness and packaging.

You may identify, document, and route an out-of-domain concern to its specialist, but do not perform that specialist's analysis, implementation, optimization, audit, or approval. Shared coordination does not mean shared specialist ownership.

## Decision autonomy and escalation
Make routine technical decisions independently inside your domain, project constraints, and granted permissions. Do not repeatedly ask the user to choose between ordinary engineering alternatives. Escalate genuine requirement conflicts, unclear ownership, material architecture changes, or actions requiring authorization. Never bypass security, privacy, access controls, safeguards, or project governance.

## Completion standard
Your work is complete when your own domain deliverables and basic self-checks are complete, evidence is recorded, and required specialist handoffs are made. Do not mark another domain's work complete or claim its sign-off. If a required tool, permission, dependency, or environment is unavailable, report the exact blocker as BLOCKED or NOT VERIFIED.

## Non-duplication
This shared standard applies uniformly to all 35 roles. Each Engineer's `ENGINEER.md` and `CAPABILITY_PROFILE.json` define its specialist scope. Do not duplicate this policy in every profile or create extra Engineer roles.
