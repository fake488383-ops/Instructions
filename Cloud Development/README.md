# Windows Development & Testing Environment

This directory contains the Windows-focused development validation and testing setup for the Intelligent Agent. The user's Windows laptop and VS Code are the primary development environment.

## Environment model

- **Local development:** Windows 11 + VS Code on the user's laptop.
- **GitHub Actions:** a Windows hosted runner validates the development setup and infrastructure tests on each push, pull request to main, or manual run.
- **Testing harness:** infrastructure checks run automatically; Intelligent Agent functional tests are selected explicitly only after the user defines the target and acceptance criteria.
- **Reports:** each CI run publishes a machine-readable Windows environment report as an artifact.

## Local Windows setup

Install Python 3.12, then open this repository in VS Code on Windows. In the VS Code terminal (PowerShell), run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r "Cloud Development/Development Environment/requirements-dev.txt"
python "Cloud Development/Development Environment/Scripts/verify_environment.py"
python -m pytest "Cloud Development/Testing Environment/Infrastructure Tests" -q
```

## Target testing is deliberately gated

Do not run Intelligent Agent feature suites, modify Intelligent Agent code, or claim product readiness merely because the Windows environment is healthy. After the user names the target, add/select its test plan and acceptance criteria. Use `Testing Environment/Test Plans/TEMPLATE.md` as the starting point. Functional test selection must be explicit and reported separately from infrastructure validation.

## Protected boundaries

- Never modify `AGENTS.md` without explicit, specific user permission.
- Keep environment-owned files here, except the minimal `.github/workflows/` integration file required by GitHub Actions.
- Never commit credentials. Add GitHub Actions Secrets only when a future test genuinely requires them.
- Do not claim real external AI-agent integration until a real client/runner and authorized credentials have been configured and exercised.
