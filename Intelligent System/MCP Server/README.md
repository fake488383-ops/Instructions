# MCP Server

## Purpose

The MCP Server is the single communication interface between a supported host AI Agent and the Intelligent System. Keep its implementation, dependencies and connection examples inside this directory.

## Required behavior

- Expose only documented framework capabilities as MCP tools/resources.
- Provide access to Intelligent System status, QA workflow instructions and evidence recording where implemented.
- Validate inputs and return truthful structured results.
- Keep task execution with the connected host AI Agent: source edits, arbitrary shell commands, builds, application launches and fixes are not performed by MCP unless a separately implemented and explicitly authorized tool provides that capability.
- Do not claim provider-native subagent dispatch unless a real supported host integration has been implemented and verified.

## Current implementation status

This repository change establishes the canonical location and configuration contract. It does not include a verified server runtime implementation or prove a live MCP handshake. Port or implement the actual server here in a separately testable change, then verify it with the target host before marking it operational.

## Configuration

- `mcp-server.example.json` is a template, not a ready-to-run host configuration.
- Replace placeholders with the actual local Python executable and absolute server script path.
- Configure the host AI Agent to start this one server; do not create a duplicate MCP connection.
- Keep secrets out of this repository and use the host's secure environment/secret settings.
