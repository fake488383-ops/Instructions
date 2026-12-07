# MCP Server

## Purpose

The MCP Server is the single stdio communication interface between the connected host AI Agent and Intelligent System. It exposes implemented handlers only. The host AI Agent owns source edits, builds, application launches, UI interaction and fixes.

## Implemented tools

- system_health
- analyze_task_request
- submit_task
- submit_specialist_plan
- get_task
- list_tasks
- record_qa_result
- record_acceptance_criterion
- get_agent_feedback
- evaluate_task
- list_available_tools
- check_tool
- plan_tool_install
- install_tool
- run_tool

## Task planning protocol

1. Call submit_task with the user's request and acceptance criteria.
2. Inspect the actual project and review the returned specialist_plan.
3. Call submit_specialist_plan with the host AI Agent's final task-scoped role plan.
4. Execute the work using the host's own tools.
5. Submit only actual test outcomes with record_qa_result.
6. Submit a result for every declared acceptance criterion using record_acceptance_criterion.
7. Call get_agent_feedback, fix defects and retest.
8. Call evaluate_task. PASS requires all acceptance criteria and all latest named checks to have evidence-backed PASS results.

The built-in role analyser is a keyword-based fallback. Its result is labelled rule_based_fallback and must not be represented as LLM reasoning. The connected AI Agent must inspect the project and submit its final plan. Roles are task-scoped responsibilities, not permanent agents or folders. Parallel subagent execution is not assumed.

## Runtime setup

Install the dependency from the Intelligent System directory using its requirements.txt, then launch this server with the same virtual-environment interpreter:

    python "MCP Server/server.py"

Configure the host AI Agent to start the server over stdio. Keep host-specific configuration and credentials outside source control.

## Verification

A local MCP test verifies the SDK server's stdio initialization, tool discovery and harmless tool invocation. It does not prove a live connection to a specific editor or AI Agent. Verify the actual host handshake, discovered tools and invocation in that host before reporting live integration as PASS.

## Security and boundaries

- Validate tool inputs and keep secrets out of source control.
- MCP does not execute arbitrary project commands or modify application files.
- QA modules report findings; the connected AI Agent owns fixes.
- Do not claim provider-native subagent dispatch unless supported and verified by the host.
