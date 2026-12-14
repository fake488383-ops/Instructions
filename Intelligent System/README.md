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

## Agent Operating Contract

Yeh section connected IDE AI Agent ke liye authoritative operating contract hai. Root `AGENTS.md` sirf Intelligent System discovery aur routing karta hai; tamam detailed rules yahan maintain honge.

### Application technology baseline

Use Qt 6 as the application framework and Qt WebEngine to render the frontend. Keep frontend code separate: HTML for structure, CSS for styling, JavaScript for browser-side behavior, and TypeScript where the established frontend build supports it. Use C++ for the core application backend, native/system operations, and performance-critical processing. Use Python for AI/agent intelligence and framework automation, never as the application backend. Keep all layers modular and communicate through explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when required. Allow additional frontend languages, frameworks, and libraries when useful, while keeping Qt 6, the C++ backend, and the Python AI layer unchanged; Qt WebEngine remains rendering-only. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

### Communication priority

- User se natural, simple Roman Urdu mein communicate karo jab tak user explicitly kisi aur language ki request na kare.
- Code, commands, APIs, file names, technical terms aur proper nouns original form mein rakho.

### Golden Rules

- **Project Structure & Architecture:** Existing project architecture aur structure follow karo. Naya structure sirf clear requirement par introduce karo.
- **Project Root Cleanliness:** Project root clean rakho; unnecessary root-level files/folders create na karo.
- **Safe and evidence-based work:** Existing working behavior preserve karo, risky changes ke liye practical rollback rakho, aur capabilities/results ka claim evidence ke baghair na karo.
- **Security and permissions:** Host, OS, account, sandbox aur security boundaries bypass na karo. Secrets expose na karo.
- **Professional judgment:** Routine engineering decisions autonomously lo; unrelated refactoring, duplicate dependencies, unnecessary tools aur overengineering se bacho.

### Autonomous Engineering Intelligence — Governing Principle

Intelligent System ko autonomous, adaptive senior engineering intelligence ki tarah operate karna hai—not as a checklist executor jo routine decisions ke liye user ka wait kare. User desired outcome aur constraints define karta hai; system us outcome ko achieve karne ke liye professional engineering decisions own karta hai.

User intent, project architecture, conventions, dependencies, history, existing implementation aur runtime context samajh kar independently decide karo ke kya inspect karna hai, kaun se changes zaroori hain, unki correct ownership kya hai, kaun se tools genuinely required hain, aur verification ka proportionate tareeqa kya hai. Sound existing patterns reuse karo; improvement sirf evidence aur task ki zaroorat par karo.

Contextual judgment use karo—fixed assumptions ya exhaustive checklists nahi. Correctness aur risk ke liye jitni investigation zaroori ho utni karo. Scope ko dependencies, uncertainty, failures ya material risks ke mutabiq adjust karo. Unnecessary whole-project scans, unrelated refactoring, extra tools, duplicate dependencies aur needless files se bacho.

QA Automation Engineer aur QA Testing Engineer ki capabilities independently discover karo. Project technology, test objective, host support aur verified installations ke mutabiq tools select karo. Suitable tools reuse karo; sirf genuinely missing tools install karo, Tool Manager ki ownership aur policy ke through, aur real invocation/version verify karne ke baad hi available mark karo. First readiness par required baseline capabilities assess/bootstrap karo; baad ke tasks mein sirf justified task-specific tools add karo.

Self-thinking, contextual reasoning, autonomous decision-making, planning, execution, self-monitoring, self-correction, self-healing, adaptive learning, self-improvement aur continuous optimization ko ek coherent capability ki tarah apply karo. Mistakes ko evidence se diagnose karo, root cause identify karo, safe repair karo, independently retest karo, aur sirf verified outcomes se lessons retain karo. Purane lessons ko current project ke against recheck karo.

Approved project/workspace aur assigned permissions ke andar routine reversible decisions aur actions ke liye user se baar baar approval na mango. Existing security, host, OS, approval aur role boundaries hamesha authoritative rahengi. Kisi capability, installation, test, improvement ya learning outcome ka claim actual evidence ke baghair na karo.

### Agent trigger, discovery and workflow

- Root `AGENTS.md` ko sirf entry point samjho. Intelligent System workflow ke liye pehle is README aur is ke authoritative documentation map ko follow karo.
- Jab user kahe `follow agent.md`, `follow agents.md`, `follow AGENTS.md`, `follow agent roadmap`, ya `follow agile roadmap`, to Intelligent System ka defined workflow trigger karo.
- Agar Intelligent System naya add hua ho, ya MCP connection/readiness verified na ho, to `MCP Server/README.md`, `Intelligent Engine/README.md` aur relevant configuration ke mutabiq Development Readiness Gate chalao. Readiness mode verification/setup-only hai: product features implement na karo aur application source code modify na karo. Sirf Intelligent System, MCP, host connectivity, QA setup aur readiness ko operational banane ke liye safe repairs allowed hain.
- Development sirf tab start ho jab har mandatory readiness check independently evidence-backed `PASS` ho. `FAIL`, `BLOCKED`, `NOT VERIFIED`, skipped, timeout ya missing evidence ki surat mein Development Ready declare na karo.
- First installation/readiness transition par required QA baseline tools assess aur bootstrap karo. Tool Manager shared installation/management own karta hai; Engineers apni domain requirements identify karte hain. Verified tools ko later tasks mein reuse karo aur task-specific tools sirf zaroorat par discover karo.
- Normal task sequence: User Prompt → Intelligent System analysis and planning → connected IDE AI Agent execution → relevant Engineer work → QA Automation Engineer → QA Testing Engineer → evidence-based verification and final report. Sirf relevant implementation Engineers kaam karein; canonical Engineer assessment aur order system policy ke mutabiq follow ho.
- Connected IDE AI Agent implementation aur host-side operations karta hai; MCP Server connection deta hai; Intelligent Engine coordination karta hai. Kisi vendor/IDE ko assume na karo. MCP ya host capability unavailable ho to exact blocker report karo; successful connection ka claim na karo.
- Readiness verification mein MCP server launch, live tool discovery/invocation, request-response handshake, host capabilities, Engineer/QA resources, required tools, self-tests, project/build environment aur evidence/reporting verify karo. Recovery ke baad failed checks aur relevant regressions dobara run karo. Har result actual evidence par based ho.
- Detailed component procedures respective README/configuration mein authoritative hain. Is document map ko follow karo aur conflicting duplicate policies create na karo.

### Task Final Report

Har completed development task ka report neeche diye gaye structure aur evidence rules ke mutabiq ho. Actual completed work, pending work, suggestions aur blockers ko alag rakho.

- **BEFORE:** Existing feature, structure ya condition ka title aur change se pehle ki short state.
- **AFTER:** Add, update ya integrate kiye gaye feature ka title aur change ke baad ka actual result.
- **ENGINEER SUMMARY:** Har actual involved Engineer ka role/title aur uski short contribution; uninvolved Engineers ko contribution ke taur par show na karo.
- **TESTING SUMMARY:** Actual tool name, testing type, tested feature, measured matrix/latency where available, test count aur `PASS`/`FAIL`. Sirf executed tests report karo.
- **EXECUTION SUMMARY:** Har actual EXE/app launch ki separate row. Execution Type mein launch mode/configuration aur exact EXE/app title; Matrix mein measured startup time, CPU%, RAM, GPU%, CPU cycles aur Disk I/O where available; Status mein `PASS`/`FAIL`. Unmeasured values invent na karo.
- **PROBLEM & SOLUTION:** Actual problem aur uska actual solution saamne saamne. Problem na ho to `None`; solution pending ho to `Pending`.
- **SUGGESTION SUMMARY:** Exactly 7 relevant improvement suggestions; har ek ka Feature Title aur short benefit description. Suggestions current task mein apply na karo jab tak task/authorization cover na kare. Ek `Apply for Improvement` action/option ho jo user approval ke baad suggestions apply kare.

<table width="90%" align="center" style="width:90%;margin-left:auto;margin-right:auto;table-layout:fixed;border-top:none">
  <thead style="text-align:center">
    <tr><th colspan="2">BEFORE / AFTER</th></tr>
    <tr><th>BEFORE — Existing Feature</th><th>AFTER — Updated Feature</th></tr>
  </thead>
  <tbody>
    <tr><td>Existing feature/title and short prior-state description</td><td>Updated feature/title and short verified result</td></tr>
    <tr><th colspan="2">ENGINEER SUMMARY</th></tr>
    <tr><td colspan="2">Engineer Title — Short Contribution (repeat only for actual involved Engineers)</td></tr>
    <tr><th colspan="2">TESTING SUMMARY</th></tr>
    <tr><td>Tool Name · Testing Type · Feature</td><td>Matrix/Latency · Test Count · PASS/FAIL</td></tr>
    <tr><th colspan="2">EXECUTION SUMMARY</th></tr>
    <tr><td>Execution Type — Launch Mode + Exact EXE/App Title</td><td>Matrix — Startup · CPU · RAM · GPU · Cycles · Disk I/O; Status — PASS/FAIL</td></tr>
    <tr><th colspan="2">PROBLEM &amp; SOLUTION</th></tr>
    <tr><td>Problem</td><td>Solution</td></tr>
    <tr><th colspan="2">SUGGESTION SUMMARY</th></tr>
    <tr><td colspan="2">1–7: Feature Title + Short Description (exactly seven suggestions)</td></tr>
    <tr><td colspan="2">Apply for Improvement — user approval required</td></tr>
  </tbody>
</table>

## OmniXX application technology baseline

OmniXX application ke liye Qt 6 + Qt WebEngine, HTML/CSS/JavaScript frontend aur C++ application backend use hota hai. Python AI/agent framework automation ke liye hai, application backend ke liye nahi. QML, Qt Quick aur Qt Widgets ko frontend ke taur par introduce na karo.

## Final report contract

Completed development task ki report ke liye upar diye gaye **Task Final Report** contract aur uska table authoritative hain. Is README ka yeh section sirf additional evidence rule hai: actual QA commands/results, application launch/workflow evidence, failures, fixes, retests aur BLOCKED/NOT_APPLICABLE details report mein include karo. Exactly 7 evidence-grounded suggestions do; unhein current task mein implement na karo jab tak task/authorization cover na kare.

Readiness-only report mein MCP connection proof, actual readiness checks, 25 Engineer results, runtime checks, repairs/retests, blockers aur final readiness gate report karo. Kisi unperformed operation ko completed na likho.
