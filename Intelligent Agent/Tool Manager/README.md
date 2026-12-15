# Tool Manager

Centralized flat storage and lifecycle owner for all managed tools used by the 25 Engineers.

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
- Tool Manager is the only owner authorized to install, update, store, register, move, or uninstall managed tools.
- Engineers identify a domain need, request access or a missing tool through Intelligent Engine/Tool Manager, and use approved shared installations. They never independently install, update, move, or delete managed tools.
- Intelligent Engine coordinates requests and enforces policy. MCP Server remains only the connection gateway; Tool Manager is not a separate Engine or service.
- Check compatible existing host/shared installations before installing. Reuse them rather than creating duplicates.
- Validate domain relevance, compatibility, security, licensing, dependencies, host constraints, permissions, and active consumers before changes.
- Paid subscriptions, license purchases, credentials, and high-risk/system-wide changes require Owner approval unless already explicitly authorized.
- Record tool name, version, actual install path, requesting Engineer, supported domains, action, timestamp, result, and verification evidence in the runtime's approved metadata mechanism. Do not create a Registry subfolder here.
- Before removal, check active tasks, all consumers, dependencies, mandatory QA baseline, and rollback requirements. A tool unused for 30 days is only a cleanup candidate, never an automatic deletion trigger by itself.
- Do not commit installers, binaries, caches, virtual environments, recordings, secrets, private data, or generated runtime payloads to Git. Keep actual runtime payloads in approved local storage; keep only safe source/configuration/documentation in the repository.

## Mandatory QA baseline

QA Automation Engineer:
- Python pytest
- Python Playwright + Chromium browser runtime
- Node.js runtime + Newman CLI
- allure-pytest + Allure Commandline

QA Testing Engineer:
- Postman desktop
- Fiddler Everywhere
- OBS Studio
- Chrome or Microsoft Edge with verified built-in DevTools

Robot Framework and Appium are optional, not unconditional baseline requirements.

Both QA Engineers use the same shared Tool Manager as the other 23 Engineers; their separate responsibilities do not create separate tool stores. QA Automation Engineer owns final end-to-end automated testing. QA Testing Engineer owns final end-to-end manual/application testing. Both perform complete final QA within their respective testing modes after Domain Engineers complete basic self-tests. Their Engineer directories must not contain local `Tools/` folders. Check and reuse compatible existing host installations; verify versions and actual launch/import/browser checks before reporting success. The Owner's authorization for the named QA baseline does not authorize unrelated software, paid licenses, credentials, or unrelated system changes.

## Implementation boundary

This README defines the required flat layout and centralized ownership policy. It does not prove that tools are installed on the host. A live installer/runtime adapter, host-side installation, verification, and migration must be implemented and tested separately before claiming those operations are operational.
