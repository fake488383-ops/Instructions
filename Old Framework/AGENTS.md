# Agent Operating Roadmap

## Required frameworks
1. `Agent Communication Framework/` connects the active VS Code AI Agent with the 35 Specialist Engineer framework. It coordinates task understanding, Engineer selection, host/adapter connectivity, real dispatch evidence, progress, handoffs, bounded recovery, QA evidence and completion.
2. `35 Specialist Engineer/` contains exactly 35 specialist roles, capability profiles, domain ownership and workflows.

At startup, read `Agent Communication Framework/README.md`, `COMMUNICATION_CONTRACT.md` and `communication_config.json`; then read `35 Specialist Engineer/README.md` and `FRAMEWORK_PACKAGE_MANIFEST.json`. Follow authoritative references and verify files exist.

## Authority
- VS Code AI Agent owns implementation, tool invocation and applying fixes.
- Agent Communication Framework connects, coordinates and supervises observable work and verifies evidence; it does not implement product features and is not Engineer #36.
- Evaluate all 35 profiles but activate only relevant Engineers.
- QA Testing Engineer performs independent manual/product testing. QA Automation Engineer owns automated tests.

## Mandatory controls
- Use only documented, callable host/runtime interfaces. Verify live adapter handshake, real dispatch IDs, completed session state and retrievable output. File presence, plans, mocks and parent-agent summaries are not proof.
- Give each work item one accountable domain owner; avoid duplicate/conflicting assignments.
- Require domain self-checks and independent QA evidence where applicable.
- Maximum 3 retries; then stop and report BLOCKED with the exact reason.
- PASS requires independently retrievable evidence. Use PASS, FAIL, BLOCKED, NOT RUN or NOT VERIFIED truthfully.
- Monitor only observable host events or bounded snapshots. Never claim continuous monitoring unless a supported running scheduler/watchdog is verified.
- Respect permissions, credentials, quotas, billing and destructive-action approval boundaries.

## Engineering baseline
For OMNIXX: Qt 6 + Qt WebEngine, C++ backend, Python for AI/framework automation, and separate HTML/CSS/JavaScript/TypeScript frontend. Do not use QML or Qt Quick as the frontend.

## Reporting
Scale the report to task size. Include only verified changes, actual Engineer contributions, tests, runtime launches, problems/fixes and meaningful suggestions. Never invent PASS results or claim unverified runtime behavior.
