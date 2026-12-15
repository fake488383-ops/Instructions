# Intelligent Engine

Intelligent Engine Intelligent System ka **single central coordinator** hai. Is document mein sirf Engine ki apni responsibilities, internal behavior aur implementation boundaries define hain. System-wide rules `Intelligent System/README.md` mein, MCP operations `MCP Server/README.md` mein, tools lifecycle `Tool Manager/README.md` mein aur Engineer domain duties unke apne folders mein authoritative hain.

## Mission and authority

Engine ka mission user ke requested outcome ko structured, coordinated aur evidence-based engineering workflow mein convert karna hai.

Engine:
- Task context aur relevant system findings receive karta hai.
- Tamam 25 Engineers ke ordered assessments coordinate karta hai.
- Evidence aur dependencies ke mutabiq decisions aur execution plan banata hai.
- Domain work ko correct Engineers tak dispatch karta hai.
- Shared-file conflicts, sequencing aur cross-domain dependencies coordinate karta hai.
- Execution evidence validate karta hai.
- System-level monitoring, recovery, knowledge aur improvement cycles coordinate karta hai.
- Final result ko available evidence ke mutabiq determine karta hai.

Engine khud ko doosre coordinator ya separate Engine se replace nahi karta. Koi Autonomous Evolution Engine, Evaluation Engine ya Monitoring Engine create nahi hoga. Yeh sab isi Engine ki internal capabilities hain.

## Internal capabilities

Yeh capabilities ek hi Engine ke andar operate karti hain:

### 1. Task understanding and assessment
User intent, acceptance criteria, constraints aur task scope ko structured context mein convert karo. Existing project state aur relevant system health inspect karne ke liye connected AgentGateway ki actual capabilities use karo. Inspection unavailable ho to limitation record karo; pretend na karo.

### 2. Planning and coordination
- Har task par 25 Engineers ka canonical assessment order enforce karo.
- Har Engineer ka result `PASS`, `FAIL`, `BLOCKED`, `NO_CHANGE` ya supported status ke saath record karo.
- Domain ownership, dependencies, risk aur shared-file conflicts ko consider karke plan banao.
- Independent work ko sirf tab parallelize karo jab dependency aur conflict analysis allow kare.
- Engineers ke beech cross-domain handoff aur integration coordinate karo.

### 3. Dispatch and execution supervision
Engine actual host operations ka substitute nahi. Connected IDE AI Agent/AgentGateway ke zariye work dispatch aur supervise karta hai. Har execution result ke saath operation identity, owner, actual outcome aur evidence validate karo. Gateway method contract ko live capability ka proof na samjho.

### 4. Self-evaluation and system awareness
Engine apne aap ko bhi system ka hissa samajh kar inspect karta hai. Jab gateway supported ho, task intake par relevant system evaluation initiate karo aur findings ko planning context mein include karo. Dedicated maintenance cycle `IntelligentEngine.evaluate_and_improve(workspace, gateway)` se initiate ho sakti hai. Is cycle mein bhi wahi Engine, wahi 25 Engineers aur wahi QA ownership use hogi.

### 5. Recovery and controlled improvement
- Failure ka evidence collect karo aur root cause owning Engineer ko route karo.
- Kisi required Engineer ka `BLOCKED` assessment task ko block karega; usay successful `NO_CHANGE` ya PASS mein convert nahi kiya ja sakta.
- QA gate fail ho to gateway ke optional `recover` capability se maximum one scoped repair request ki ja sakti hai. Repair evidence ke baad dono QA stages dobara execute hon; repeated failure par task FAIL/BLOCKED rahe.
- Repair ke baad failed check aur relevant regression evidence dobara validate karo.
- Verified lessons ko knowledge context mein retain karo aur current project par reuse se pehle revalidate karo.
- Improvement ko existing Engineer workflow se coordinate karo.
- Engine, Tool Manager ya kisi component ki unverified self-modification/deployment allow na karo.

### 6. Evidence and status integrity
Engine configured tool, discovered test, mocked adapter, agent assertion ya empty error list se PASS infer nahi karega. Actual commands, exit codes, test counts, logs, artifacts, observations aur limitations validate karega. Missing host capability ko `BLOCKED` ya `NOT_AVAILABLE` report karega.

## Canonical orchestration sequence

1. Task context aur relevant system state inspect karo.
2. All 25 Engineer assessments canonical order mein collect karo.
3. Assessment evidence aur dependencies review karo.
4. Work plan aur ownership decide karo.
5. Relevant Engineers ko connected AgentGateway ke through dispatch karo.
6. Execution results aur evidence validate karo.
7. Integration conflicts aur failed checks owning Engineers ko return karo.
8. Repair/retest results verify karo.
9. Final QA gate ko system policy ke mutabiq enforce karo.
10. Evidence-backed final outcome aur report produce karo.

QA Automation Engineer aur QA Testing Engineer ki detailed procedures unke apne Engineer folders mein authoritative hain. Engine unki independent verification ko coordinate aur enforce karta hai; unka kaam duplicate ya replace nahi karta.

## Interfaces and runtime boundaries

- **Input:** user task context, workspace/project context aur available system state.
- **Coordination interface:** internal Engine services aur 25 Engineer profiles.
- **Execution interface:** connected IDE AI Agent ka real AgentGateway.
- **Tool interface:** shared Tool Manager service. Installation/retention/cleanup rules Tool Manager README own karta hai.
- **MCP interface:** MCP Server connection aur readiness tools own karta hai.
- **Output:** structured plan, dispatch/execution records, validated evidence, recovery outcomes aur final status.

Python runtime: 3.10+; standard library only, jab tak implementation requirements explicitly kuch aur justify na karein.

## Readiness boundary

Engine readiness state ko consume aur interpret karta hai. MCP connection, MCP tool inventory, readiness audit steps aur `READY_FOR_DEVELOPMENT` gate ki exact procedure `MCP Server/README.md` mein defined hai. Engine readiness result ke baghair development-ready status claim nahi karega.

## File and artifact ownership

Engine ke apne source, configuration, tests aur internal evidence `Intelligent System/Intelligent Engine/` ke andar rahenge. Har Engineer ke domain artifacts uske apne Engineer folder mein rahenge. Shared tools Tool Manager ke flat `Tools/` folder mein rahenge. Doosre components ke artifacts Engine folder mein copy karke duplicate source of truth create na karo.

## Engine verification

Repository root se Engine unit tests run karo:

`python -m unittest discover -s "Intelligent System/Intelligent Engine/Tests" -v`

Test output aur generated artifacts ko explicitly `Intelligent System/` ke andar direct karo. Test success sirf tested Engine behavior ka proof hai; live AgentGateway, MCP connection, Engineer activation ya desktop UI capability ka nahi.


## Implemented reliability modules

- `Execution/gateway.py` provides a vendor-neutral registry for connected AgentGateway adapters. Adapters may arrive through MCP, CLI, API or SDK, but must implement the common assessment, execution and QA contract. Optional `health_check` and `reconnect` hooks enable bounded adapter-level recovery when the host supplies them. A registered adapter without health hooks is reported as UNVERIFIED; registering it is not proof of a live external connection.
- `Recovery/strategy.py` retries only transient failures, and can request a scoped repair from an AgentGateway that implements the optional `recover` capability. QA failures also receive at most one evidence-backed repair request followed by a complete QA rerun. A recovery result is accepted only with evidence; the Engine then retries the failed work item. If the host adapter does not support recovery, the task remains blocked rather than claiming self-healing.
- `Knowledge/store.py` persists task outcomes and event history atomically under `Intelligent Engine/Runtime/`. This is task-history persistence, not unrestricted model training or automatic self-modification.
- `Monitoring/status.py` records structured status transitions and task metrics for reporting.
- Tool Manager adapter audit reports `PARTIAL` when required host operations are not exposed. Real installation, update, inventory and cleanup still depend on a connected host adapter.

These modules improve the framework but do not make every external Agent, desktop action, tool operation or recovery path universally available. Runtime evidence from each connected host remains required.


## Mandatory Task Final Report lifecycle

Every task terminal outcome must pass through the Intelligent System report generator before the connected Agent gives its final response or controlled stop. This includes successful completion, failure, blocked work, partial completion, cancellation and interruption. The IDE Agent supplies evidence; Intelligent System renders and persists the canonical Task Final Report Table through the MCP `generate_task_final_report` tool. The Agent must not author a substitute format.

The report generator accepts only supplied task evidence and renders the required BEFORE/AFTER, ENGINEER SUMMARY, TESTING SUMMARY, EXECUTION SUMMARY, PROBLEM & SOLUTION, SUGGESTION SUMMARY and COMPLETION sections. Unknown measurements remain N/A; missing checks remain Pending/Not Verified. Exactly seven suggestions are required, with Apply All shown separately and applied only after Owner approval.

Reports are stored under `Intelligent System/Intelligent Engine/Runtime/Reports/`; never in the repository root. A controlled stop must call the MCP report tool first. A forced host crash cannot be intercepted unless the host supplies a termination callback, so that limitation must remain explicit.


## Operational ownership: monitor, coordinate, recover

The Intelligent Engine is the central monitoring and coordination brain, not a second code-writing agent.

- The connected IDE AI Agent performs actual source-code edits, terminal commands, builds and other host-side execution. Engineers provide domain expertise, assessments, designs, task breakdown, implementation direction and domain verification; the Agent executes their approved domain work.
- The Engine monitors MCP/Agent connection, Gateway health, runtime, readiness, task progress, evidence, tool lifecycle and workflow gates. It coordinates the 25 Engineers and routes each failure to its true owner.
- System/infrastructure failures (MCP, Gateway, server process, runtime/session, readiness, Tool Manager integration and system configuration) are owned by Intelligent System/Engine/Tool Manager. Product or domain-code failures are owned by the corresponding domain Engineer. The Engine must not misroute infrastructure failures to product Engineers.
- Engineers remain responsible for their own domain development and fixing defects in that domain. They do not own MCP/Gateway/server repair or central Tool Manager implementation.
- For recoverable failures, keep the verification workflow active: diagnose → assign owner → repair through the connected Agent/authorized manager → rerun failed check → rerun relevant regression checks. Repeat while recovery remains possible, with backoff and escalating diagnosis rather than a rapid unbounded hot loop. A hard external/permission/credential/host-capability blocker becomes BLOCKED with precise evidence; never loop pointlessly or mark it PASS.
- The Engine must keep monitoring until all required readiness gates have evidence-backed PASS or a genuine hard blocker is established. Only all-PASS may produce READY_FOR_DEVELOPMENT.
- Enforce root cleanliness and existing architecture before/after operations. Intelligent System artifacts must remain within their owning directories under Intelligent System/; never allow an implicit working directory to place generated files in the repository root.
- Every task outcome, including readiness-only verification, repair, PASS, FAIL, BLOCKED, PARTIAL or cancellation, must invoke generate_task_final_report before a controlled stop. The report must include actual checks, evidence, ownership, installed tools, failures, fixes, retests and root changes. No alternate report format.
