# Autonomous OpenCode + Intelligent Agent test

This test verifies that a real AI model follows \`AGENTS.md\`, creates the
project MCP registration itself, then reconnects after the OpenCode process
restarts and calls the real Intelligent Agent runtime tools.

## One-time model sign-in (ChatGPT plan; no API key required)

OpenCode supports connecting an OpenAI account using ChatGPT sign-in/OAuth.
In a terminal, run:

\`\`\`powershell
opencode auth login openai
\`\`\`

Choose the ChatGPT sign-in method if prompted and complete browser/device
authorization. Then verify the account and available models:

\`\`\`powershell
opencode auth list
opencode models
\`\`\`

Configure an available OpenAI model as the OpenCode default if one is not
already selected. OpenCode documents ChatGPT plan sign-in as an alternative
to an OpenAI API key:
https://opencode.ai/docs/providers/

## Run the real autonomous test

From the repository root in PowerShell:

\`\`\`powershell
$env:INTELLIGENT_AGENT_ENABLE_AUTONOMOUS_TEST = "1"
python -m pytest "Cloud Development/Testing Environment/Infrastructure Tests/test_opencode_autonomous_setup.py" -q -s
Remove-Item Env:INTELLIGENT_AGENT_ENABLE_AUTONOMOUS_TEST
\`\`\`

The test creates a disposable temporary project and copies the protected
\`AGENTS.md\` plus Intelligent Agent runtime into it. It launches two real
OpenCode model sessions: the first must create the MCP project config itself;
the second is a fresh process that loads that config and must call
\`intelligent_agent_status\` and \`intelligent_agent_handshake\`. It does not
modify the actual repository or activate Engineers.

A PASS requires:
- AI-generated project config contains \`intelligent-agent\`.
- The second AI session visibly invokes both MCP tools.
- The handshake result contains \`RUNTIME_REQUEST_RESPONSE\`.
- The agent reports \`AUTONOMOUS_MCP_SETUP_RESULT=CONNECTED\`.

Without the opt-in variable, pytest reports SKIPPED, not PASS. The model must
already be signed in to OpenCode before enabling the test.
