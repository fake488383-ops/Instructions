"""Central configuration for the Intelligent Agent."""
from pathlib import Path
import os

AGENT_ROOT = Path(__file__).resolve().parent
SYSTEM_ROOT = AGENT_ROOT.parent
REPOSITORY_ROOT = SYSTEM_ROOT.parent
ENGINEER_TEAM_ROOT = SYSTEM_ROOT / "Engineer Team"
MCP_SERVER_ROOT = SYSTEM_ROOT / "MCP Server"
REPORTS_ROOT = AGENT_ROOT / "runtime" / "reports"
TASKS_ROOT = AGENT_ROOT / "runtime" / "tasks"

# The host AI agent remains responsible for workspace execution.
AI_AGENT_NAME = os.getenv("INTELLIGENT_AI_AGENT", "Kilo Code")
