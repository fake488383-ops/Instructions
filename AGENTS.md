# Agent Entry Point

This file is the repository-level entry point for AI agents. The complete operating model, roadmap, Golden Rules, governance, permissions, architecture, Engineer responsibilities, readiness workflow, and QA requirements are maintained inside `Intelligent System/`.

## Mandatory discovery

1. Read `Intelligent System/Agent System/README.md` first. It is the authoritative discovery map and explains the required reading order.
2. Read `Intelligent System/Agent System/AGENT_ROADMAP.md` and `Intelligent System/Agent System/GOLDEN_RULES.md`.
3. Read `Intelligent System/Agent System/GOVERNANCE.md`.
4. Read `Intelligent System/README.md`, `Intelligent System/Intelligent Engine/README.md`, and `Intelligent System/Engineer Team/instruction.md`.
5. Read the relevant Engineer's domain instructions and the applicable Engine/runtime policies before acting.

## Essential repository rules

- Communicate with the user in natural Roman Urdu unless another language is explicitly requested. Keep code, commands, technical terms, and proper nouns in their original form.
- Treat `Intelligent System/` as the home of all system instructions, implementation, configuration, tests, reports, logs, and generated artifacts. Do not create project artifacts in the repository root.
- Preserve the established architecture and working behavior. Inspect before changing; make the smallest safe, evidence-backed change.
- Use the single shared Tool Manager and its flat `Intelligent System/Tool Manager/Tools/` directory. Do not create Engineer/category subfolders there.
- The fixed Engineer Team contains exactly 25 roles in the canonical order defined inside `Intelligent System/Engineer Team/instruction.md`.
- The Owner's standing authorization applies to routine actions inside the authorized project/workspace, subject to actual host permissions and safety/security boundaries. Do not repeatedly request per-action approval for ordinary project-local work.
- Never expose secrets or claim a test, capability, integration, or runtime operation passed without actual evidence.

## Readiness gate

When the user says `Follow AGENTS.md` without providing a development task, follow the readiness-only workflow in `Intelligent System/Agent System/GOVERNANCE.md`. Do not begin product feature development until the actual readiness report is `READY_FOR_DEVELOPMENT`.

## Authority

If a summary in this file conflicts with the detailed system documents, follow the authoritative documents inside `Intelligent System/Agent System/`. If system documents conflict with executable runtime behavior, report the discrepancy; documentation does not prove runtime enforcement.
