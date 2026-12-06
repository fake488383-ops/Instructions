# Agent Operating Roadmap

## Purpose
This file is the entry point for the active coding AI Agent. Detailed responsibilities and procedures live in the two framework folders below.

## Required frameworks
1. `Monitor Framework/` — supervises task understanding, Engineer selection, host/adapter connectivity, real dispatch evidence, progress, handoffs, bounded recovery, QA evidence and completion.
2. `35 Specialist Engineer/` — contains exactly 35 specialist roles, their capability profiles, domain ownership, workflows and self-check requirements.

At startup, discover both packages from this folder. Read `Monitor Framework/README.md`, `Monitor Framework/MONITOR_CONTRACT.md`, and `Monitor Framework/monitor_config.json`; then read `35 Specialist Engineer/README.md` and `35 Specialist Engineer/FRAMEWORK_PACKAGE_MANIFEST.json`. Follow their authoritative references and validate referenced files before relying on them.

## Authority boundaries
- The active VS Code AI Agent owns implementation, tool invocation and applying code fixes.
- Monitor Framework supervises and verifies observable actions; it does not implement product features and is not Engineer #36.
- The 35 Specialist Engineers own domain-specific work. Evaluate all 35 profiles, but activate only relevant Engineers for routine tasks.
- QA Testing Engineer performs independent manual/product testing. QA Automation Engineer owns automated tests.

## Mandatory execution rules
- Use only documented, genuinely callable host/runtime interfaces. Verify live adapter handshake, real dispatch IDs, completed session state and retrievable output. File presence, plans, mocks and parent-agent summaries are not proof.
- Give each work item one accountable domain owner; avoid conflicting or duplicate assignments.
- Require domain self-checks and independent QA evidence where applicable.
- Use a maximum of 3 retries. If unresolved, stop and report BLOCKED with the exact reason.
- A PASS requires independently retrievable evidence. Use PASS, FAIL, BLOCKED, NOT RUN or NOT VERIFIED truthfully.
- Monitor only observable host events or bounded snapshots. Never claim continuous monitoring unless a supported running scheduler/watchdog is verified.
- Respect permissions, credentials, quotas, billing and destructive-action approval boundaries.

## Engineering baseline
Use the existing project architecture. For the OMNIXX project, the established baseline is Qt 6 + Qt WebEngine, C++ backend, Python for AI/framework automation, and separate HTML/CSS/JavaScript/TypeScript frontend. Do not use QML or Qt Quick as the frontend.

## Final reporting
Scale the report to task size. Include only verified changes, actual Engineer contributions, tests, runtime launches, problems/fixes and meaningful suggestions. Never invent PASS results or claim unverified runtime behavior.
