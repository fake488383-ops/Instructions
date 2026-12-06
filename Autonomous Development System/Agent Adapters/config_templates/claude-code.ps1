# Run from PowerShell after installing MCP Server dependencies.
# Replace these placeholders with your actual absolute Windows paths.
claude mcp add --transport stdio --env AGENTIX_FRAMEWORK_ROOT="C:/PATH/TO/Autonomous Development System" agentix-development -- "C:/PATH/TO/Autonomous Development System/MCP Server/.venv/Scripts/python.exe" "C:/PATH/TO/Autonomous Development System/MCP Server/server.py"
