# 35 Specialist Engineer

Yeh package existing 35 Specialist Engineers ko primary AI coding agent ke saath integrate karne ke liye hai. Iska maqsad ek aur heavy framework banana nahi, balkeh ek consistent connection contract, role registry, execution modes aur evidence-based quality gates dena hai.

## Authoritative instructions
- `AGENTS.md` is package ka adapted agent roadmap aur primary instruction file hai.
- Yeh `Old Framework/AGENTS.md` se copy karke is package ke mutabiq update ki gayi hai.
- New tasks ke liye is package ka `35 Specialist Engineer/` folder authoritative Engineer system hai.
- Archived `Old Framework/Engineering Team/` aur `Old Framework/Governance Engine/` ko new workflow ki runtime dependency na banayein.

## Is package mein kya hai
- `Engineers/`: 35 specialist role directories ki preserved copy.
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
Ek chhota control layer task state, role selection, dependencies, progress, blockers aur quality gates monitor karta hai. Actual coding primary AI agent ya uske verified native sub-agent runtime mein hoti hai. Supervisor 36th Engineer nahi aur 35 independent AI agents spawn karna iska maqsad nahi.

## Recommended default — Hybrid
Direct Bridge execution path hai aur lightweight Supervisor policy oversight/check layer hai. Ek shared registry aur ek task ledger use karein; duplicate Governance Engine ya duplicate orchestration runtime na banayein.

## Important limitations
- Engineer role activate hona aur independent AI session dispatch hona ek hi cheez nahi.
- File-based role handoff ko real sub-agent execution report na karein.
- Agar host adapter required capability provide nahi karta, status `NOT_SUPPORTED`, `NOT_CONFIGURED` ya `NOT_VERIFIED` ho.
- PASS sirf actual execution evidence par diya ja sakta hai.
- Existing 35 Engineer files ko rename, delete, merge ya rewrite na karein.

## Quick start
1. Is package ka `AGENTS.md` read aur follow karein.
2. `AGENT_ENTRYPOINT.md` ke mutabiq registry, adapters, contracts aur gates discover karein.
3. Agent adapter ka capability probe chalayein.
4. Pehle ek Engineer role ke saath smoke test, phir cross-domain task, phir QA handoff verify karein.
5. `validation/ACCEPTANCE_GATES.md` ke applicable gates pass hone ke baad hi integration READY mark karein.
