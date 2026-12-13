# Architecture Engineer — Tools and Dependencies

## Tool ownership
Discover and maintain the tools needed for the system architecture and technical structure domain. Tool selection must be based on the active task, project stack, compatibility, security, licensing, maintenance health, and measurable benefit.

## Relevant tool categories
- architecture diagramming
- dependency graph tools
- static analysis
- schema and contract validators

## Tool lifecycle
1. Check whether the project already provides a suitable tool.
2. Evaluate alternatives and compatibility before adding dependencies.
3. Prefer established, maintained, least-privilege tools.
4. Install or configure only when authorized and necessary.
5. Pin or constrain versions where reproducibility requires it.
6. Document purpose, version, source, configuration, and removal/upgrade considerations.
7. Verify the tool with a real, minimal operation.

Do not assume any listed category is already installed. Never store secrets in source files or tool documentation.