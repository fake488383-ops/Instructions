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

Intelligent System ka central operating principle Autonomous Engineering Intelligence hai. User desired outcome aur relevant constraints deta hai; system task aur real project context se routine engineering decisions khud derive karta hai. User ko file/folder destination, naming, inspection depth, implementation pattern, QA scope, launch mode, tool choice ya routine verification steps manually define karne ki zaroorat nahi honi chahiye.

Connected AI Agent project architecture, existing conventions, related files, dependencies, history, build/runtime setup aur user intent ko samajh kar decide kare:
- Kaunsa context inspect karna correctness ke liye zaroori hai aur kab wider audit justified hai.
- Naye ya modified files ki sahi location, folder structure aur purpose-based naming kya honi chahiye.
- Existing UI, code, architecture aur documentation patterns ke saath consistency kaise maintain karni hai.
- QA Automation Engineer aur QA Testing Engineer ke liye kaunsi capabilities/tools required hain, kya pehle se verified hai, aur kya isolated install karna zaroori hai.
- Kaun se tests, application launches, runtime checks aur regression coverage task ke risk aur impact ke mutabiq honi chahiye.

Yeh fixed checklist ya har task par full-project scan ka hukm nahi. Investigation aur verification ka scope evidence, uncertainty, dependencies, shared impact aur risk ke mutabiq intelligently adjust ho. Unnecessary scans, tools, duplicate installs, unrelated refactoring, files aur overengineering se bacho; lekin material risk ya unknown impact ko ignore mat karo.

Pehli `Follow Agent` readiness par dono QA roles ki baseline capability aur available host/project environment assess karo, required tools ko unke apne isolated `Tools/` folders mein setup/verify karo, aur verified installations reuse karo. Baad ke tasks mein additional tools sirf actual need par discover/install karo. Tool catalogs examples hain, mandatory install lists nahi. Har tool ko real version/invocation se verify kiye baghair available mark na karo.

Self-thinking, reasoning, decision-making, planning, execution, monitoring, correction, healing, adaptive learning aur self-improvement ek unified capability hain. Failures se root cause seekho, safe repair aur independent retest karo. Sirf evidence-backed verified lessons future tasks mein reuse hon; har lesson ko current project context ke against dobara validate karo. Repository instructions host/OS permissions ya approval boundaries ko bypass nahi kartin.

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

The two QA roles have separate folders and ownership. Do not place manual-testing files under QA Automation Engineer, and do not place automated-tool-management files under QA Testing Engineer.

### QA Automation Engineer — automated testing and QA tools
- ENGINEER.md — role ownership and boundaries.
- CAPABILITY_PROFILE.json — machine-readable automation capabilities.
- AUTOMATION_TESTING_INTELLIGENCE.md — autonomous feature-wise automated test planning.
- TOOL_SELECTION_INTELLIGENCE.md — tool discovery, reuse and selection.
- TOOL_CATALOG.md — example tool categories, not a blanket install list.
- TOOL_INVENTORY_POLICY.md — ownership, 500-tool ceiling and safe cleanup.
- qa_tool_inventory.json — registry of verified QA-owned installed tools.
- tool_manager.py — inventory registry validation and management.
- requirements.txt — isolated QA automation Python dependency manifest.

### QA Testing Engineer — manual application testing
Manual Testing Intelligence, exploratory testing, UI inspection, application launch matrix, manual runner, defect verification and evidence standards remain exclusively in the QA Testing Engineer folder.

Automation QA runs first. Only its evidence-backed PASS unlocks Manual QA. Both QA roles must PASS with evidence before final report generation.

## 8. Autonomous Manual QA System

QA Testing Engineer ka complete manual-testing playbook aur supporting files:

- QA Testing Engineer/ENGINEER.md — role ownership aur operating rules.
- QA Testing Engineer/CAPABILITY_PROFILE.json — machine-readable capabilities aur QA gates.
- QA Testing Engineer/MANUAL_TESTING_INTELLIGENCE.md — risk-based test planning aur feature-wise manual scenarios.
- QA Testing Engineer/EXPLORATORY_TESTING.md — structured exploratory sessions aur safe bug discovery.
- QA Testing Engineer/UI_INSPECTION_STANDARDS.md — visual, layout, interaction aur Qt WebEngine checks.
- QA Testing Engineer/APPLICATION_LAUNCH_MATRIX.json — sirf verified Debug/Release/Qt launch targets; targets actual project inspect karne ke baad populate hon.
- QA Testing Engineer/manual_test_runner.py — explicit verified EXE launch, stdout/stderr capture aur session metadata. Yeh UI automation nahi karta aur khud PASS declare nahi karta.
- QA Testing Engineer/DEFECT_VERIFICATION_PROTOCOL.md — defect handoff, correction loop aur retesting.
- QA Testing Engineer/EVIDENCE_STANDARDS.md — screenshot, logs, reproduction steps aur truthful statuses.

Manual QA ka order Automation QA PASS ke baad hai. Actual application launch aur evidence ke baghair runtime PASS allowed nahi. connected AI Agent fix ke baad Automation QA aur phir Manual QA dono relevant checks dobara execute karenge.

## 9. QA Tool, Installation aur Execution Permissions

Dono QA Engineers ko assigned task ke scope mein routine testing tools use, install, configure, update aur execute karne ki standing permission hai. Har routine tool installation, test run ya QA-launched application ke liye repeated user approval na maango.

### QA Automation Engineer — Autonomous Test Intelligence

Har task par QA Automation Engineer khud:

1. Changed files, feature boundaries, dependencies, architecture aur risk inspect kare.
2. Feature-wise test matrix banaye: kis feature ko kaunsi testing type chahiye aur kyun.
3. Relevant test types select kare, jaise unit, integration, API/contract, UI automation, BDD/Gherkin, regression, smoke, compatibility, accessibility, security, performance/load, static analysis aur build verification. Har type har task par chalana zaroori nahi; irrelevant tests skip karne ki wajah record karo.
4. Har selected test type ke liye best compatible tool choose kare; existing project tools ko priority de aur duplicate tools install na kare.
5. Test cases/scenarios, test data, execution order, parallelism aur run/retry count risk, coverage, runtime, flakiness aur failure history ke mutabiq decide kare.
6. Tool install karne se pehle availability, compatibility, license/cost, security, version aur project impact inspect kare.
7. Tests execute kare, results analyze kare, failures reproduce kare aur evidence record kare.
8. connected AI Agent ki correction ke baad affected tests aur risk-based regression suite dobara run kare.

### Autonomous Tool Inventory — Hard Limit 500

- QA Automation Engineer ke managed QA tool inventory mein maximum **500 distinct tool packages/tools** ho sakte hain. 500 ceiling hai, target nahi; sirf zaroorat ke tools install karo.
- Har managed tool ka name, version, purpose, source, install date, last-used time, dependent tests, install scope aur owner record karo.
- Install se pehle inventory count check karo. Existing compatible tool reuse karo; zaroorat ho to approved trusted source se install karo.
- Capacity full ho to pehle unused/obsolete managed tools identify karo. Least-recently-used tools jo kisi active test, project dependency ya current task ke liye required nahi, unko safe tareeqay se uninstall karke phir required tool install karo.
- Cleanup automatic ho sakta hai, magar sirf QA Tool Manager ke explicitly registered/owned tools aur unki isolated dependencies tak. Project source files, user files, shared runtimes, system components, doosre agents ke tools ya user-installed software kabhi delete na karo.
- Shared dependency ko tab tak remove na karo jab tak dependency graph confirm na kare ke koi active project/test usay use nahi karta. Uncertain ownership/dependency ho to uninstall mat karo; BLOCKED note karo.
- Core tools, currently-used tools, pinned tools aur tools required by active tasks ko eviction se protect karo.
- Tool uninstall se pehle dependents check karo, removal log banao aur inventory count update karo. Cleanup fail ho to overwrite/force-delete na karo.
- Usage history aur inventory metadata retain karo; sirf managed package ko safe cleanup candidate samjho.
- Tool selection, installation, usage frequency aur cleanup task ki need ke mutabiq autonomous hon; fixed tool list ya fixed number of test runs force na karo.

### Testing frequency aur retries

- Test run count QA Automation Engineer evidence/risk ke mutabiq choose kare; har test ko arbitrary fixed number of times chalana zaroori nahi.
- Normal deterministic tests ke liye required successful execution aur relevant regression coverage verify karo.
- Flaky/transient failure par limited retries use karo (default maximum 3 total attempts per test per verification cycle); har attempt ka result record karo. Repeated failure ko hide ya PASS mein convert na karo.
- Performance/load tests ke iterations aur duration test objective, baseline aur environment ke mutabiq define karo.
- Correction ke baad impacted tests lazmi rerun hon; broader regression risk ke mutabiq select karo.
- Report mein actual test runs, attempts, selected tools aur skipped test types ki reasons show karo.

### Allowed automatic actions

- Project inspect karna aur relevant test framework/tool detect karna.
- Trusted official package managers/sources se task-relevant QA tools install/update/uninstall karna.
- Project-local ya isolated test environments configure karna.
- BDD/Gherkin scenarios aur automated test cases create/update/run karna.
- Build, test, lint, static analysis, coverage, security, performance aur regression commands execute karna.
- Debug/Release application ya EXE launch karna, aur test ke baad sirf apni launched test instance close karna.
- Test ke liye temporary files, logs, screenshots, reports aur test artifacts create karna.
- Test output, process exit codes, runtime logs aur available performance/resource metrics collect karna.
- Failure reproduce karna, evidence record karna aur connected AI Agent ko correction ke liye return karna.

### Permission boundaries

- Tool installation task-relevant, minimum-required aur trusted source se honi chahiye. Unknown scripts/binaries ya untrusted download execute na karo.
- Admin/elevated privileges, system-wide settings changes, firewall/security changes, credentials/secrets access, paid services/license purchase, destructive cleanup outside managed QA tools, production data modification, ya project se bahar broad changes ke liye pehle user approval lazmi hai.
- Existing project dependencies ya lockfiles ko bila-wajah replace/upgrade na karo. Compatible version prefer karo aur changes document karo.
- User ki active application/session ko band na karo; sirf woh process close karo jo QA ne khud test ke liye launch kiya ho.
- Tool install ya test fail ho to reason aur evidence report karo. Permission boundary ki wajah se action rukay to BLOCKED report karo.
- Installation successful hona test PASS ka proof nahi. Har test ka actual result alag verify karo.

### QA Testing Engineer access

QA Testing Engineer application/EXE launch kar sakta hai, UI aur user flows manually test kar sakta hai, approved trusted sources se task-relevant runtime/testing utility install kar sakta hai, screenshots/logs collect kar sakta hai aur sirf apni QA-launched test instance close kar sakta hai. Automated test strategy aur 500-tool inventory ki ownership QA Automation Engineer ke paas rahegi.

Yeh standing permissions sirf in do QA roles aur assigned task ke relevant scope par apply hoti hain.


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


## 18 Universal MCP Agent Compatibility

Intelligent System is an MCP server, not a connected AI Agent-, Kilo Code-, VS Code-, or vendor-specific integration. Any AI agent host that implements the Model Context Protocol (MCP) and supports a local stdio server can connect to this framework.

### Host-neutral connection contract

1. The host launches the configured Python command with `Intelligent System/Core Configuration/server.py` as the stdio MCP server.
2. The host must support MCP tool discovery and invocation. It must not assume that merely displaying a connected-server indicator proves tool execution.
3. After connecting, the agent must discover the available tools and call `get_system_capabilities` and `get_workflow_status`. A successful real tool response is the minimum MCP handshake evidence.
4. The agent then follows this README and the root `AGENTS.md`; the host-specific MCP configuration belongs only in that host's settings. Do not add host-specific configuration files to the project unless the user explicitly requests them.
5. If a host cannot launch stdio MCP servers, discover tools, or invoke them, report `BLOCKED` with the exact unsupported capability. Do not claim compatibility based only on configuration syntax.
6. Agent identity is runtime metadata, not a fixed framework role. Record the connected host/agent name and version when available; never hard-code a particular vendor as the implementation agent.

### Compatibility boundary

MCP compatibility means the server can expose its tools to any conforming host. It does not guarantee every host can execute PowerShell, install packages, launch desktop applications, inspect screenshots, or interact with the local project. The connected agent must independently verify those host capabilities during Development Readiness. Missing capabilities must be reported as `BLOCKED` or `NOT_VERIFIED`, never silently assumed.

### First connection: verification-only Development Readiness Gate

Jab Intelligent System kisi project mein pehli dafa setup ho, ya uski readiness/MCP connection abhi verified na ho, user ke `follow agent.md`, `follow agents.md`, `follow AGENTS.md` ya `follow agent roadmap` kehne par yeh gate automatically start karo. Root entry file ka actual naam `AGENTS.md` hai; trigger phrase `follow agent.md` bhi isi file ko refer karta hai.

**Is phase ka maqsad sirf Intelligent System ko development ke liye ready aur verified banana hai.** Is phase mein:
- Product feature implement nahi karna.
- Application source code edit, refactor ya restructure nahi karna.
- User ke development task par coding start nahi karni.
- Sirf readiness se related configuration, MCP connection, framework dependency, QA tool setup, test harness ya verification defect ko safe project-scoped tareeqay se repair kiya ja sakta hai.

The connected AI Agent must autonomously verify:
1. **MCP server:** Python/runtime requirement, server script path, stdio launch, clean startup, shutdown behavior and absence of startup errors.
2. **Live connection:** MCP client successfully connects; discovers the real server tools; invokes `get_system_capabilities` and `get_workflow_status`; receives valid responses; and records a genuine request/response round trip.
3. **Agent communication:** The connected AI Agent can invoke the Intelligent System tools and correctly receive/interpret their responses. A saved config or green connection indicator alone is not proof.
4. **Host capabilities:** Actual availability of terminal/PowerShell (when applicable), project file inspection, command execution, build/test execution, EXE launch and desktop interaction where required. Verify each separately; unavailable capabilities are BLOCKED/NOT_VERIFIED, never assumed.
5. **Intelligent System resources:** Required configuration, workflow tools, Autonomous Engine, recovery/evidence mechanisms and self-tests are present and operational.
6. **QA roles:** Exactly two roles exist and are correctly separated: QA Automation Engineer and QA Testing Engineer. Verify their role files, capability profiles, policies, folders and ownership boundaries. No other engineer roles or Engineer Team are to be created or assumed.
7. **QA tools:** Inspect both isolated QA tool environments, reuse verified installations, install only missing allowlisted tools through the connected agent's own terminal, verify installed versions and run tool smoke checks. Installation by itself is not a QA PASS.
8. **Framework and project readiness:** Run Intelligent System self-tests, inspect the existing project structure/technology/build configuration and verify available build/launch prerequisites without modifying product source. Run only non-destructive readiness probes.
9. **Evidence and reporting:** Record actual commands, exit codes, tool responses, versions, logs and artifact hashes where required. Every mandatory gate must have a truthful PASS/FAIL/BLOCKED/NOT_VERIFIED result.

**Persistent repair and verification loop:** Har safely repairable readiness failure par connected AI Agent root cause diagnose kare, sirf readiness-related safe repair execute kare, phir failed check aur uske dependent checks dobara run kare. Koi fixed retry limit nahi; har retry mein distinct evidence-based strategy use karo, failed command ko blindly repeat na karo. Independent checks continue rakho. Loop tab tak chale jab tak tamam mandatory checks evidence-backed PASS na hon ya genuine external capability, approval, permission ya safety blocker document na ho.

**Development lock:** Jab tak tamam mandatory checks PASS nahi hotay, Intelligent System ko `NOT READY` rakho aur product development start na karo. Sirf complete PASS ke baad `DEVELOPMENT READY` report do. Uske baad future development prompts par existing verified MCP connection reuse karo; readiness tools ko bila-wajah reinstall na karo.

## 19. Universal Autonomous Self-Healing Engine

`Core Configuration/AUTONOMOUS_SELF_HEALING_ENGINE.md` is the mandatory recovery policy for all task and readiness failures. It covers project/code/configuration, agent/MCP, both QA roles, tools/dependencies, build/deployment, EXE/runtime/UI, framework health and evidence/governance failures—not only a particular DLL or technology.

The connected AI Agent detects, diagnoses, plans and executes authorized local repairs. QA Automation Engineer and QA Testing Engineer perform their respective automated and real-runtime retests. Governance verifies evidence and prevents false PASS. The MCP server persists recovery cases and enforces the recovery state machine through `start_recovery`, `record_recovery_attempt`, `complete_recovery` and `get_recovery_status`.

Recovery ka default attempt budget unlimited hai; arbitrary retry count par kaam band nahi hoga. Agent har attempt mein naya evidence aur distinct safe strategy use kare, failed action blindly repeat na kare. Risky changes require backups/rollback. Elevated/system-wide/security/destructive/paid/credential or out-of-scope actions require user approval. Sirf jab approval, unavailable host capability, unsafe action ya koi nayi safe strategy na bache, tab evidence preserve karke genuine BLOCKED report karo.

**Execution boundary:** MCP records and governs recovery; it does not itself execute local PowerShell, edit files or operate the desktop. Those actions must be performed by the connected AI Agent using capabilities it has actually verified. A recovery is RESOLVED only after independent retesting and evidence-backed verification. Repository changes alone do not prove the feature works on Windows.



## 20. Autonomous Engine — Experience-Based Learning

The Autonomous Engine stores task experiences so the connected agent can learn from previous outcomes instead of repeating known mistakes.

- adaptive_learning_engine.py records experiences, retrieves relevant lessons and validates lessons.
- experience_history.jsonl is created locally on first use.
- tests/test_adaptive_learning_engine.py covers pending/verified lesson rules and retrieval.

### Learning loop
1. Every task start automatically searches relevant VERIFIED lessons through `start_task`; the connected AI Agent must inspect and use applicable results.
2. After work, record the outcome, category, concise lesson and evidence reference.
3. New lessons remain PENDING; a failure is diagnostic history, not a trusted fix.
4. Independently reproduce or verify the proposed lesson.
5. Only PASS with verification evidence and a named verifier promotes it to VERIFIED.
6. Future searches return VERIFIED lessons by default. Pending lessons are opt-in and never proven fixes.

The engine uses keyword matching; it is not a trained model. It retrieves experience to improve the connected AI Agent's next implementation decisions. The MCP server automatically returns matching lessons at task start and automatically records/promotes a lesson after both QA stages pass. The connected AI Agent must still check current project context before applying it.

### Safety
Never store credentials, secrets, personal data or unrestricted source dumps. This engine does not automatically edit source code, governance/security rules or dependencies, and does not blindly replay old actions. Verified lessons may become stale and must be checked against the current project.

### MCP tools
- record_experience: save an outcome and proposed lesson as PENDING.
- search_experiences: retrieve relevant VERIFIED lessons; optionally include pending records for investigation.
- validate_experience: independently validate a lesson and promote it only on evidence-backed PASS.

Repository implementation and tests are added; local Windows execution and live Kilo Code MCP invocation remain unverified until run in the user's environment.


## 21. Autonomous Engine — Autonomous Execution and Continuous Self-Optimization

`Autonomous Engine/` is the proactive optimization and continuous improvement layer. It works through the existing MCP server and the already-connected AI Agent; it does not add a second agent, adapter or connection.

### Required behavior

- Discover weaknesses even when the user has not named them: inspect project structure, source syntax, configuration integrity, maintenance debt, duplicated content and available performance telemetry.
- Evaluate performance, reliability, maintainability, security posture, workflow efficiency and implementation quality. Use dedicated profilers/scanners and real runtime evidence for claims that static inspection cannot prove.
- Prioritize findings by impact, confidence, affected scope and change risk. Separate confirmed defects from heuristic opportunities.
- The audit itself is read-only. The connected AI Agent reviews findings, checks current project context and verified lessons, then performs safe in-scope implementation—not advice-only output.
- After implementation, run relevant automated QA and actual application/manual QA where applicable. Capture before/after measurements, changed files, logs and reproducible evidence.
- On failure, return to the connected agent for a distinct safe repair strategy and retest. Never repeat a failed strategy blindly or claim improvement without evidence.
- Record optimization outcomes through MCP. Only independently verified PASS outcomes may become trusted Adaptive Intelligence experiences.

### Standing project-scoped autonomy

Connected AI Agent ko assigned project ke andar source, tests, documentation aur project-local configuration inspect/update karne; project-local builds, tests, profilers, linters aur security scanners chalane; trusted task-relevant dependencies isolated environments mein install karne; algorithms, memory, I/O, caching, concurrency aur workflows optimize karne; aur risky edits se pehle backup/rollback banane ki standing permission hai. Routine safe work ke liye baar baar approval mat mango.

### Approval boundary

Administrator/elevated access, system-wide ya user-profile changes, firewall/antivirus/security controls, credentials/secrets, paid services, production data, destructive/irreversible actions, user-data/history deletion, governance/security-policy changes aur assigned project se bahar edits approval ke baghair allowed nahi. Unknown scope par action skip karo. Kabhi privilege escalate, security weaken, user-owned process terminate ya uncertain dependency delete na karo.

### MCP tools

- `run_self_optimization_audit`: read-only discovery stage used by the unified engine; the connected AI Agent then performs safe approved implementation and verification.
- `record_optimization_result`: task-linked optimization outcome and evidence record.
- `get_optimization_history`: recent optimization history.

Run unified engine tests:

```powershell
python -m unittest discover -s "Intelligent System/Autonomous Engine/tests" -v
```

Repository implementation is not proof of local runtime operation. Live MCP handshake, test execution, Windows project audit and measured application performance remain NOT_VERIFIED until the connected agent executes them and supplies evidence.


### Single-engine autonomy rule

The Autonomous Engine is the only autonomy/optimization engine. It owns autonomous planning, task execution coordination, proactive whole-project inspection, self-healing policy, impact analysis, runtime health checks, optimization planning and evidence-based continuous improvement. It must run automatically at the start of every task and whenever a health/QA signal indicates degradation. The connected MCP AI Agent is the executor: it must not stop after reporting findings or recommendations. It must implement safe project-scoped improvements, run focused and risk-based regression checks, coordinate QA Automation Engineer then QA Testing Engineer, repair failures using distinct safe strategies, re-audit, and record measured before/after evidence. Continue until verified PASS or a genuine external/approval blocker. Routine project-scoped actions do not require repeated user approval. This does NOT grant administrator, system-wide, account-wide, secrets, paid-service, production-data, irreversible destructive, or out-of-project permissions; those remain approval-gated.
