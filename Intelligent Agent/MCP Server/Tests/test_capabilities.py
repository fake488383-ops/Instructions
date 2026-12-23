from Capabilities.bootstrap import bootstrap_instructions
from Capabilities.connection import connection_status
from Capabilities.discovery import discover_server
from Capabilities.handshake import perform_handshake


def test_discovery_returns_stdio_server_paths():
    result = discover_server()
    assert result["server_name"] == "intelligent-agent"
    assert result["transport"] == "stdio"
    assert result["entry_point"].endswith("server.py")
    assert "handshake" in result["capabilities"]
    assert result["configuration_write_performed"] is False


def test_bootstrap_returns_safe_client_setup_steps():
    result = bootstrap_instructions()
    assert result["ready"] is True
    assert len(result["steps"]) >= 5
    assert result["automatic_client_config_edit"] is False


def test_connection_status_does_not_activate_engineers():
    result = connection_status()
    assert result["mcp_bridge"] == "AVAILABLE"
    assert result["engineer_activation"] == "NOT_STARTED"
    assert result["engineers_activated"] == 0


def test_handshake_returns_runtime_success():
    result = perform_handshake(client="pytest", protocol="MCP")
    assert result["success"] is True
    assert result["client"] == "pytest"
    assert result["engineer_activation"] == "NOT_STARTED"
