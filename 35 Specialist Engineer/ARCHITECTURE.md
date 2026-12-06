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
Primary agent owns task execution and coordination. Lowest component count. Progress tracking is performed by the primary agent using the shared task envelope.

## Method 2: Lightweight Supervisor
```text
Primary Agent <-> Lightweight Supervisor
                     |
          Registry / Task State / Gate Checks
                     |
           Relevant Engineer Roles
                     |
            QA + Evidence Review
```
Supervisor reviews selection, ownership, dependencies, state transitions, blockers and acceptance evidence. It does not replace the primary agent's coding runtime and does not create Engineer #36.

## Recommended hybrid preset
- Direct Bridge is the execution mechanism.
- Supervisor policy is enabled as a lightweight control/check layer.
- One task ledger per task; no duplicate state stores.
- No 35-agent fan-out by default.
- Parallel work only when the host proves it can create independent sessions and collect their outputs.
- Sequential execution is the fallback and must not be described as parallel.

## Existing package boundaries
- `Old Framework/Engineering Team` remains the source from which the 35 role files were copied.
- `Old Framework/Governance Engine` is not re-created or required as a second runtime by this package.
- `New Framework` is not modified by this package.
- This folder is a self-contained integration package; copying it into a project does not silently edit that project's root `AGENTS.md`.
