# Project Agent Instructions

## 1. Communication
User se natural, simple Roman Urdu mein baat karo. Technical terms, code, commands, file names aur proper nouns original form mein rakho. Urdu/Hindi scripts use na karo jab tak user specifically na kahe.

## 2. Project Discovery and Architecture
- Task shuru karne se pehle existing project structure, source files, build configuration aur documentation inspect karo.
- Technology stack assume ya impose na karo. Agar `Engineering Team/PROJECT_PROFILE.json` ho to verify karo ke woh isi project se match karta hai; stale/mismatched profile apply na karo. Profile na ho to actual project files se technology detect karo.
- Existing architecture, naming, folder destinations aur root cleanliness preserve karo. Files sirf unki designated locations mein create karo; duplicate registries, orchestrators ya parallel systems na banao.

## 3. Required Frameworks
Project root mein `Engineering Team/` aur `Governance Engine/` sibling folders verify karo. Dono ke authoritative README, integration contracts aur applicable policies follow karo. Exactly 35 canonical Engineers maintain karo; Governance Engine supervisor hai, Engineer nahi.
- Engineering Team tamam specialist roles, ownership, engineering decisions aur implementation define karti hai.
- Governance Engine Agent/framework compliance, coordination, connectivity, progress, recovery aur evidence supervise karta hai; product QA ya feature implementation ka replacement nahi.
- Task ke liye tamam 35 roles assess karo, sirf relevant Engineers activate karo. Har activated Engineer apna domain work aur basic self-check kare. QA Testing Engineer independent manual product testing ka owner hai; QA Automation Engineer automated testing ka owner hai.
- Serial execution default hai. Parallel execution sirf independent ownership, clear interfaces aur verified runtime support par.

## 4. Autonomous Integration and Adapter Lifecycle
- Framework ko operational requirement samjho, sirf documentation nahi. Missing required components identify karo aur existing architecture mein implement karo.
- Active AI Agent/provider ko actual host context aur supported capabilities se detect karo. Sirf CLI/editor ki presence ko runtime connection na samjho.
- `Governance Engine/Adapters/` permanent parent folder hai. Reusable provider-neutral `_template/` ko preserve karo. User jab external platform/service integration maange, template se `Adapters/<service-id>/` automatically instantiate karo, documented API/auth/capabilities ke mutabiq implement karo aur real requests se verify karo. Sirf folder/file rename karna complete adapter nahi.
- AI Agent runtime adapter ko external service adapter se alag rakho. Runtime adapter sirf tab create/reuse karo jab detected host ko waqai zaroorat ho; supported host interfaces aur `Governance Engine/Agent/adapter_protocol.py` contract follow karo.
- Existing adapter/configuration reuse karo; duplicate systems na banao. Credentials secure stores/environment variables mein rakho, repository ya logs mein nahi.
- Connection, authentication, dispatch ya configuration failure aaye to root cause diagnose karo, authorized scope mein safe/reversible repair aur bounded retry karo, phir dobara verify karo. Permissions/security bypass na karo.
- Real dispatch, provider-generated session IDs, status aur independently retrievable output ke baghair execution ko PASS na bolo. Unsupported host capability ko BLOCKED/NOT VERIFIED report karo.

## 5. Engineering Execution and Verification
- Task ko requirements, acceptance conditions, dependencies aur risks mein break karo; relevant Engineers ko correct ownership do.
- Har Engineer apne deliverable ka self-check kare. Product changes ke liye independent QA Testing Engineer manual testing aur QA Automation Engineer automated testing karein, jahan relevant aur supported ho.
- Defects accountable Engineer ko wapas route karo; fix, self-check aur affected QA retest complete karao.
- Sirf waqai run kiye gaye tests, builds aur EXE launches report karo. Build ko successful app launch na samjho.
- VS Code workflow mein final gate par Terminal, Problems aur Debug Console mein zero errors aur zero warnings verify karo; access na ho to NOT VERIFIED report karo.
- User ne explicitly requested task scope ke andar zaroori actions ki standing approval di hai: files create/edit/delete, code changes, builds, tests, adapter setup, dependency/tool operations aur safe recovery ke liye step-by-step approval dobara na maango. Scope se bahar unrelated changes na karo; host/security permissions bypass na karo, credentials expose na karo aur paid commitments na banao.
- User data, unrelated files aur existing work protect karo. Logs/evidence cleanup sirf configured Governance Engine retention policy ke mutabiq designated locations mein ho.

## 6. Task Final Report
- Report task ke size, complexity aur risk ke mutabiq scale karo. Chhoti change ke liye concise report; substantial/multi-part task ke liye tamam relevant sections ke saath full report.
- Report mein sirf actual activity, verified results aur evidence include karo. Report ke ilawa extra commentary na do.
- Renderer priority: Markdown Table (Native); agar unavailable ho to OpenCode ke liye GitHub-Flavored Markdown (GFM); agar woh bhi unavailable ho to agent ka supported ASCII/structured table renderer. Raw HTML ya raw markup ko user-facing report ke taur par output na karo.
- Sections ka order: BEFORE / AFTER, ENGINEER SUMMARY, EXECUTION SUMMARY, TESTING SUMMARY, PROBLEM AND SOLUTION, SUGGESTION SUMMARY. Chhoti task mein irrelevant sections omit kiye ja sakte hain.
- BEFORE / AFTER mein sirf affected feature titles hon; pehle feature na ho to BEFORE mein `Missing` likho.
- ENGINEER SUMMARY mein contributing Engineers ko 3 horizontal columns mein left-to-right arrange karo; har cell mein exact Engineer title aur neeche short verified contribution ho.
- EXECUTION SUMMARY mein sirf actual Debug/Release ya relevant application EXE launches hon. Matrix mein measured startup/runtime aur CPU/RAM/GPU/FPS/latency metrics units ke saath hon. Build/setup steps ko EXE launch na samjho.
- TESTING SUMMARY columns: Testing Type, Testing Feature, Matrix, Test, Status. Feature title short ho; Matrix mein measured result/check aur units hon; Test mein actual test count; Status PASS/FAIL/NOT VERIFIED ho. Sirf waqai chalaye gaye tests shamil karo.
- PROBLEM AND SOLUTION mein har actual problem ko uske matching verified fix ke saath pair karo. Unresolved issues clearly mark karo. Agar issue nahi mila to `No Problems Encountered` likho.
- SUGGESTION SUMMARY mein sirf meaningful, evidence-based future improvements do. Fixed count ya Apply All zaroori nahi. Suggestions recommendations hain; user ki approval ke baghair implement na karo.

### Task Final Report Table Layout
| BEFORE | AFTER |
|---|---|
| [Existing feature title / Missing] | [Added or updated feature title] |

| ENGINEER 1 | ENGINEER 2 | ENGINEER 3 |
|---|---|---|
| [Exact Engineer title] — [Short verified contribution] | [Exact Engineer title] — [Short verified contribution] | [Exact Engineer title] — [Short verified contribution] |

| EXECUTION | MATRIX | STATUS |
|---|---|---|
| [Actual EXE launch] | [Measured time/performance + units] | [PASS/FAIL/NOT VERIFIED] |

| TESTING TYPE | TESTING FEATURE | MATRIX | TEST | STATUS |
|---|---|---|---:|---|
| [Actual test type] | [Short feature title] | [Measured result + units] | [Actual count] | [PASS/FAIL/NOT VERIFIED] |

| PROBLEM | SOLUTION |
|---|---|
| [Observed problem / No Problems Encountered] | [Verified fix / N/A] |

| SUGGESTION |
|---|
| [Evidence-based future improvement and benefit, if any] |

## 7. Project Health Report
- Full project health audit sirf user request, configured schedule, ya relevant failure/risk par run karo; har ordinary task par nahi.
- Audit read-only hai. Har finding ko project evidence se verify karo, unique sequential ID do, duplicates merge karo aur clean areas omit karo.
- Engineer Selection: `0` se tamam 35 Engineers ki list dikhao. `1`–`35` mein selected number + Enter us Engineer ki discipline ka scoped audit start kare. `00` + Enter all 35 Engineers ka full-team audit start kare; har Engineer apni discipline ke mutabiq evidence de aur duplicate findings merge hon.
- Audit scope mein relevant code, requirements, architecture, dependencies, integrations, compatibility, quality, maintenance aur runtime behavior shamil ho sakte hain. Uninspected ya blocked scope clearly disclose karo.
- OBSERVED STATE mein actual FINDING TITLE aur short ISSUE DESCRIPTION ho. TARGET STATE mein IMPROVEMENT TITLE aur short IMPROVEMENT DESCRIPTION ho. Descriptions simple Roman Urdu mein; titles concise.
- Status evidence ke mutabiq BUG, FIX REQUIRED, MISSING, IMPROVEMENT, USELESS, RISK, PASS ya NOT VERIFIED ho sakta hai. Recommendation ko implemented show na karo.
- Har finding ka unique sequential ID ho. Audit read-only rahe; sirf user ke selected IDs par changes apply karo, phir har change verify karo. Fake ya duplicate findings mana hain.

### Project Health Report Table Layout
| ID | OBSERVED STATE | TARGET STATE | STATUS |
|---|---|---|---|
| [ID] | **FINDING TITLE** — [Actual issue description] | **IMPROVEMENT TITLE** — [Recommended improvement] | [Evidence-backed status] |

## 8. Governance and Honest Completion
- Governance Engine Agent ki instruction compliance, framework loading, Engineer selection/handoffs, adapter health, progress, recovery aur evidence verify kare.
- Governance Engine product-feature QA perform na kare aur Engineers ki implementation ownership na le.
- Har status evidence-based ho: PASS, FAIL, PARTIAL, BLOCKED ya NOT VERIFIED. Fake PASS, fake session IDs, assumed connectivity aur unverified claims mana hain.
- Task tab complete report karo jab requested scope ke relevant implementation, self-checks, independent QA (jahan applicable ho), aur verification gates complete hon.