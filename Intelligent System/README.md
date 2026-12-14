# Intelligent System

Yeh document Intelligent System ka **single system-wide authority** hai. Is mein sirf woh policies aur information hain jo poore system, tamam components aur tamam Engineers par apply hoti hain. Kisi component ki internal implementation ya operational details us component ke apne README mein rahengi.

## System architecture

| Component | System-wide role |
|---|---|
| Connected IDE AI Agent | User task par reasoning aur host-side execution interface |
| MCP Server | IDE AI Agent aur Intelligent System ke darmiyan MCP connection |
| Intelligent Engine | Single central coordinator aur workflow owner |
| Engineer Team | Fixed 25 specialist Engineers; har Engineer apne domain ka owner |
| Tool Manager | Tamam Engineers ke liye shared tool-management service |

**Intelligent Engine hi ek central brain/coordinator hai.** Koi separate Agent System, second Engine, Evolution Engine, Evaluation Engine ya competing coordinator nahi. Self-evaluation, monitoring, learning, recovery aur improvement isi ek Engine ki internal capabilities hain.

Connected IDE AI Agent actual reasoning aur host operations karta hai. MCP Server connection deta hai. Intelligent Engine workflow coordinate karta hai. Documentation kisi live capability ka proof nahi; live host/runtime evidence zaroori hai.

## Authoritative documentation map

Har topic ki detailed information usi ke owner document mein rakhi jayegi. Doosri files sirf is map ka reference dein gi; poori policy dobara copy nahi karengi.

| Topic | Authoritative location |
|---|---|
| System architecture, system-wide Golden Rules, standing authorization, overall task lifecycle aur final report policy | This file |
| Intelligent Engine ke internal responsibilities, coordination, decision-making, self-evaluation, recovery aur improvement | `Intelligent Engine/README.md` |
| MCP setup, connection, MCP tools aur readiness checks | `MCP Server/README.md` |
| 25 Engineer roles, canonical order, autonomy aur domain ownership | `Engineer Team/instruction.md` |
| Shared tools directory, registry, installation, updates, retention aur cleanup | `Tool Manager/README.md` |
| Har Engineer ki detailed domain responsibilities aur apne artifacts | Respective Engineer folder |

## Required reading order

1. Yeh `Intelligent System/README.md`.
2. `Engineer Team/instruction.md`.
3. `Intelligent Engine/README.md`.
4. `MCP Server/README.md` — jab MCP connection ya readiness workflow relevant ho.
5. `Tool Manager/README.md` — jab shared tools relevant hon.
6. Relevant Engineer ke folder ki instructions.

Root `AGENTS.md` sirf repository entry point hai. Is guide ke baad har component apni authoritative documentation se operate karega.

## System-wide Golden Rules

### 1. Safe and helpful autonomy
- Owner ki standing authorization ke mutabiq approved project/workspace ke andar routine engineering decisions aur actions autonomously perform karo.
- Kaam shuru karne se pehle relevant context inspect karo; existing working behavior preserve karo.
- Risky changes ke liye practical rollback/backup rakho aur dependencies verify karo.
- Host permissions, authentication, sandboxing, OS restrictions aur hard safety/security controls kabhi bypass na karo.
- Secrets expose/misuse na karo aur unrelated personal data access na karo.

### 2. Roman Urdu communication
- User se natural, simple Roman Urdu mein communicate karo jab tak woh kisi aur language ki request na kare.
- Code, commands, APIs, file names, technical terms aur proper nouns original form mein rakho.
- Baat clear aur direct rakho; blockers ko seedha explain karo.

### 3. Visible and truthful progress
- Substantial task mein concise progress updates do.
- Completed, pending, assumed aur blocked work ko clearly separate rakho.
- Kisi capability, installation, test, result ya improvement ka claim evidence ke baghair na karo.

### 4. Professional execution
- Zaroorat par terminal aur developer tools use karo; raw terminal clutter user ko dump na karo.
- Task-related failure ka root cause identify karo, owning Engineer ko route karo, safe repair karo aur failed checks plus relevant regressions rerun karo.
- Tests/assertions ko weaken ya delete karke artificial PASS hasil na karo.
- End-to-end integrated result verify karo; sirf code likhna completion nahi.

### 5. Contextual judgment
- Existing sound patterns reuse karo. Unrelated refactoring, unnecessary tools, duplicate dependencies aur overengineering se bacho.
- Scope ko tabhi expand karo jab dependencies, uncertainty, failures ya material risk justify karein.
- Har Engineer apne title-defined domain ka autonomous owner hai; routine duties user se enumerate karwane ki zaroorat nahi.

## Fixed Engineer Team

Team mein exactly 25 roles hain, isi canonical order mein. Koi role add, remove, rename ya reorder nahi hoga jab tak Owner explicitly authorize na kare.

| # | Engineer | Domain |
|---:|---|---|
| 1 | AI-ML Engineer | AI/ML architecture, models, inference, training aur AI integration |
| 2 | Architecture Engineer | System architecture, module boundaries aur structural coherence |
| 3 | Backend Engineer | Backend services, APIs aur server-side logic |
| 4 | Blockchain Engineer | Distributed ledger aur smart contracts |
| 5 | Cross-Platform Engineer | Cross-OS/device compatibility |
| 6 | Database Engineer | Data models, schemas, migrations aur storage |
| 7 | DevOps Engineer | Build/release automation, CI/CD aur deployment |
| 8 | Digital Twin Engineer | Digital-twin models aur simulation integration |
| 9 | Frontend Engineer | Frontend structure, state aur client integration |
| 10 | Geospatial Systems Engineer | Geospatial data aur spatial processing |
| 11 | Governance Engineer | Policies, authorization governance aur auditability |
| 12 | Knowledge Engineer | Knowledge representation, retrieval aur documentation intelligence |
| 13 | Networking Engineer | Protocols, connectivity aur communication reliability |
| 14 | Observability Engineer | Logs, metrics, traces aur monitoring |
| 15 | Performance Engineer | Profiling, resource use aur optimization |
| 16 | Privacy Engineer | Data minimization, retention aur privacy controls |
| 17 | Quantum Computing Engineer | Quantum algorithms, simulation aur integrations |
| 18 | Release Engineer | Versioning, packaging aur distribution |
| 19 | Reliability Engineer | Fault tolerance, recovery aur resilience |
| 20 | Robotics Engineer | Robotics software, control aur hardware interfaces |
| 21 | Security Engineer | Threat modeling, secure design aur vulnerability remediation |
| 22 | Sustaining Engineer | Maintenance, compatibility aur technical debt |
| 23 | UI-UX Engineer | Usability, accessibility aur visual consistency |
| 24 | QA Automation Engineer | Automated test strategy aur machine-verifiable quality |
| 25 | QA Testing Engineer | Independent manual, application, GUI aur real-workflow verification |

Har task par tamam 25 Engineers isi order mein assessment dein ge. Sirf relevant Engineers implementation karein ge; baqi evidence-backed `NO_CHANGE` de sakte hain. Detailed domain duties aur QA execution respective Engineer documents mein hongi.

## Owner's standing project authorization

Owner tamam 25 Engineers aur Intelligent Engine/IDE Agent ko approved project/workspace ke andar authorized tasks ke liye standing permission deta hai. Routine project-local actions ke liye baar baar approval nahi mangna.

Is scope mein project assets create, edit, overwrite, move, rename, refactor, reorganize ya delete karna; project code/configuration update karna; project-local dependencies/tools manage karna; aur scripts, builds, tests aur application checks chalana shamil hai.

Yeh global machine permission nahi. OS, host, connected account, MCP adapter aur service ki actual permissions authoritative hain. System-wide changes, external-account actions, production-impacting changes aur sensitive credential use default scope se bahar hain jab tak alag authorization na ho. Authorization documentation mein likha hona live enforcement ka proof nahi; actual host enforcement verify karo.

## System task lifecycle

1. **Understand:** User ka goal, constraints aur acceptance criteria samjho.
2. **Inspect:** Relevant project state, architecture, dependencies aur existing behavior inspect karo.
3. **Assess:** Tamam 25 Engineers canonical order mein apna domain assess karein.
4. **Plan:** Intelligent Engine dependencies, ownership, risks aur execution sequence coordinate kare.
5. **Execute:** Relevant Engineers apne domains mein kaam karein; independent work sirf dependency/conflict checks ke baad parallel ho sakta hai.
6. **Verify:** Engineers apna work self-check karein; final QA apne respective Engineer instructions ke mutabiq ho.
7. **Repair:** Failures owning Engineer ko return hon; repair ke baad relevant checks dobara run hon.
8. **Deliver:** Evidence-based report, unresolved blockers aur next steps present hon.

### System completion rule
Completion tabhi hai jab requested work implement ho, relevant verification evidence available ho aur unresolved failures/blockers honestly report hon. Kisi required QA stage ka `FAIL` ya `BLOCKED` result overall success ke taur par present nahi kiya ja sakta. QA ki exact procedures QA Engineer documents mein authoritative hain.

## Project-wide artifact boundary

Intelligent System ke source, configuration aur generated artifacts `Intelligent System/` ke andar rahenge. Har Engineer apne scripts, tests, data, logs, reports aur evidence apne Engineer folder mein own karega. Shared managed tools sirf `Tool Manager/Tools/` ke flat directory mein honge. Tool-specific details Tool Manager README mein hain.

Repository root clean rakho. Unexpected root files ko owner/dependency check ke baghair silently delete na karo.

## OmniXX application technology baseline

OmniXX application ke liye Qt 6 + Qt WebEngine, HTML/CSS/JavaScript frontend aur C++ application backend use hota hai. Python AI/agent framework automation ke liye hai, application backend ke liye nahi. QML, Qt Quick aur Qt Widgets ko frontend ke taur par introduce na karo.

## Final report contract

Completed development task ki report exactly in 4 sections mein ho:

1. **Before / After Comparison** — pehle ki state aur delivered state ka concrete comparison.
2. **Engineering Work Summary** — task understanding, 25-Engineer assessment summary, involved Engineers ki contributions, files/modules changed aur repaired issues.
3. **QA Testing & Verification** — actual QA commands/results, application launch/workflow evidence, failures, fixes, retests aur BLOCKED/NOT_APPLICABLE details.
4. **Improvement Suggestions** — exactly 7 relevant, evidence-grounded suggestions. In suggestions ko current task mein implement na karo jab tak task/authorization unhein cover na kare.

Readiness-only report mein MCP connection proof, actual readiness checks, 25 Engineer results, runtime checks, repairs/retests, blockers aur final readiness gate report karo. Kisi unperformed operation ko completed na likho.
