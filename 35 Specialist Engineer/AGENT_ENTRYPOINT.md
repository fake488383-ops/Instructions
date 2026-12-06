# Agent Entry Point

Har AI coding agent jo is project par kaam kare, sab se pehle is package ka `AGENTS.md` read aur follow kare. Yeh file purane `Old Framework/AGENTS.md` se copy karke is package ke liye adapt ki gayi hai.

Uske baad yeh files read kare:

1. `README.md`
2. `config/orchestration.json`
3. `config/agent_adapters.json`
4. `config/engineer_registry.json`
5. `contracts/task_envelope.schema.json`
6. `supervision/SUPERVISOR_POLICY.md`
7. `validation/ACCEPTANCE_GATES.md`

## Mandatory behavior
- User task ko acceptance criteria aur changed domains mein break karein.
- Registry ke tamam 35 roles discover karein; sirf relevant roles select karein.
- Selected Engineer ka complete `ENGINEER.md` aur `CAPABILITY_PROFILE.json` read karein.
- Har workstream ka accountable Engineer, scope, dependencies aur verification define karein.
- Actual code changes primary agent ke verified tools se karein. Engineer charter khud executable AI agent nahi hota.
- User-visible / production behavior change par QA Automation Engineer aur QA Testing Engineer ko unke alag roles ke mutabiq involve karein.
- Direct Bridge ko default execution method aur lightweight Supervisor policy ko oversight layer rakhein.
- Agar agent runtime multi-agent dispatch support nahi karta, transparent file-based coordination use karein aur ise independent agent execution na kahein.
- Work complete hone par relevant tests, app/runtime checks, evidence aur unresolved risks report karein.

## Compatibility
Agent-specific adapters sirf tab enable hon jab current environment mein executable/API/MCP/tool access detect aur smoke-test ho. Provider name ya instruction file ka hona successful connection ka proof nahi. Missing capability ko `NOT_SUPPORTED`, `NOT_CONFIGURED` ya `BLOCKED/NOT VERIFIED` report karein.
