# Agent System — Authoritative Discovery Hub

This directory contains the authoritative operating instructions for agents working in this repository. Root `AGENTS.md` is intentionally only an entry point. The substantive roadmap, Golden Rules and governance policies live here.

## Single entry point and discovery contract

The repository-root `AGENTS.md` is a minimal discovery pointer, not the operating manual. Whenever an AI Agent receives a task governed by Intelligent System, it must:

1. Discover `Intelligent System/Agent System/README.md` from the repository root.
2. Read this document and follow the required reading order below before making task decisions.
3. Use the single Intelligent System MCP Server and the existing Intelligent Engine; do not create a second coordinator or bypass the system workflow.
4. If the Intelligent System directory, this document, or the required MCP connection is unavailable, report the precise `BLOCKED` or `NOT VERIFIED` state. Never claim discovery, connection, readiness, or execution without evidence.

The detailed operating principle, task lifecycle, permissions, readiness gate, QA requirements, recovery, evidence rules, and report contract belong in the documents inside `Intelligent System/Agent System/` and the relevant component READMEs. Keep root `AGENTS.md` limited to discovery/routing and its separately retained repository-level conventions; do not copy these procedures back into it.

## Required reading order

1. [Agent Operating Roadmap](AGENT_ROADMAP.md) — overview, component map, fixed 25-role table, task lifecycle and reporting flow.
2. [Golden Rules](GOLDEN_RULES.md) — permanent agent behavior and end-to-end ownership.
3. [Governance, Permissions, Readiness and QA](GOVERNANCE.md) — standing authorization, boundaries, readiness-only workflow, development QA gate, architecture conventions and report contract.
4. `../README.md` — system setup and component overview.
5. `../Intelligent Engine/README.md` — Engine behavior, runtime and evidence boundary.
6. `../Engineer Team/instruction.md` — canonical Engineer order and universal domain-autonomy contract.
7. Relevant Engineer-specific instructions and implementation/configuration files.

## Authority and maintenance

- This directory is the source of truth for agent-wide operating policy and roadmap.
- Component READMEs explain implementation and setup; they must link back here instead of maintaining conflicting copies of universal rules.
- Engineer-specific files define domain-specific practices and may add detail, but cannot weaken the fixed team order, safety boundaries, standing authorization, evidence rules or QA gate.
- If documentation disagrees with runtime behavior, inspect the implementation and report the gap. A written rule is not proof that a capability is implemented or active.
- Keep all system instructions and generated artifacts inside `Intelligent System/`. The repository root `AGENTS.md` remains a small discovery pointer.
