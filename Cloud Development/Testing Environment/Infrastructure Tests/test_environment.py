from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_windows_ci_integration_exists_without_linux_devcontainer() -> None:
    assert (ROOT / ".github/workflows/cloud-development.yml").is_file()
    assert not (ROOT / ".devcontainer").exists()
    workflow = (ROOT / ".github/workflows/cloud-development.yml").read_text(encoding="utf-8")
    assert "runs-on: windows-latest" in workflow
    assert "ubuntu-latest" not in workflow


def test_agent_entrypoints_are_present_without_invoking_them() -> None:
    assert (ROOT / "Intelligent Agent/Intelligent Brain/brain.py").is_file()
    assert (ROOT / "Intelligent Agent/Runtime/agent_runtime.py").is_file()
    assert (ROOT / "Intelligent Agent/MCP Server/server.py").is_file()


def test_infrastructure_dependencies_are_importable() -> None:
    for module in ("pytest", "yaml", "mcp"):
        assert importlib.util.find_spec(module) is not None, f"Missing dependency: {module}"
