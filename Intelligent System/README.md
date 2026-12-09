# Intelligent System

The central controller that connects supported external AI coding agents with the Engineer Team.

## Responsibilities
- Provide the agent integration and communication interface (such as MCP).
- Maintain supported agent connection and configuration details.
- Receive and analyze tasks from connected agents.
- Select and assign relevant engineers from the Engineer Team.
- Coordinate work, monitor progress, and verify reported results.
- Return task status, errors, and results to the connected agent.

## Structure
- `README.md` — central system purpose, responsibilities, and integration guidance.
- `Engineer Team/` — specialized engineering roles and their instructions.

All Intelligent System configuration, connector logic, and integration files belong directly in this folder. Do not create a separate connector subfolder.

## Connection status
This README defines the intended architecture. A working connection requires an implemented and tested runtime interface, agent-compatible configuration, permissions, and end-to-end connection tests. Documentation alone does not establish a live connection.
