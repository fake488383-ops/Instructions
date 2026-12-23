from Capabilities.bootstrap import bootstrap_instructions
from Capabilities.compatibility import compatibility_info
from Capabilities.connection import connection_status
from Capabilities.discovery import discover_server
from Capabilities.error_handling import diagnose_error
from Capabilities.handshake import perform_handshake
from Capabilities.health_monitoring import health_snapshot
from Capabilities.performance import performance_snapshot
from Capabilities.reconnection import reconnection_guidance
from Capabilities.security import security_policy


def test_discovery_lists_all_ten_capabilities():
    result = discover_server()
    assert result["server_name"] == "intelligent-agent"
    assert result["transport"] == "stdio"
    assert result["entry_point"].endswith("server.py")
    assert len(result["capabilities"]) == 10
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


def test_error_diagnostics_classify_common_errors():
    assert diagnose_error("connection closed")["category"] == "CONNECTION"
    assert diagnose_error("timed out")["category"] == "TIMEOUT"
    assert diagnose_error("ModuleNotFoundError")["category"] == "DEPENDENCY"


def test_reconnection_is_owned_by_ai_client():
    result = reconnection_guidance()
    assert result["reconnect_owner"] == "AI_CLIENT"
    assert result["automatic_server_reconnect"] is False


def test_security_policy_keeps_bridge_scoped():
    result = security_policy()
    assert result["configuration_write"] is False
    assert result["engineer_activation"] is False


def test_compatibility_reports_stdio():
    assert compatibility_info()["transport"] == "stdio"


def test_performance_snapshot_is_explicit_about_scope():
    result = performance_snapshot()
    assert result["duration_ms"] >= 0
    assert result["startup_time_measured"] is False


def test_health_monitoring_is_read_only_and_does_not_activate_engineers():
    result = health_snapshot()
    assert result["status"] in {"HEALTHY", "DEGRADED"}
    assert result["engineers_activated"] == 0
    assert result["side_effects"] is False
