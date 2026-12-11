# Universal MCP Agent Compatibility

Intelligent System is a vendor-neutral MCP server. It can be connected to any AI agent host that implements the required MCP client capabilities; the framework must not depend on a named agent, editor, IDE or vendor.

## Supported host contract

A compatible AI agent host must be able to:
- Launch a local MCP server over stdio.
- Discover the tools exposed by that server.
- Invoke discovered tools and receive/interpret real responses.
- Use its own available project/terminal capabilities for checks that the MCP server cannot perform itself.

Every compatible host connects to the same `Intelligent System/Core Configuration/server.py`. Only the host's MCP client configuration differs. Keep host-specific settings in that host's own configuration; do not create vendor-specific project adapters unless an actual protocol incompatibility is proven.

## First connection handshake

The connected AI agent must:
1. Launch/connect to the MCP server over stdio.
2. Discover the server's actual tools.
3. Invoke `get_system_capabilities`.
4. Invoke `get_workflow_status`.
5. Capture and validate both real responses and the complete request/response round trip.

A saved configuration or visible connected badge is not proof of successful communication.

## First-run Development Readiness Gate — verification only

When the Intelligent System is first introduced into a project, or its readiness/connection is not verified, the root trigger phrases `follow agent.md`, `follow agents.md`, `follow AGENTS.md` and `follow agent roadmap` start the Development Readiness Gate.

This first-run phase is strictly for verification and readiness. It must not implement user-facing features, start project development, or modify application source code. Safe, project-scoped repairs are permitted only when required to make the Intelligent System, MCP connection, connected host, QA environments or verification checks operational.

The gate verifies the live MCP connection and tool invocation, agent-to-server request/response communication, host capabilities, Intelligent System workflow/recovery/evidence tools, exactly the two QA roles and their resources, required isolated QA tools and smoke checks, framework self-tests, existing project/build prerequisites, and evidence/reporting.

The connected AI agent must autonomously repair safely repairable readiness failures and rerun the failed and dependent checks. Continue without an arbitrary retry limit, using a distinct evidence-based strategy after each failure. Never repeat an identical failed action blindly. The gate ends only when every mandatory check has evidence-backed PASS or a genuine external/permission/safety blocker is recorded. No development is allowed before full PASS.

After full readiness PASS, later development prompts use the already verified connection and the normal implementation → QA Automation Engineer → QA Testing Engineer workflow. Do not reinstall already verified tools unnecessarily.

## Multiple AI agent hosts

The framework is agent-neutral and may be configured as an MCP client connection in multiple compatible AI agent hosts. With stdio, each host normally launches its own server process/session against the same server script. Each host must independently pass the handshake and host-capability checks.

Do not assume concurrent agents can safely modify the same project or shared workflow state simultaneously. Before concurrent execution, verify state isolation/locking and define task ownership; otherwise serialize project-changing tasks. The framework must not hard-code vendor names.

## Capability boundary

MCP connectivity does not automatically grant terminal, PowerShell, filesystem, build, EXE-launch or desktop UI access. Verify each required host capability separately and report PASS, FAIL, BLOCKED or NOT_VERIFIED with evidence. Unsupported capabilities must never be silently assumed.
