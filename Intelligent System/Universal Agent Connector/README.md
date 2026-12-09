# Universal Agent Connector

Universal connection layer between external AI coding agents and the Intelligent System.

## Responsibilities
- Provide a common integration point for supported AI agents.
- Expose Intelligent System capabilities through a compatible interface such as MCP.
- Exchange task requests, status updates, and results with the Intelligent System.
- Validate connection health and report authentication, permission, or compatibility errors.
- Keep agent-specific configuration separate while using a shared integration contract.

## Boundaries
- Does not select engineers or coordinate engineering work; that responsibility belongs to the Intelligent System.
- Does not implement project tasks itself.
- A folder and configuration files alone do not establish a working connection. Each agent requires a tested adapter/configuration supported by that agent.

## Initial status
Structure created. Runtime server, agent-specific adapters, credentials, and end-to-end connection tests are not yet implemented or verified.
