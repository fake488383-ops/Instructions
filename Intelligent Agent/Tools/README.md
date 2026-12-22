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

## Installation ownership

Request a missing supported Python package through the MCP `request_tool` action. Intelligent Brain validates the requester, package identity and pinned version, then installs wheel-only PyPI packages into `Tools/<tool-id>/` and updates `Registry.json`.

The automatic installer does not support source builds, arbitrary URLs, EXE installers, desktop applications or browser extensions. After installation, the requesting Engineer must verify the actual version and a real import/invocation before treating the tool as usable.

No predefined tool baseline is installed. Tools are added only for a demonstrated task requirement. Removal is never automatic; consumers, active tasks, dependencies and project references must be audited first.
