# Tool Manager

Tool Manager is a **passive folder and authoritative reference/location only**. It is not an agent, service, manager process, installer, orchestrator, or autonomous worker. It does not make decisions or perform actions. The Engineers and Intelligent Engine perform all tool-related work.

## Required layout

There are no category, domain, registry, installation, configuration, adapter, verification, or cleanup subfolders inside Tool Manager.

All folder-based portable tool payloads must be placed directly at this level. All standalone tool files and launchers must also be placed directly at this level. Do not create Engineer-specific or tool-category subfolders.

```text
Tool Manager/
├── README.md
├── <Tool A>
├── <Tool B>
├── <Tool C>
└── ...
```

The names above are placeholders, not actual installed tools. Do not create empty placeholder folders. Keep the Tool Manager root flat.

Some desktop applications and system packages require installation in their supported host locations and cannot physically reside inside this directory. In those cases, install them in the required host location and manage their ownership, version, configuration, verification evidence, and uninstall decision centrally through Tool Manager. Never fake a portable copy or duplicate an existing installation just to make it appear here.

## Access, ownership, and workflow

- All 25 Engineers are authorized to use relevant tools available through this shared Tool Manager for their assigned domain work and basic self-testing, subject to compatibility, security, licensing, and permission controls.
- Every Engineer must treat this README as the authoritative Tool Manager reference. There are no separate Engineer-local tool stores.
- The Tool Manager directory is only the shared location/reference. It performs no work and has no independent authority or runtime behavior.
- When an Engineer needs a tool, it checks this folder and approved host locations first. If a compatible tool is present, the Engineer uses it. If it is missing, the responsible Engineer may install/place it in this flat folder when it is a portable tool, or install it in its required supported host location when it is a desktop/system package, subject to project permissions and security/licensing rules.
- Intelligent Engine may also perform or coordinate tool discovery, installation, verification, updates, cleanup, and removal through the connected IDE AI Agent and available host adapters. It owns system-level decisions and lifecycle oversight; it does not delegate work to a fictional Tool Manager service.
- The Engineer or Intelligent Engine that performs an action is responsible for recording actual path, version, requester/owner, timestamp, usage, result, and verification evidence in the approved runtime metadata mechanism. Tool Manager itself does not register or track anything.
- MCP Server remains only the connection gateway; it does not own tool orchestration or installation.
- Check compatible existing host/shared installations before installing. Reuse them rather than creating duplicates.
- Validate domain relevance, compatibility, security, licensing, dependencies, host constraints, permissions, and active consumers before changes.
- Paid subscriptions, license purchases, credentials, and high-risk/system-wide changes require Owner approval unless already explicitly authorized.
- Intelligent Engine checks tool usage and may delete/uninstall a managed tool after 30 consecutive days of non-use, but only after verifying active tasks, all Engineer consumers, dependencies, mandatory QA baseline, project references, and rollback requirements. The Engineer or Intelligent Engine performs the actual deletion through the connected host agent; the Tool Manager folder does not.
- Do not commit installers, binaries, caches, virtual environments, recordings, secrets, private data, or generated runtime payloads to Git. Keep actual runtime payloads in approved local storage; keep only safe source/configuration/documentation in the repository.

## QA tools are task-driven

There is **no mandatory or automatically installed basic-tool baseline**. Initial `Follow AGENTS.md` readiness verification must not install pytest, Playwright, Chromium, Node.js, Newman, Allure, Postman, Fiddler, OBS Studio, or any other QA tool merely because it appears on a predefined list. QA Engineers inspect the actual project and assigned task, determine which tools are genuinely needed, check Tool Manager and compatible host installations first, and install only missing tools required for applicable checks. Reuse existing installations and avoid duplicates. Optional tools such as Robot Framework and Appium are considered only when a real task requires them.

Both QA Engineers use the same shared Tool Manager as the other 23 Engineers; their separate responsibilities do not create separate tool stores. QA Automation Engineer owns final end-to-end automated testing. QA Testing Engineer owns final end-to-end manual/application testing. Both perform complete final QA within their respective testing modes after Domain Engineers complete basic self-tests. Their Engineer directories must not contain local `Tools/` folders. Verify actual tool versions and execution/launch checks before reporting success.

## Implementation boundary

This README defines the flat shared location and operating rules only. It does not implement or execute anything. Actual discovery, installation, updates, verification, usage tracking, and deletion must be performed by an Engineer or Intelligent Engine through the connected IDE AI Agent and available host adapters. Do not describe Tool Manager as an autonomous component or claim host operations without live evidence.
