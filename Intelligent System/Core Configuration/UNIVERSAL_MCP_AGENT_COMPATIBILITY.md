# Universal MCP Agent Compatibility

Intelligent System is an MCP server and is not tied to a specific AI coding agent, editor, IDE, or vendor.

## Supported host contract

Any AI agent host can use this framework when it supports all of these MCP client capabilities:

- Launch a local MCP server using stdio.
- Discover tools exposed by the server.
- Invoke discovered tools and receive their real responses.

The host connects to the same `Intelligent System/Core Configuration/server.py`. Only the host's MCP settings differ. Keep those settings in the host's own configuration; do not create vendor-specific project adapters unless a real protocol incompatibility is demonstrated.

## First connection handshake

After connecting, the agent must invoke:

1. `get_system_capabilities`
2. `get_workflow_status`

A visible connected badge or saved configuration is not sufficient. Both calls must return real responses.

## Host capability checks

MCP tool connectivity does not automatically grant terminal, PowerShell, filesystem, build, EXE-launch, or desktop UI access. During the first Development Readiness Gate, verify each capability separately and report PASS, FAIL, BLOCKED, or NOT_VERIFIED with evidence.

## Agent-neutral roles

The connected AI agent is the implementation agent. The only framework engineer roles are:

- QA Automation Engineer
- QA Testing Engineer

Do not hard-code CLINE, Kilo Code, VS Code, or another product as the required implementation agent.

## Readiness-only first run

The first time the Intelligent System folder is introduced into a project, the `follow agent roadmap` trigger runs the complete Development Readiness Gate. Later task runs reuse the same single MCP stdio connection, perform a live handshake and task-specific checks, and do not repeat already verified installations. The first gate verifies the MCP connection, project technology and structure, QA framework resources, isolated QA tool installation and smoke tests, framework self-tests, and existing build/launch targets. It must not implement features or modify application source code.

Use a persistent safe recovery cycle with new strategies and independent retests until PASS or a genuine external/safety blocker. Do not repeat identical failed actions blindly. Never report readiness PASS while a required check is failed, blocked, unverified, or missing evidence.
