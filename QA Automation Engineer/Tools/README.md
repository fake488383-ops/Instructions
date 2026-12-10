# QA Automation Engineer — Tools Directory

Sirf QA Automation Engineer ke automated testing tools yahan install honge.

## Required layout

```text
Tools/
  <ToolName>/
    <isolated tool files and environment>
```

Examples: `Tools/pytest/`, `Tools/playwright/`, `Tools/pyright/`, `Tools/lighthouse/`.

- Python tools: tool-specific virtual environment inside its own folder.
- Node tools: local package prefix/environment inside its own folder.
- Portable binaries: same dedicated tool folder.
- Global, system-wide, user-profile-wide ya doosre engineer ke folder mein install mana hai.
- Project application dependencies/lockfiles mein tools mix na karo.
- Agar isolated installation support na ho to kahin aur install na karo; BLOCKED report karo.
- Inventory mein exact path, version, package manager, source aur verification evidence record karo.
- Cleanup se pehle active process, dependency aur evidence checks lazmi hain.

Owner: QA Automation Engineer. 500-tool limit hard ceiling hai, target nahi.


## Core baseline
- pytest: isolated Python venv, pytest + pytest-cov.
- Playwright: isolated Python venv; browser cache must be inside this folder.
- Pyright: local npm prefix under this tool folder (Node.js runtime must already exist).
- Ruff: isolated Python venv.
- CTest + Qt Test: discover/reuse the project's existing verified CMake/Qt installation; do not copy or reinstall Qt SDK here.

Use `../..` relative to this Tools directory to find `install_qa_tools.ps1` at the Intelligent System root. Actual installation occurs only when the PowerShell installer is run on Windows.

- Playwright browser automation targets browser-based frontend tests. For an embedded Qt WebEngine page, attach through Chromium DevTools Protocol only when the application explicitly enables a test-only remote-debugging endpoint; otherwise use the Windows UI Automation/manual QA route. Never expose a debugging port in production.
