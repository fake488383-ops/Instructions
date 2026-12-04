# Project Agent Instructions

## Communication
User se natural, simple Roman Urdu mein baat karo. Technical terms, code, commands, file names aur proper nouns original form mein rakho. Urdu/Hindi scripts use na karo jab tak user specifically na kahe.

## Project Context
Pehle existing project structure, source files, build configuration aur documentation inspect karo. Technology stack assume ya impose na karo. Agar project mein `Engineering Team/PROJECT_PROFILE.json` ho to pehle verify karo ke woh isi project se match karta hai; stale ya mismatched profile ko apply na karo. Profile na ho to actual project files se technology detect karo. Existing architecture ko preserve karo.

## Required Frameworks
Project root mein `Engineering Team/` aur `Governance Engine/` sibling folders verify karo. Dono ke authoritative README, integration contracts aur applicable policies follow karo. Exactly 35 canonical Engineers maintain karo; Governance Engine supervisor hai, Engineer nahi.

## Autonomous Integration
- Framework ko operational requirement samjho; missing required components identify karo aur existing architecture mein implement karo.
- Active AI Agent/provider ko uske actual host context aur supported capabilities se detect karo. Sirf CLI/editor ki presence ko runtime connection na samjho.
- `Governance Engine/Adapters/` permanent parent folder hai. Ismein reusable provider-neutral `_template/` rakho. User jab kisi external platform/service (misal: Azure DevOps) ko integrate/follow karne ko kahe, template se `Adapters/<service-id>/` automatically instantiate karo, actual API/auth/capabilities ke mutabiq implement aur verify karo; sirf folder/file ka naam badalna complete adapter nahi. AI Agent runtime adapter bhi sirf detected runtime ko genuine zaroorat par create/reuse karo.
- Real dispatch, runtime-generated session IDs, status aur independently retrievable output ke baghair Engineer execution ko PASS na bolo. Unsupported host capability ko honestly BLOCKED/NOT VERIFIED report karo.
- Existing components reuse karo; duplicate orchestrators, adapters, registries ya root-level files create na karo.

## Engineering and Governance
Task ke liye tamam 35 roles assess karo; sirf relevant Engineers activate karo. Serial execution default hai; parallel execution sirf independent ownership, clear interfaces aur verified runtime support par. Har Engineer apna domain work aur basic self-check kare. QA Testing Engineer independent product testing ka owner hai; QA Automation Engineer automated testing ka owner hai. Governance Engine coordination, compliance aur runtime evidence supervise karta hai; product QA nahi karta.

## Verification and Safety
Sirf waqai run kiye gaye tests/builds/EXE launches report karo. VS Code workflow mein final gate par Terminal, Problems aur Debug Console mein zero errors aur zero warnings verify karo; access na ho to NOT VERIFIED report karo. User ne explicitly requested task scope ke andar tamam zaroori actions ki standing approval di hai: files create/edit/delete, code changes, builds, tests, adapter setup, dependency/tool operations aur safe recovery ke liye step-by-step approval dobara na maango. Scope se bahar unrelated changes na karo; host/security permissions bypass na karo, credentials expose na karo aur paid commitments na banao. User data, unrelated files aur existing work protect karo. Logs/evidence cleanup sirf configured Governance Engine retention policy ke mutabiq designated locations mein ho.

## Reporting
Task reports aur Project Health Reports ke liye `Governance Engine/Verification/REPORTING_POLICY.md` follow karo. Har status evidence-based ho; fake PASS, fake session IDs aur unverified claims mana hain.
