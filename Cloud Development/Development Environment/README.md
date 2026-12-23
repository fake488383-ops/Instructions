# Windows Development Environment

The canonical development environment is the user's Windows laptop with VS Code. GitHub Actions uses a Windows hosted runner to validate the same Python toolchain and infrastructure test suite.

## Setup

Use Python 3.12 and the PowerShell commands in `Cloud Development/README.md`.

See `requirements-dev.txt` for development dependencies and `Scripts/verify_environment.py` for the non-destructive preflight.
