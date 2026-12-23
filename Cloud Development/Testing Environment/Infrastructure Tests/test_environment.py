from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_cloud_environment_integrations_exist() -> None:
    assert (ROOT / ".devcontainer/devcontainer.json").is_file()
    assert (ROOT / ".github/workflows/cloud-development.yml").is_file()
    assert (ROOT / "Cloud Development/Development Environment/requirements-dev.txt").is_file()


def test_agent_entrypoints_are_present_without_invoking_them() -> None:
    assert (ROOT / "Intelligent Agent/Intelligent Brain/brain.py").is_file()
    assert (ROOT / "Intelligent Agent/Runtime/agent_runtime.py").is_file()
    assert (ROOT / "Intelligent Agent/MCP Server/server.py").is_file()


def test_infrastructure_dependencies_are_importable() -> None:
    for module in ("pytest", "yaml", "mcp"):
        assert importlib.util.find_spec(module) is not None, f"Missing dependency: {module}"
