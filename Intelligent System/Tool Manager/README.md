# Central Tool Manager

Single shared tool-management entry point for all 25 Engineers.

## Responsibilities

- Discover tools through the connected IDE Agent adapter.
- Deduplicate repeated tool records by tool name and version.
- Track which Engineer roles request each tool in the shared registry.
- Route installation requests through the adapter with an idempotent/deduplication hint.
- Enforce approval for system-wide/global installations.
- Keep tool binaries and virtual environments outside Git; this folder stores registry metadata and manager code only.

## Usage

Engineer entry points import `discover_tools` from this central folder. Engineers retain domain authority to choose what they need; the central manager handles shared discovery and registry operations.

Use project-local or user-level scopes where appropriate. Use isolated environments when incompatible versions are required. The host adapter must enforce actual installation reuse, environment isolation, and access permissions; the registry alone is not proof that a tool is installed.

Run central manager tests with the Intelligent Engine test suite.
