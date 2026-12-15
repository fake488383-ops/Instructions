# QA Automation Engineer — Owned Toolchain

This directory is the ownership and configuration home for the QA Automation Engineer's persistent baseline toolchain. On every initial Follow Agent readiness verification, install and verify any missing baseline items even when the product project is empty or does not currently need automated testing.

## Mandatory baseline

- Python pytest
- Python Playwright plus its Chromium browser runtime
- Node.js runtime and Newman CLI
- allure-pytest and Allure Commandline

Robot Framework is optional and is not part of unconditional bootstrap.

## Installation and evidence rules

- Check for compatible existing installations first; do not reinstall or duplicate them.
- Keep packages in an isolated QA-owned environment, not in an unrelated product project's dependency manifest.
- Do not commit installers, executables, virtual environments, browser caches, generated reports, or binary artifacts to Git.
- Verify each tool's actual version and executable/import check; verify Playwright can start Chromium.
- Record each item as INSTALLED, REUSED, or BLOCKED with version, verification evidence, and exact blocker where applicable.
- An empty project is not a reason to skip bootstrap. An incomplete or unverified baseline must be reported as BLOCKED and prevents overall Ready status.
- The Owner explicitly authorized this named baseline bootstrap; do not expand that authorization to unrelated software, paid licenses, credentials, or unrelated system changes.
- The connected IDE AI Agent/runtime performs host operations and enforces permissions. This directory does not itself grant OS permissions.
