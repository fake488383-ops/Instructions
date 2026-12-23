# Autonomous OpenCode + Intelligent Agent test

This test checks the behavior that a CLI-only MCP registration test cannot prove:
an actual AI model receives the instruction to follow \`AGENTS.md\`, reads the
connection guide, creates the project MCP registration, starts the server, and
calls both runtime verification tools.

## One-time model sign-in (no API key required for ChatGPT plan users)

OpenCode supports connecting an OpenAI account using ChatGPT sign-in/OAuth.
In a terminal, run:

\`\`\`powershell
opencode auth login openai
\`\`\`

Choose the ChatGPT sign-in method if prompted, complete the browser/device
authorization, then verify the account:

\`\`\`powershell
opencode auth list
opencode models
\`\`\`

Select/configure an available OpenAI model as the OpenCode default if one is
not already selected. OpenCode's provider documentation describes ChatGPT
plan sign-in as an alternative to an OpenAI API key:
https://opencode.ai/docs/providers/

## Run the real autonomous test

From the repository root in PowerShell:

\`\`\`powershell
$env:INTELLIGENT_AGENT_ENABLE_AUTONOMOUS_TEST = "1"
python -m pytest "Cloud Development/Testing Environment/Infrastructure Tests/test_opencode_autonomous_setup.py" -q -s
Remove-Item Env:INTELLIGENT_AGENT_ENABLE_AUTONOMOUS_TEST
\`\`\`

The test creates a disposable temporary project, copies the protected
\`AGENTS.md\` and Intelligent Agent runtime into it, and starts a real
\`opencode run --format json --auto\` session. It does not modify the actual
repository or activate Engineers.

A PASS requires all of the following:
- The AI agent creates the OpenCode project MCP configuration itself.
- Its session shows calls to \`intelligent_agent_status\` and
  \`intelligent_agent_handshake\`.
- The handshake response contains \`RUNTIME_REQUEST_RESPONSE\`.
- The agent reports \`AUTONOMOUS_MCP_SETUP_RESULT=CONNECTED\`.

If the opt-in variable is absent, pytest reports this test as SKIPPED, not PASS.
The model must be signed in to OpenCode before enabling the test.
