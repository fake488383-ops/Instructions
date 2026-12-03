# 35-Engineer Framework


## Project Root Placement

The `Engineering Team/` and `Governance Engine/` folders must both exist directly in the Agentic AI project root as sibling folders. Do not nest either folder inside the other or move them into another directory. Their internal files and subfolders must remain within their respective package folders.

Yeh framework Agentic AI project aur uske andar develop hone wale OMNIXX assistant ke engineering work ko govern karta hai.

## Maqsad
35 specialist Engineers ki domain expertise ko coordinated engineering process mein organize karna. OpenCode aur Claude Code implementation execute karte hain; Engineer framework planning, domain ownership, decisions, collaboration, verification aur delivery ko govern karta hai.

## Core rules
- Har Engineer ka apna separate folder, ENGINEER.md aur CAPABILITY_PROFILE.json hai.
- Har Engineer apne domain ki tamam professional responsibilities khud identify karega; documented lists exhaustive limit nahi hain.
- Har task ke liye task-specific plan aur verification checklist derive hogi.
- Sirf relevant Engineers activate honge; cross-domain ownership clear rahegi.
- Har Development Engineer apne changes ka basic self-test karega. Iske baad QA Testing Engineer independent manual/functional testing karega, phir QA Automation Engineer relevant automated/regression tests chalaye ga. Defect fix ke baad dono QA roles apne relevant tests rerun karenge. Full 35-role health audit alag real-session workflow hai.
- Runnable application par actual build, launch aur user journey verify hogi jab environment allow kare.
- Koi test bina actually run kiye PASS claim nahi hoga.
- Existing architecture, unrelated files aur user data protected rahenge; destructive actions ke liye applicable authorization zaroori hai.

## Project-specific configuration
- [Agentic AI responsibility map for all 35 Engineers](./AGENTIC_AI_ENGINEERING_MAP.md)
- [Canonical Agentic AI project profile](./PROJECT_PROFILE.json)
- [Coding-agent integration contract](./AGENT_INTEGRATION_CONTRACT.md)\n- [Continuous 35-Engineer development and QA workflow](./CONTINUOUS_ENGINEERING_WORKFLOW.md)\n- [Agentic AI project integration guide](./PROJECT_INTEGRATION_GUIDE.md)\n- [Root AGENTS.md integration template](./PROJECT_AGENTS_TEMPLATE.md)\n- [Framework package manifest](./FRAMEWORK_PACKAGE_MANIFEST.json)

Current development target is Windows 11. The application stack is Qt 6 + Qt WebEngine, HTML/CSS/JavaScript/TypeScript frontend, C++ application backend, and Python AI layer. QML is not used. Ubuntu/Linux CI is not part of the current target.

## Governance and capabilities
- [Engineering governance](./ENGINEERING_GOVERNANCE.md)
- [10 system-level agent capabilities](./AGENT_CAPABILITIES.md)
- [35 Engineer capability profiles and shared discovery tools](./ENGINEER_CAPABILITIES.md)
- [Phase 1–5 implementation workflow](./PHASES_1_TO_5_IMPLEMENTATION.md)
- [Phase 5 final audit](./FINAL_AUDIT_PHASE5.md)
- [QA Automation Engineer](./QA%20Automation%20Engineer/README.md)
- [QA Testing Engineer](./QA%20Testing%20Engineer/README.md)

Tamam 35 specialist Engineer folders mein ENGINEER.md, README.md aur CAPABILITY_PROFILE.json maujood hain. Har role ka detailed work apne folder mein hi rahega.
