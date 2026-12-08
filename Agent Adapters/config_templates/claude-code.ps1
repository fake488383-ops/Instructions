# Run from PowerShell after installing MCP Server dependencies.
# Replace these placeholders with your actual absolute Windows paths.
claude mcp add --transport stdio --env AGENTIX_FRAMEWORK_ROOT="C:/YOUR/PROJECT/Autonomous Development" agentix-development -- "C:/YOUR/PROJECT/Autonomous Development/MCP Server/.venv/Scripts/python.exe" "C:/YOUR/PROJECT/Autonomous Development/MCP Server/server.py"
