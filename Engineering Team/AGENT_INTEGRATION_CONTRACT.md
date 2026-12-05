# Engineering Team Execution Contract

## Authority
The Engineering Team owns exactly 35 specialist Engineer roles, their complete `ENGINEER.md` charters, `CAPABILITY_PROFILE.json` files, capability schema/registry, domain ownership, assessment standards, implementation work, self-checks and specialist handoffs.

## Required Engineer workflow
1. Use `ENGINEERING_GOVERNANCE.md`, `CONTINUOUS_ENGINEERING_WORKFLOW.md`, the canonical role index and the applicable project context.
2. Maintain the authoritative 35-role capability roster and provide profiles/charters for Governance evaluation. Governance Engine independently evaluates all 35 profiles and owns the final decision about which relevant Engineers to activate; the Engineering Team and user do not self-select or dispatch roles.
3. Before assigning work, read the activated Engineer's complete charter and capability profile. Define one accountable owner, scope, dependencies, acceptance criteria and file boundaries.
4. Each Engineer performs only its own domain implementation and basic self-checks, records actual evidence and completes a traceable handoff.
5. Route cross-domain findings to their accountable Engineer. Do not take over another Engineer's implementation, specialist audit or sign-off.
6. Preserve the separate QA roles: QA Testing Engineer owns independent product testing; QA Automation Engineer owns repeatable automated test engineering.
7. Keep all 35 roles and their required files intact. The Governance Engine is supervisory infrastructure, not Engineer #36.

## Governance boundary
The Governance Engine owns host/runtime detection, provider adapter lifecycle, complete-roster profile evaluation, Engineer selection/activation authority, real session dispatch and collection, task orchestration, monitoring, blocker recovery, evidence coordination and final governance gates. The Engineering Team does not implement or duplicate those runtime-supervision procedures.

For host integration, startup, dispatch, monitoring, recovery and final closure, follow `../Governance Engine/ENGINEERING_CONTRACT.md`. This file governs only the Engineering Team's role and domain responsibilities; it does not promise that a host adapter or independent agent runtime is available.
