# Intelligent System Testing Workspace

This directory is the home for shared testing infrastructure and cross-Engineer test assets.

## What belongs here

- Shared test harnesses, runners, test data, fixtures used across multiple Engineers, and common test configuration.
- Cross-Engineer test reports, logs, screenshots, recordings, coverage output, temporary artifacts, and verification evidence.
- Root-cleanliness checks that detect unapproved files created outside their owning directories.

## Ownership boundaries

- Engineer-specific scripts, tests, configurations, and evidence belong inside that Engineer's own directory under `Intelligent System/Engineer Team/<Engineer Name>/`.
- Tool Manager-managed tool files belong directly inside `Intelligent System/Tool Manager/Tools/`; that directory remains flat with no subfolders.
- Shared framework-level test assets and outputs belong in this `Testing/` directory or its designated subdirectories.

## Mandatory rules

1. Never create test scripts, Python files, reports, logs, screenshots, temporary files, caches, or generated artifacts in the repository root.
2. Every file-writing operation must use an explicit destination and validate that the resolved path remains inside the correct owner directory under `Intelligent System/`.
3. Never rely on the current working directory, `Path.cwd()`, or implicit relative output paths.
4. Test runners may execute from another working directory, but all generated outputs must be directed to their approved locations under `Intelligent System/`.
5. Clean up known temporary artifacts safely. Do not silently delete unexpected files or user data.
6. Include repository root cleanliness verification in the QA cycle. Report unexpected root files with their exact paths and ownership before taking corrective action.

These rules apply to all 25 Engineers, the Intelligent Engine, Tool Manager, QA Automation Engineer, QA Testing Engineer, and connected AI Agent workflows.
