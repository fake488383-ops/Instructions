# Communication Contract

## Roles

- AI Agent host: executes authorized project commands, edits, tests and IDE interactions.
- MCP server: exposes declared tools, validates requests, coordinates Engineer instructions and records supplied results.
- Engineer Team: provides domain-specific instructions and scoped responsibilities.
- Governance Engine: evaluates reported evidence and policy compliance; it does not replace product QA.

## Required exchange

1. Host starts the configured stdio MCP server.
2. Host performs MCP initialization/handshake and discovers tools.
3. Host calls the relevant tool and supplies task context.
4. Intelligent System returns instructions, constraints or a plan.
5. Host performs the authorized work and reports actual outputs.
6. Verification checks only the evidence actually supplied or accessible.
7. Missing host evidence is NOT VERIFIED, never inferred as PASS.

## Safety

No secrets in messages or logs. Paid, privileged, destructive and production actions require explicit approval. The MCP server must not claim to execute work performed only by the host.
