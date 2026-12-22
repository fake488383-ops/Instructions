# Shared Tools Library

This folder is the single shared store for managed tools used by Intelligent Brain, the connected IDE AI Agent and all 25 Engineers.

## Layout

Each managed tool is installed directly into its own folder:

```text
Tools/
├── Registry.json
├── README.md
└── <tool-id>/
    ├── intelligent-tool.json
    └── <installed package files>
```

There is no `Installed/` subfolder and no Engineer-local Tools directory.

Each `intelligent-tool.json` manifest records `tool_id`, `package`, exact pinned `version`, `installer` (`Connected IDE AI Agent`), `installed_at`, the relative `path`, `verification: PASS`, and `evidence_artifacts`. The Brain's `Registry.json` is updated only after Kilo Code submits and Brain validates the actual install, version and invocation evidence.

## Installation ownership

Request a missing supported Python package through the MCP `request_tool` action. Intelligent Brain validates the requester, task-specific reason, package identity and pinned version, checks the shared registry, and returns a persisted host-installation contract. The connected IDE AI Agent (Kilo Code) executes the exact install command and places every package file inside `Intelligent Agent/Tools/<tool-id>/`. Kilo Code then verifies the installed version and performs a real import/invocation, creates `intelligent-tool.json` in that tool folder, and submits actual command, path, version, invocation and artifact evidence through `submit_tool_install_result`. Brain records the verified tool in `Registry.json`; it never runs pip, shell commands or installers.

Kilo Code's managed host-install contract supports pinned PyPI Python wheels only; source builds, arbitrary URLs, EXE installers, desktop applications and browser extensions are not supported by this managed package flow. Kilo Code must verify the exact installed version and a real import/invocation before submitting success evidence. The requesting Engineer may then use the verified shared tool; it must not create a duplicate local copy.

No predefined tool baseline is installed. Tools are added only for a demonstrated task requirement. Removal is never automatic; consumers, active tasks, dependencies and project references must be audited first.
