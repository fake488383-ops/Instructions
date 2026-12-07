# Execution Engine

The Execution Engine defines safe work packets and execution boundaries for the connected host AI Agent.

## Current capability
- Defines allowed work categories and evidence requirements.
- Distinguishes verified host-native subagent dispatch from active-Agent same-session coordination.
- Makes the connected host Agent the execution owner.

## Boundary
The MCP service does not execute arbitrary shell commands, edit product files, build applications or launch applications. The host Agent performs those operations through its own permitted tools and records actual results.

MCP entry: get_execution_contract.
