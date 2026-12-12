# Intelligent System

## 0. Central Project Governance (authoritative)

Yeh README aur is ke referenced Intelligent System resources tamam detailed project/engineering instructions ka single source of truth hain. Root `AGENTS.md` sirf yahan route karta hai; detailed rules root file mein maintain nahi honge. Agar kisi aur document mein duplicate ya conflicting rule mile to is README aur is ke explicitly referenced machine-readable policy/resources ko follow karo, conflict identify karo aur authoritative resource ko update karne ka safe tareeqa choose karo.

### Project architecture and engineering standards

- Qt 6 application framework use karo; Qt WebEngine frontend render kare. Frontend structure HTML, styling CSS aur browser behavior JavaScript mein rakho; TypeScript sirf jab established frontend build support kare.
- Core application backend, native/system operations aur performance-critical processing C++ mein rakho. Python AI/agent intelligence aur framework automation ke liye hai, application backend ke liye nahi.
- Layers modular hon aur explicit interfaces se communicate karein; zaroorat par Qt WebChannel use karo. QML, Qt Quick aur Qt Widgets ko frontend ke taur par use na karo.
- Existing project architecture aur conventions preserve karo. File banane se pehle purpose aur correct destination determine karo; suitable existing folder reuse karo. Naming clear, consistent aur responsibility-based ho.
- Project root clean rakho. Unnecessary root files/folders, duplicate structures, unrelated refactoring, extra dependencies aur overengineering avoid karo.
- User communication natural, simple Roman Urdu mein ho. Technical terms, code, commands, filenames aur proper nouns apni original form mein rakho; user ki explicit request ke baghair Urdu/Hindi scripts use na karo.

### Autonomous authority and decision ownership

User desired outcome aur relevant constraints deta hai. Intelligent System aur connected AI Agent routine engineering decisions independently own karte hain: project/context discovery, architecture, file placement/naming, implementation approach, inspection depth, tool/skill/capability discovery, test scope, execution sequence, recovery aur verified learning. User ko har routine step specify karne ya repeat permission dene ki zaroorat nahi.

Task scope, risk, uncertainty, dependencies aur evidence ke mutabiq investigation/test depth select karo. Har task par indiscriminate full-project scan force na karo; magar shared impact, security, reliability ya uncertainty justify kare to scope expand karo. Safe, reversible, assigned-project actions standing permission ke andar execute karo. Host/OS/platform boundaries, administrator/system-wide changes, security controls, credentials, paid services, production data, irreversible/destructive actions aur project se bahar changes ke approval rules ko bypass na karo.

Skills, tools, extensions, packages aur MCP integrations ke liye relevant marketplace/catalog/source discover karo; compatibility, trust, license/cost, security, project impact aur host support assess karo; existing verified capability reuse karo; sirf genuinely required missing capability install/configure karo; actual invocation/version/handshake se verify karo; verified hone ke baad hi register karo. Is process ko relevant Intelligent System capability/tool-management policies ke mutabiq execute karo. Kisi host marketplace ya API ka access available na ho to exact limitation report karo, availability assume na karo.

### Task final report standard

Har completed task ka report sirf actual evidence par based ho:

- **BEFORE / AFTER:** Existing state aur actual change ka concise description.
- **ENGINEER SUMMARY:** Sirf actual involved roles aur unki contribution. Registered QA roles ke ilawa extra engineers invent na karo; connected AI Agent implementation executor hai.
- **TESTING SUMMARY:** Actual tool, testing type, feature, measured performance/latency, count aur PASS/FAIL. Sirf waqai execute huay tests.
- **EXECUTION SUMMARY:** Har actual application/EXE launch ki alag row; launch mode aur exact app/EXE name, measured startup time, CPU, RAM, GPU, CPU cycles, Disk I/O aur status. Jo metric measure nahi hua usay invent na karo.
- **PROBLEM & SOLUTION:** Actual problems aur unke actual fixes side-by-side; koi problem nahi to `None`, pending fix ho to `Pending`.
- **SUGGESTION SUMMARY:** Exactly 7 relevant improvement suggestions, har ek ka title aur short benefit. `Apply for Improvement` option sirf user approval par suggestions apply kare.

Kisi test, installation, execution, performance gain, learning ya verification ko actual evidence ke baghair PASS/complete report na karo.

---

Yeh folder AI Agent ke task workflow ko control aur verify karta hai. Root `AGENTS.md` iska single entry point hai.

## 1A. Autonomous Engineering Intelligence

Autonomous planning, contextual inspection, decision-making, execution, self-correction, learning aur optimization ki detailed authority [Autonomous Engine/README.md](../Autonomous%20Engine/README.md) mein hai. Is README mein woh policy dobara maintain na karo; yahan sirf central workflow aur governance define hoti hai.

## 1. Task ka complete workflow

**Important mode separation:** Jab tak first Development Readiness Gate fully PASS nahi hota, sirf Section 18 ka verification-only readiness workflow allowed hai. Product feature development aur application-source changes locked rahenge. Readiness ke dauran sirf Intelligent System/MCP/host/QA tooling ki safe setup repairs allowed hain. Readiness PASS ke baad hi neeche diya gaya development workflow user ke development task par chalega.

Har development request par isi order ko follow karo:

1. **User Prompt:** User ka exact goal, constraints aur acceptance criteria samjho.
2. **Intelligent System Analysis:** Existing project ko inspect karo, request ko analyze karo, scope aur risks identify karo, aur clear execution plan banao. Jo information verify nahi hui usay assumption ke taur par label karo.
3. **AI Agent Execution:** AI Agent approved plan ke mutabiq code changes aur project commands execute kare. Actual changed files, commands aur results ka evidence record kare.
4. **QA Automation Engineer:** Automated checks pehle chalaye. Yeh engineer har task ke liye khud test strategy, relevant testing types, feature-wise coverage, tools, test cases, execution frequency aur repetition decide kare. BDD/Gherkin, unit, integration, regression, static, security, performance aur doosre test types sirf jab task/risk ke liye relevant hon tab select kare. Missing test infrastructure ko PASS na samjho.
5. **QA Testing Engineer:** Automation PASS ke baad application ko manually launch karke real UI, navigation, user flow aur requested feature verify kare. Jahan applicable ho Debug/Release launch ko alag verify kare.
6. **Final Report:** Dono QA stages evidence-backed PASS honay ke baad hi task complete declare karo aur is README ke Section 0 mein defined Task Final Report standard use karo.

Agar Automation QA fail, blocked ya unverified ho to Manual QA ko PASS ke liye bypass mat karo. Task AI Agent ko correction ke liye wapas do. Correction ke baad execution evidence aur dono relevant QA stages dobara record karo. Agar Manual QA fail ho to correction ke baad Automation QA aur Manual QA dono dobara chalao.

## 2. MCP connection

Canonical MCP server `Intelligent System/Core Configuration/server.py` hai aur stdio transport use karta hai. `Intelligent System/server.py` ek compatibility launcher hai jo isi canonical server ko run karta hai; is liye purani Kilo Code MCP configuration ka root-level path bhi sahi server tak pohanchta hai. Dono entry points ek hi implementation launch karte hain.

Canonical server launch command:

```bash
python "Intelligent System/Core Configuration/server.py"
```

Legacy-compatible launch command:

```bash
python "Intelligent System/server.py"
```

Python 3.10+ aur dependency install:

```bash
python -m pip install -r "Intelligent System/Core Configuration/requirements.txt"
```

`intelligent_system.config.json` mein generic launch metadata aur required workflow tools listed hain. Is file ko host-specific MCP config samajh kar blindly copy na karo; host ke MCP settings mein command aur absolute `server.py` path map karo.

Connection tabhi verified hai jab connected AI Agent host server ko start/connect kare, MCP tools discover kare, `get_system_capabilities`, `get_workflow_status` aur `validate_workflow_configuration` invoke kare, aur unke real responses receive kare. `validate_workflow_configuration` server source ke actual MCP tool decorators ko JSON registry se compare karta hai, exactly do QA roles aur workflow order validate karta hai. Expected result `status: PASS`, `engineer_count: 2` hona chahiye. Sirf config file ya connected badge successful connection ka proof nahi hai. First readiness gate mein actual request/response round-trip evidence record karo.

## 3. MCP workflow tools

- `get_system_capabilities`: Host-neutral handshake; identifies MCP stdio requirements, supported client capabilities and exactly two engineer roles.
- `validate_workflow_configuration`: Server ke actual MCP tool names ko JSON registry se compare karta hai aur two-role configuration, QA order aur final-report gates validate karta hai.
- `start_task`: User prompt, analysis aur execution plan register karta hai.
- `record_execution`: AI Agent ke implementation summary aur evidence ko register karta hai; iske baad Automation QA stage khulti hai.
- `record_automation_qa`: Automation QA ka PASS/FAIL/BLOCKED/NOT_VERIFIED result aur evidence record karta hai.
- `record_manual_qa`: Manual QA ka PASS/FAIL/BLOCKED/NOT_VERIFIED result aur evidence record karta hai.
- `get_workflow_status`: Current task aur stage status deta hai.
- `generate_final_report`: Sirf dono QA PASS honay par verified workflow report deta hai.

MCP server khud user prompt ka AI analysis ya project code execution nahi karta. Analysis aur implementation connected AI Agent karta hai; server workflow stages, evidence aur QA gates ko enforce karta hai. Is liye connected AI Agent ko har assigned action waqai execute karna hai; sirf guidance, recommendations ya TODO list de kar rukna allowed nahi.

## 3A. Mandatory autonomous execution cycle

Har user task ke liye connected AI Agent:

1. MCP handshake kare aur `start_task` call kare. Yeh call prompt/analysis/plan ke mutabiq relevant `VERIFIED` experience lessons bhi return karta hai.
2. Har relevant lesson ko current files, versions, dependencies aur error evidence ke against check kare; applicable lesson ko actual implementation plan mein use kare. Purana fix blindly copy na kare.
3. Project conventions aur task context se correct file/folder destination, naming, implementation approach aur consistency khud determine karke assigned kaam implement kare. Sirf bataye nahi ke kya karna chahiye; verified host tools ke zariye changes aur commands execute kare.
4. Har failure par Autonomous Engine recovery case khole, root cause diagnose kare, safe distinct strategy choose kare, AI Agent se actual repair karwaye aur relevant QA se independent retest karwaye.
5. FAIL/NOT_VERIFIED ke baad task ko rework mein wapas le, fix kare aur impacted automated + manual checks dobara chalaye. Yeh convergence loop evidence-backed PASS tak chalta rahe jab tak koi external approval, unavailable host capability, unsafe action, ya koi nayi safe strategy na bachne wala genuine blocker na ho.
6. Successful task ke baad implementation/repair details aur QA evidence record kare. Dono QA PASS ke baad MCP automatically ek VERIFIED experience lesson save karta hai; future `start_task` calls matching lessons return karengi.

**No advice-only completion:** "Yeh fix karna chahiye", "user khud command chalaye", ya "implementation pending" ko completed work na samjho jab connected host khud action kar sakta ho. Routine project-scoped actions, trusted isolated QA tool setup aur tests connected agent khud kare. User approval sirf documented permission boundaries par lo.

## 4. Evidence aur truthful status

- PASS ke saath actual evidence lazmi hai.
- FAIL, BLOCKED aur NOT_VERIFIED ko kabhi PASS mein convert na karo.
- Test run nahi hua to usay run hua report na karo.
- Automation QA PASS se pehle Manual QA stage unlock nahi hoti.
- Dono QA PASS se pehle Final Report completion unlock nahi hoti.
- Project-specific commands aur test tools pehle inspect karo; commands ya results invent mat karo.

## 5. QA ownership

- `QA Automation Engineer/README.md`: autonomous test strategy, feature-wise test selection, BDD scenarios, tool lifecycle aur automated testing.
- `QA Testing Engineer/README.md`: manual application launch, UI testing aur runtime verification.

Dono QA roles ek doosre ka substitute nahi hain. Automation QA pehle aur Manual QA baad mein chalegi.

## 6. Fixed Engineer Roles

The Intelligent System has exactly two engineer roles and no others:

1. `QA Automation Engineer` — plans and performs autonomous automated checks first.
2. `QA Testing Engineer` — performs manual application testing only after Automation QA passes.

The connected MCP-compatible AI Agent is the implementation agent, not an additional engineer. Do not load, create, infer, count, or report any other engineer roles. Any stale external registry or status output showing a different engineer count must be treated as a configuration mismatch and must not override this authoritative two-role definition.

## 7. QA Role Separation and Dedicated Resources

Exactly do QA roles hain: [QA Automation Engineer](../QA%20Automation%20Engineer/README.md) automated verification own karta hai; [QA Testing Engineer](../QA%20Testing%20Engineer/README.md) real application/manual verification own karta hai. Dono ki detailed responsibilities aur operating rules unki apni role definition aur linked autonomy policy mein maintain hoti hain. Dono ke Tools folders, inventories aur tool environments isolated rahenge.

## 9. QA Tool, Installation aur Execution Permissions

Dono QA roles apni canonical autonomy policies ke mutabiq assigned project aur isolated QA environment mein routine, reversible tool discovery, selection, installation, configuration, execution aur maintenance independently manage karte hain. Koi fixed numerical tool-count ceiling nahi hai. Tool quantity need, compatibility, security, resource impact, ownership aur dependency safety se govern hogi. Detailed test selection, tool lifecycle aur role-specific permission rules sirf in documents mein maintain karo:

- [QA Automation Engineer — AUTOMATION_AUTONOMY_POLICY.md](../QA%20Automation%20Engineer/AUTOMATION_AUTONOMY_POLICY.md)
- [QA Testing Engineer — QA_AUTONOMY_POLICY.md](../QA%20Testing%20Engineer/QA_AUTONOMY_POLICY.md)

Is central README mein un policies ke test checklists ya tool lifecycle steps dobara copy na karo.

## 10. Tool Lifecycle & Self-Improvement

QA Automation Engineer ka tool lifecycle module tools ko CORE, ADAPTIVE, TEMPORARY aur PROTECTED classes mein manage karta hai. Repeatedly used core tools installed aur protected rahenge; task-scoped tools real usage aur dependency checks ke mutabiq review honge. Inventory reconciliation task start/close par aur deeper review weekly schedule hogi.

- `QA Automation Engineer/TOOL_LIFECYCLE_ENGINE.md` — lifecycle intelligence, safe install/cleanup gates aur self-improvement loop.
- `QA Automation Engineer/ARTIFACT_RETENTION_POLICY.md` — logs, temporary artifacts aur durable evidence ki separate retention.
- `QA Automation Engineer/tool_lifecycle_engine.py` — real tool usage record aur dry-run cleanup recommendations.

**Implementation boundary:** usage recording aur dry-run cleanup recommendations maujood hain. Allowlisted initial package installation ke liye `install_qa_tools.ps1` add kiya gaya hai. Automatic package updates/uninstalls, automatic artifact deletion aur Windows scheduled execution abhi implement nahi hue. Installer ko Windows par run aur verify karna abhi baqi hai.


## 11. Per-Engineer Isolated Tools Directories
Each QA Engineer has a dedicated `Tools/` directory. Every tool must be installed in its own subfolder under its owning engineer's directory. QA Automation tools belong only to `QA Automation Engineer/Tools/<ToolName>/`; manual QA utilities belong only to `QA Testing Engineer/Tools/<ToolName>/`. Global, system-wide, user-profile-wide and cross-engineer installs are prohibited. If isolated installation is unsupported, report BLOCKED rather than installing elsewhere. The two tool directories and environments must not be shared.


## 12. Evidence Verification (Capability 2)

QA PASS submissions must include a schema-version 1 JSON evidence manifest in the MCP `evidence` field. It must contain successful command exit-code records and artifact paths relative to the project-root `qa-evidence/` directory with SHA-256 hashes. The MCP server verifies file existence, path containment and hashes before accepting PASS. Plain-text evidence cannot unlock PASS. This verifies the submitted artifacts and recorded results; it does not independently execute the test command.

Manifest example:
```json
{
  "schema_version": 1,
  "task_id": "current-task-id",
  "commands": [{"command":"python -m pytest","exit_code":0,"executed_at":"2026-12-10T10:00:00Z"}],
  "artifacts": [{"path":"automation/report.txt","sha256":"actual-sha256-of-file"}]
}
```

## 13. Isolated QA Tool Installer (Capability 3)

- `qa_tools_manifest.json` is the allowlisted package manifest.
- `Core Configuration/install_qa_tools.ps1 -Engineer Automation` installs QA Automation packages into each tool's dedicated folder.
- `Core Configuration/install_qa_tools.ps1 -Engineer Manual` installs manual QA utilities into their own dedicated folders.
- `Core Configuration/install_qa_tools.ps1 -Engineer All` installs both groups.
- Python packages use per-tool `.venv`; Pyright uses a local npm prefix; Playwright browser binaries use its local `.cache`.
- CTest + Qt Test are detect-and-reuse only; the existing project Qt/CMake SDK is not duplicated.
- Node.js/npm and Python must already be available. The script does not perform system-wide runtime installation.
- `tool_installation_status.json` is generated only after the installer runs. GitHub containing the script is not proof that local packages are installed.

## 14. Project Impact Analysis (Capability 4)

Run `python "Intelligent System/Autonomous Engine/project_impact_analyzer.py" --project-root .`. It maps changed files to likely references and test files. This is heuristic analysis; if no reliable impact/test mapping is found, run full regression rather than trusting an incomplete map.

## 15. Self-Improvement (Capability 5)

Run `python "Intelligent System/Autonomous Engine/self_improvement_engine.py" --history "Intelligent System/qa_history.jsonl"`. It analyzes recorded verified history and produces recommendations. It does not edit source code, install dependencies, change governance/security policy or adopt recommendations without validation and approval.

## 16. Runtime Health Monitor (Capability 6)

Run `python "Intelligent System/Autonomous Engine/health_monitor.py" --state "Intelligent System/.intelligent_system_state.json" --evidence-root "qa-evidence" --tools-root "Intelligent System/QA Automation Engineer/Tools" "Intelligent System/QA Testing Engineer/Tools"`. It performs read-only checks and reports stale tasks, missing tool directories and low evidence-storage capacity. It does not restart services, terminate processes or delete data.

**Verification status:** Engine files, configuration and Windows installer are committed to GitHub. They still require execution on the user's Windows project environment. Do not mark local runtime installation or health as PASS until that evidence exists.


## 17. Built-in Engine Self-Tests

Capability engines ke standard-library self-tests run karo:

```powershell
python -m unittest discover -s "Intelligent System/Autonomous Engine/tests" -v
```

Tests evidence hash/path validation, impact fallback, self-improvement empty-history handling aur health reporting cover karte hain. Test run ke baghair PASS claim na karo.


## Automatic QA Tool Bootstrap

Development Readiness Gate ke start par `Core Configuration/AUTO_TOOL_SETUP.md` lazmi follow karo. Connected AI Agent dono QA Engineers ke isolated `Tools/` folders inspect kare, missing tools ko apne Terminal/PowerShell se install kare, aur versions/inventory/status verify kare. User ko routine PowerShell installation command manually chalane ko na kaho. Already verified tools ko reinstall na karo. Installation ya verification fail ho to readiness `BLOCKED`/`NOT_VERIFIED` rahe; installation ko QA test PASS na samjho.


## 18. Universal MCP Agent Compatibility

Host-neutral MCP compatibility, first-connection handshake, host capability boundaries aur verification-only Development Readiness Gate ki canonical policy [UNIVERSAL_MCP_AGENT_COMPATIBILITY.md](UNIVERSAL_MCP_AGENT_COMPATIBILITY.md) mein hai. Is README mein MCP workflow ke project-specific tools aur task gates hi define honge; connection/readiness policy yahan duplicate na karo.

## 19. Universal Autonomous Self-Healing Engine

Har task/readiness failure ke recovery scope, permissions, retry strategy aur evidence requirements ki canonical policy [AUTONOMOUS_SELF_HEALING_ENGINE.md](AUTONOMOUS_SELF_HEALING_ENGINE.md) mein hai. Autonomous Engine aur dono QA roles us policy ko follow karenge; recovery rules yahan dobara define na karo.

## 20. Autonomous Engine — Experience-Based Learning

Task experiences, VERIFIED lessons, evidence-gated learning aur retrieval ki implementation [Autonomous Engine/README.md](../Autonomous%20Engine/README.md) mein document hai. MCP start_task aur experience tools ki current implementation ko source of truth samjho; learning policy yahan duplicate na karo.

## 21. Autonomous Execution and Continuous Self-Optimization

Autonomous Engine ek hi unified engine hai. Iski responsibilities, operating loop, module ownership aur project-scoped permissions [Autonomous Engine/README.md](../Autonomous%20Engine/README.md) mein canonical hain. run_self_optimization_audit, record_optimization_result aur get_optimization_history MCP tools ki actual implementation server registry/source se verify karo; is README mein autonomy policy dobara maintain na karo.

### Single-engine autonomy rule

The Autonomous Engine is the only autonomy/optimization engine. It owns autonomous planning, task execution coordination, proactive whole-project inspection, self-healing policy, impact analysis, runtime health checks, optimization planning and evidence-based continuous improvement. It must run automatically at the start of every task and whenever a health/QA signal indicates degradation. The connected MCP AI Agent is the executor: it must not stop after reporting findings or recommendations. It must implement safe project-scoped improvements, run focused and risk-based regression checks, coordinate QA Automation Engineer then QA Testing Engineer, repair failures using distinct safe strategies, re-audit, and record measured before/after evidence. Continue until verified PASS or a genuine external/approval blocker. Routine project-scoped actions do not require repeated user approval. This does NOT grant administrator, system-wide, account-wide, secrets, paid-service, production-data, irreversible destructive, or out-of-project permissions; those remain approval-gated.
