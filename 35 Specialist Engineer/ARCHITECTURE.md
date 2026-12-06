# Integration Architecture

## Shared core
```text
User Task
   |
Primary AI Agent (real coding tools)
   |
35 Specialist Engineer Registry
   |
Role selection -> Engineer charter/profile -> scoped work + handoff
   |
QA Automation + QA Testing (when applicable)
   |
Evidence and acceptance gates
```

## Method 1: Direct Bridge
```text
Primary Agent -> Capability Registry -> Relevant Engineer Roles
             -> Native file/terminal/editor tools -> Self-checks -> QA
```
Primary agent owns task execution and coordination. Progress tracking is performed by the primary agent using the shared task envelope.

## Method 2: Lightweight Supervisor
```text
Primary Agent <-> Lightweight Supervisor Policy
                     |
          Registry / Task State / Gate Checks
                     |
           Relevant Engineer Roles
                     |
            QA + Evidence Review
```
Supervisor policy reviews selection, ownership, dependencies, state transitions, blockers and acceptance evidence. It does not replace the primary agent's coding runtime and does not create Engineer #36.

## Recommended hybrid preset
- Direct Bridge is the execution mechanism.
- Supervisor policy is enabled as a lightweight control/check layer.
- One task ledger per task; no duplicate state stores.
- No 35-agent fan-out by default.
- Parallel work only when the host proves it can create independent sessions and collect their outputs.
- Sequential execution is the fallback and must not be described as parallel.

## Existing package boundaries
- `Engineers/` inside this package is the canonical role-file location for this workflow.
- `Old Framework/Engineering Team/` and `Old Framework/Governance Engine/` are archived legacy packages, not runtime dependencies.
- `New Framework` is not modified by this package.
- Copying this folder into a project does not silently edit that project's root `AGENTS.md`.
