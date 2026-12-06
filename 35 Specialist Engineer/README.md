# 35 Specialist Engineer

Yeh package existing 35 Specialist Engineers ko primary AI coding agent ke saath integrate karne ke liye hai. Iska maqsad ek aur heavy framework banana nahi, balkeh ek consistent connection contract, role registry, execution modes aur evidence-based quality gates dena hai.

## Is package mein kya hai
- `Engineers/`: existing Engineering Team ki 35 specialist role directories ki preserved copy. Original `Old Framework/Engineering Team/` ko change nahi kiya gaya.
- `config/engineer_registry.json`: exact 35-role roster aur file locations.
- `config/agent_adapters.json`: host/agent capability detection contract. Kisi agent ki CLI, API, MCP ya sub-agent support ko bina live probe ke available assume nahi kiya jata.
- `config/orchestration.json`: dono execution methods aur recommended hybrid preset.
- `contracts/`: task aur handoff data contracts.
- `supervision/`: lightweight supervisor ki responsibilities aur boundaries.
- `validation/`: mandatory acceptance aur evidence gates.

## Dono execution methods

### Method 1 — Direct Engineer Bridge
Primary AI agent task samajhta hai, relevant Engineer profiles load karta hai, kaam apne native tools se karta hai, aur Engineer handoffs / QA evidence record karta hai. Is mein separate supervisor process lazmi nahi.

### Method 2 — Lightweight Supervisor
Ek chhota supervisor task state, role selection review, dependencies, progress, blockers aur quality gates monitor karta hai. Actual coding primary AI agent ya uske verified native sub-agent runtime mein hoti hai. Supervisor ko 35 independent AI agents spawn karne ki permission ya requirement nahi.

## Recommended default — Hybrid
Direct Bridge ko execution path rakhein aur lightweight supervision ko policy/checklist layer. Is se central visibility milti hai magar ek doosra autonomous AI engine, 35 LLM sessions, ya duplicate Governance Engine banane ki zaroorat nahi.

## Important limitations
- Engineer role activate hona aur independent AI session dispatch hona ek hi cheez nahi.
- File-based role handoff ko real sub-agent execution report na karein.
- Agar host adapter required capability provide nahi karta, status `NOT_SUPPORTED`, `NOT_CONFIGURED` ya `NOT_VERIFIED` ho.
- PASS sirf actual execution evidence par diya ja sakta hai.
- Existing 35 Engineer files ko rename, delete, merge ya rewrite na karein.

## Quick start
1. Is folder ko project root mein copy karein.
2. Root `AGENTS.md` mein is package ke `AGENT_ENTRYPOINT.md` ko authoritative integration reference banayein.
3. Agent adapter ka capability probe chalayein.
4. Pehle ek Engineer ke saath smoke test, phir cross-domain task, phir QA handoff verify karein.
5. `validation/ACCEPTANCE_GATES.md` ke tamam applicable gates pass hone ke baad hi integration READY mark karein.
