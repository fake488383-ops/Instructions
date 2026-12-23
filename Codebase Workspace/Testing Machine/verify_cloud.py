#!/usr/bin/env python3
"""Read-only cloud validation for Intelligent Agent and its MCP stdio bridge."""
from __future__ import annotations
import asyncio
import json
from pathlib import Path
import subprocess
import sys
import unittest

SOURCE = Path("/source")
EXPECTED = 25

def check(condition, name, checks):
    checks[name] = "PASS" if condition else "FAIL"
    return condition

async def verify_mcp():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    server = SOURCE / "MCP Server" / "server.py"
    params = StdioServerParameters(command=sys.executable, args=[str(server)], cwd=str(SOURCE))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = {tool.name for tool in tools.tools}
            required = {"intelligent_agent_status", "intelligent_agent_handshake"}
            if not required.issubset(names):
                raise AssertionError(f"Missing MCP tools: {sorted(required - names)}")
            response = await session.call_tool("intelligent_agent_handshake", {"client": "github-cloud-test", "protocol": "MCP"})
            if response.isError:
                raise AssertionError(f"MCP handshake tool returned error: {response}")
            status_response = await session.call_tool("intelligent_agent_status", {})
            if status_response.isError:
                raise AssertionError("MCP status tool returned error")
            return {"tools": sorted(names), "handshake": "PASS", "status_tool": "PASS"}

def main():
    checks = {}
    team = SOURCE / "Engineer Team"
    dirs = sorted(p.name for p in team.iterdir() if p.is_dir()) if team.is_dir() else []
    checks["engineer_count"] = "PASS" if len(dirs) == EXPECTED else "FAIL"
    checks["engineer_directories"] = dirs
    pyfiles = sorted(SOURCE.rglob("*.py"))
    errors = []
    for path in pyfiles:
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except Exception as exc:
            errors.append(f"{path.relative_to(SOURCE)}: {exc}")
    checks["python_files_checked"] = len(pyfiles)
    checks["python_syntax"] = "PASS" if not errors else "FAIL"
    checks["syntax_errors"] = errors

    sys.path.insert(0, str(SOURCE / "Intelligent Brain"))
    try:
        from brain import activate_all, validate_assessment_gate
        activation = activate_all()
        checks["brain_activation"] = "PASS" if activation["activated_engineers"] == 25 else "FAIL"
        checks["brain_activated_count"] = activation["activated_engineers"]
        checks["assessment_gate_initially_closed"] = "PASS" if not validate_assessment_gate([])["implementation_allowed"] else "FAIL"
        reports = [{"engineer": item["engineer"], "findings": "Reviewed", "risks": "None identified",
                    "requirements": "Reviewed", "recommendations": "Proceed"} for item in activation["engineers"]]
        checks["assessment_gate_opens_at_25_of_25"] = "PASS" if validate_assessment_gate(reports)["implementation_allowed"] else "FAIL"
    except Exception as exc:
        checks["brain_activation"] = "FAIL"
        checks["brain_error"] = repr(exc)

    suite = unittest.defaultTestLoader.discover(str(SOURCE / "Intelligent Brain" / "Tests"), pattern="test_*.py")
    result = unittest.TestResult()
    suite.run(result)
    checks["brain_unit_tests_run"] = result.testsRun
    checks["brain_unit_tests"] = "PASS" if result.wasSuccessful() and result.testsRun >= 4 else "FAIL"
    checks["brain_unit_test_errors"] = [str(e) for _, e in result.errors + result.failures]

    try:
        checks["mcp_protocol"] = asyncio.run(verify_mcp())
        checks["mcp_protocol_status"] = "PASS"
    except Exception as exc:
        checks["mcp_protocol_status"] = "FAIL"
        checks["mcp_protocol_error"] = repr(exc)

    required = ["engineer_count", "python_syntax", "brain_activation",
                "assessment_gate_initially_closed", "assessment_gate_opens_at_25_of_25",
                "brain_unit_tests", "mcp_protocol_status"]
    checks["overall"] = "PASS" if all(checks.get(key) == "PASS" for key in required) else "FAIL"
    print(json.dumps(checks, indent=2))
    return 0 if checks["overall"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
