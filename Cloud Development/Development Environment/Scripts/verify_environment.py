from __future__ import annotations

import importlib.util
import json
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXPECTED_AGENTS_SHA = "0331c4dc00224d5eb50e1b73d9bf6cfdec25552e"
REQUIRED_PATHS = (
    Path("AGENTS.md"),
    Path("Intelligent Agent/Intelligent Brain/brain.py"),
    Path("Intelligent Agent/Runtime/agent_runtime.py"),
    Path("Intelligent Agent/MCP Server/server.py"),
    Path("Cloud Development/README.md"),
    Path(".github/workflows/cloud-development.yml"),
)


def verify() -> dict:
    checks: list[dict[str, str]] = []
    for relative in REQUIRED_PATHS:
        checks.append({"check": f"required:{relative.as_posix()}", "status": "PASS" if (ROOT / relative).is_file() else "FAIL"})
    if platform.system() != "Windows":
        checks.append({"check": "Windows development platform", "status": "FAIL"})
    else:
        checks.append({"check": "Windows development platform", "status": "PASS"})
    agents = ROOT / "AGENTS.md"
    if agents.is_file():
        try:
            digest = subprocess.check_output(
                ["git", "rev-parse", "HEAD:AGENTS.md"],
                cwd=ROOT,
                text=True,
                stderr=subprocess.STDOUT,
            ).strip()
            hash_status = "PASS" if digest == EXPECTED_AGENTS_SHA else "FAIL"
        except (OSError, subprocess.CalledProcessError):
            hash_status = "FAIL"
        checks.append({"check": "AGENTS.md protected Git blob SHA", "status": hash_status})
    checks.append({"check": "Python >= 3.11", "status": "PASS" if sys.version_info >= (3, 11) else "FAIL"})
    for module in ("pytest", "yaml", "mcp"):
        checks.append({"check": f"Python module:{module}", "status": "PASS" if importlib.util.find_spec(module) else "FAIL"})
    return {
        "environment": "Windows Development",
        "status": "READY" if all(item["status"] == "PASS" for item in checks) else "NOT_READY",
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "checks_passed": sum(item["status"] == "PASS" for item in checks),
        "checks_total": len(checks),
        "checks": checks,
        "scope": "Windows infrastructure preflight only; no Intelligent Agent feature tests were run.",
    }


if __name__ == "__main__":
    report = verify()
    output = ROOT / "Cloud Development" / "Test Reports" / "environment-report.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["status"] == "READY" else 1)
