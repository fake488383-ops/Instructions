# Intelligent Brain

`Intelligent Brain` is the backend server layer behind `Intelligent Agent`.

## Responsibility

- Provide the server-side runtime for the Intelligent Agent.
- Receive requests from the Intelligent Agent and return structured responses.
- Own backend services required by the Intelligent Agent.
- Keep orchestration decisions and task ownership in the Intelligent Agent layer.
- Expose functionality to external AI clients only through the separate MCP Server integration layer.

## Boundaries

- The MCP Server is a connection gateway; it does not contain business logic or orchestration.
- The Intelligent Agent remains the primary domain and coordinates the Engineer Team.
- Do not modify the repository-root `AGENTS.md`.

## Implementation status

Directory established. Server implementation and its interfaces have not yet been added or verified.
