# Cloud Development & Testing Environment

This directory is the controlled workspace for developing, validating, and improving the Intelligent Agent without using the user's local Windows project as the primary test machine.

## Environment model

- **GitHub Codespaces:** interactive cloud development workspace (Linux container with VS Code experience).
- **GitHub Actions:** repeatable CI validation on Ubuntu and Windows hosted runners.
- **Testing harness:** infrastructure checks run automatically; Intelligent Agent functional tests are selected explicitly only after the user defines the target and acceptance criteria.
- **Reports:** every CI run publishes a machine-readable environment report as an artifact.

## Start in Codespaces

Open the repository on GitHub, choose **Code → Codespaces → Create codespace on main**. The repository's `.devcontainer/devcontainer.json` selects the environment. Once ready, run:

```bash
python "Cloud Development/Development Environment/Scripts/verify_environment.py"
python -m pytest "Cloud Development/Testing Environment/Infrastructure Tests" -q
```

## Local-equivalent commands

```bash
python -m pip install -r "Cloud Development/Development Environment/requirements-dev.txt"
python "Cloud Development/Development Environment/Scripts/verify_environment.py"
python -m pytest "Cloud Development/Testing Environment/Infrastructure Tests" -q
```

## Target testing is deliberately gated

Do not run Intelligent Agent feature suites, modify Intelligent Agent code, or claim product readiness merely because the cloud environment is healthy. After the user names the target, add/select its test plan and acceptance criteria. Use `Testing Environment/Test Plans/TEMPLATE.md` as the starting point. Functional test selection must be explicit and reported separately from infrastructure validation.

## Platform limits

Codespaces is a Linux cloud workspace, not a full Windows desktop. The CI workflow also uses a GitHub-hosted Windows runner for Windows compatibility checks. Interactive Windows-only GUI/desktop testing would require a separately provisioned Windows VM or self-hosted runner.

## Protected boundaries

- Never modify `AGENTS.md` without explicit, specific user permission.
- Keep environment-owned files here, except the minimal root `.devcontainer/` and `.github/workflows/` integration files required by GitHub.
- Never commit credentials. Add GitHub Actions Secrets only when a future test genuinely requires them.
- Do not claim real external AI-agent integration until a real client/runner and authorized credentials have been configured and exercised.
