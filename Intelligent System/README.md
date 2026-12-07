# Intelligent System

Intelligent System is the central coordination and quality-verification layer between the user's connected AI Agent and the project.

## Architecture

1. **AI Agent** — receives the user's task and performs actual code edits, shell commands, builds, application launches and fixes using its own tools and permissions.
2. **MCP Server** — provides the supported communication interface between the host AI Agent and Intelligent System.
3. **Intelligent System** — coordinates the workflow, invokes the applicable QA Engineer procedures, tracks evidence and decides whether required verification is complete.

The MCP Server is a module inside this folder, not a separate top-level framework.

## Core modules

- `Manual QA Engineer/`: manual, human-style application checks, launch verification and reproducible issue reports.
- `Automation QA Engineer/`: automated tests, regression checks and machine-readable test results.
- `MCP Server/`: server implementation location, dependencies and host connection configuration.

## Default development and QA loop

1. Receive the task through the connected AI Agent.
2. Inspect the existing project and determine the relevant technical domains.
3. The AI Agent implements the requested change.
4. The Automation QA Engineer runs applicable automated tests.
5. The Manual QA Engineer performs applicable real application/UI checks.
6. QA Engineers report reproducible failures with exact evidence to the AI Agent.
7. The AI Agent fixes the issues and reruns the affected checks.
8. Repeat until required checks pass or a blocker is explicitly reported.
9. Record final evidence and mark unrun checks as `NOT VERIFIED`.

## Ownership and limitations

- The AI Agent is the executor for project code, builds, shell commands, application launches and fixes.
- QA Engineers detect, reproduce and report issues; they do not silently modify application code.
- Intelligent System coordinates and verifies the loop. It must not claim work it did not execute or evidence it did not receive.
- MCP transports requests/results only to the extent supported by the connected host and configured server.
- This directory and its configuration are framework scaffolding. A live MCP handshake, real host integration, test run or application launch must be verified separately before being reported as operational.

## Design rule

Do not create a separate Engineer Team or per-domain Engineer folders. Apply domain-specific engineering practices as needed through the connected AI Agent. Keep this system modular and avoid duplicate servers or competing orchestration layers.
