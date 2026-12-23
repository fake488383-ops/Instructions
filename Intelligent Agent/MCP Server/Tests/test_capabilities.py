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


def test_discovery_checks_all_required_files_and_lists_ten_capabilities():
    result = discover_server()
    assert result["server_name"] == "intelligent-agent"
    assert result["transport"] == "stdio"
    assert len(result["capabilities"]) == 10
    assert result["ready"] is True
    assert all(result["files"].values())


def test_bootstrap_validates_prerequisites_without_editing_client_config():
    result = bootstrap_instructions()
    assert result["status"] in {"READY", "ACTION_REQUIRED"}
    assert set(result["checks"]) == {
        "server_entry_point", "requirements_file", "runtime_entry_point", "mcp_dependency_importable"
    }
    assert result["client_configuration_modified"] is False
    assert result["server_process_started"] is False


def test_connection_reads_runtime_without_activating_engineers():
    result = connection_status()
    assert result["mcp_bridge"] == "RESPONDING"
    assert result["runtime"] == "Intelligent Agent"
    assert result["connection_verified"] is True
    assert result["engineer_activation"] == "NOT_STARTED"
    assert result["engineers_activated"] == 0


def test_handshake_performs_runtime_request_response():
    result = perform_handshake(client="pytest", protocol="MCP")
    assert result["success"] is True
    assert result["client"] == "pytest"
    assert result["verification"] == "RUNTIME_REQUEST_RESPONSE"
    assert result["engineers_activated"] == 0


def test_error_diagnostics_classify_common_errors_without_echoing_raw_error():
    assert diagnose_error("connection closed")["category"] == "CONNECTION"
    assert diagnose_error("timed out")["retryable"] is True
    assert diagnose_error("ModuleNotFoundError")["category"] == "DEPENDENCY"
    assert diagnose_error("secret-token-value")["raw_error_returned"] is False


def test_reconnection_returns_bounded_client_owned_policy():
    result = reconnection_guidance()
    assert result["reconnect_owner"] == "AI_CLIENT"
    assert result["automatic_server_reconnect"] is False
    assert result["client_recovery_policy"]["max_attempts"] == 5
    assert result["client_recovery_policy"]["backoff_seconds"] == [1, 2, 4, 8, 16]


def test_security_scope_excludes_project_work_and_engineer_activation():
    result = security_policy()
    assert result["configuration_write"] is False
    assert result["shell_execution"] is False
    assert result["engineer_activation"] is False
    assert result["enforcement"]["no_project_work_tools_registered"] is True


def test_compatibility_reports_stdio_and_requires_client_specific_verification():
    result = compatibility_info()
    assert result["transport"] == "stdio"
    assert result["compatibility_verified_for_named_clients"] == []


def test_performance_measures_runtime_handshake():
    result = performance_snapshot()
    assert result["duration_ms"] >= 0
    assert result["request_response_success"] is True
    assert result["startup_time_measured"] is False


def test_health_monitoring_probes_runtime_and_does_not_activate_engineers():
    result = health_snapshot()
    assert result["status"] == "HEALTHY"
    assert result["checks"]["runtime_handshake"] == "HEALTHY"
    assert result["engineers_activated"] == 0
    assert result["side_effects"] is False
