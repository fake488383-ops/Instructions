# AGENTS.md — Intelligent System Entry Point

This file is the project-level discovery and routing entry point only.

When a task requires the project's AI engineering workflow, the connected AI Agent must:

1. Discover and inspect the `Intelligent System/` directory in this repository.
2. Read and follow the authoritative instructions and configuration maintained inside that directory, beginning with:
   - `Intelligent System/Autonomous Intelligent Engine/README.md`
   - `Intelligent System/Autonomous Intelligent Engine/ENGINE POLICY.md`
   - `Intelligent System/Autonomous Intelligent Engine/ENGINE CONFIGURATION.json`
   - The relevant MCP Server documentation and configuration under `Intelligent System/MCP Server/`.
3. Discover the configured MCP connection and connect to the Intelligent System using the available MCP-compatible host.
4. Let the Intelligent System direct the task according to its own current policies, capabilities, and verified state.

Do not duplicate Intelligent System policies, engineering principles, Engineer responsibilities, task workflows, QA procedures, readiness checks, recovery rules, verification requirements, or reporting formats in this root file. Those authoritative details belong inside `Intelligent System/`.

If `Intelligent System/`, its required instructions, or the MCP connection cannot be found or verified, report the actual blocker clearly. Never simulate a connection, assume readiness, or claim an action succeeded without evidence.

Keep this file concise. Update it only when the Intelligent System's discovery location or entry-point routing changes.
