# QA Automation Tool Catalog

Yeh catalog discovery guide hai, install list nahi. QA Automation Engineer har task par project compatibility aur need ke mutabiq tools select karega.

| Testing need | Example tools | Selection condition |
|---|---|---|
| Python unit/integration | pytest | Python project/tests present hon |
| Browser UI automation | Playwright | Browser-based UI flow automate karna ho |
| JavaScript/TypeScript tests | Vitest, Jest | Existing JS/TS stack ke mutabiq |
| API/contract | HTTP client/test runner | API contract verify karna ho |
| BDD/Gherkin | Behave, pytest-bdd | Readable acceptance scenarios useful hon |
| Coverage | coverage.py, ecosystem equivalent | Coverage metric required ho |
| Static analysis | Ruff, ESLint, mypy, TypeScript compiler | Language aur project conventions match hon |
| Performance/load | k6, Locust | Measurable performance objective ho |
| Accessibility | axe-based tooling | UI accessibility checks relevant hon |
| Dependency/security | ecosystem-native trusted scanners | Authorized dependency/security review ho |

Versions, licenses aur compatibility install se pehle official sources se verify karo. Catalog ke tamam tools install karna mana hai.


## Recommended Core Baseline (not blanket install)
| Tool | Purpose | Install/Reuse rule |
|---|---|---|
| pytest + pytest-cov | Python tests and coverage | Isolated `Tools/pytest/.venv` |
| Playwright | Browser/frontend automation | Isolated `Tools/playwright/.venv`; browser cache inside same folder |
| Pyright | Python static type analysis | Local npm prefix under `Tools/pyright`; Node runtime must exist |
| Ruff | Python linting | Isolated `Tools/ruff/.venv` |
| CTest + Qt Test | C++/Qt test execution | Detect and reuse verified project CMake/Qt SDK; never duplicate SDK |

Use the installer manifest as the authoritative package list. Only install tools relevant to the actual stack; core classification means protected when installed, not permission to install an incompatible tool.
