# Intelligent System

Yeh folder AI Agent ke task workflow ko control aur verify karta hai. Root `AGENTS.md` iska single entry point hai.

## 1. Task ka complete workflow

Har user request par isi order ko follow karo:

1. **User Prompt:** User ka exact goal, constraints aur acceptance criteria samjho.
2. **Intelligent System Analysis:** Existing project ko inspect karo, request ko analyze karo, scope aur risks identify karo, aur clear execution plan banao. Jo information verify nahi hui usay assumption ke taur par label karo.
3. **AI Agent Execution:** AI Agent approved plan ke mutabiq code changes aur project commands execute kare. Actual changed files, commands aur results ka evidence record kare.
4. **QA Automation Engineer:** Automated checks pehle chalaye: relevant unit, integration, regression, static checks, BDD scenarios aur build/tests. Sirf project mein available aur task-relevant checks run hon. Missing test infrastructure ko PASS na samjho.
5. **QA Testing Engineer:** Automation PASS ke baad application ko manually launch karke real UI, navigation, user flow aur requested feature verify kare. Jahan applicable ho Debug/Release launch ko alag verify kare.
6. **Final Report:** Dono QA stages evidence-backed PASS honay ke baad hi task complete declare karo aur root `AGENTS.md` ka existing Task Final Report format use karo.

Agar Automation QA fail, blocked ya unverified ho to Manual QA ko PASS ke liye bypass mat karo. Task AI Agent ko correction ke liye wapas do. Correction ke baad execution evidence aur dono relevant QA stages dobara record karo. Agar Manual QA fail ho to correction ke baad Automation QA aur Manual QA dono dobara chalao.

## 2. MCP connection

Is folder ka `server.py` MCP server hai aur stdio transport use karta hai. AI Agent host ko is server se connect karna hoga. Host configuration ka exact format AI Agent ke supported MCP client ke mutabiq set karo.

Server launch command:

```bash
python "Intelligent System/server.py"
```

Python 3.10+ aur dependency install:

```bash
python -m pip install -r "Intelligent System/requirements.txt"
```

`intelligent_system.config.json` mein generic launch metadata aur required workflow tools listed hain. Is file ko host-specific MCP config samajh kar blindly copy na karo; host ke MCP settings mein command aur absolute `server.py` path map karo.

Connection tabhi verified hai jab AI Agent host server ko start/connect kar sake aur `get_workflow_status` tool ka real response receive kare. Sirf config file likh dena successful connection ka proof nahi hai.

## 3. MCP workflow tools

- `start_task`: User prompt, analysis aur execution plan register karta hai.
- `record_execution`: AI Agent ke implementation summary aur evidence ko register karta hai; iske baad Automation QA stage khulti hai.
- `record_automation_qa`: Automation QA ka PASS/FAIL/BLOCKED/NOT_VERIFIED result aur evidence record karta hai.
- `record_manual_qa`: Manual QA ka PASS/FAIL/BLOCKED/NOT_VERIFIED result aur evidence record karta hai.
- `get_workflow_status`: Current task aur stage status deta hai.
- `generate_final_report`: Sirf dono QA PASS honay par verified workflow report deta hai.

MCP server khud user prompt ka AI analysis ya project code execution nahi karta. Analysis aur implementation connected AI Agent karta hai; server workflow stages, evidence aur QA gates ko enforce karta hai.

## 4. Evidence aur truthful status

- PASS ke saath actual evidence lazmi hai.
- FAIL, BLOCKED aur NOT_VERIFIED ko kabhi PASS mein convert na karo.
- Test run nahi hua to usay run hua report na karo.
- Automation QA PASS se pehle Manual QA stage unlock nahi hoti.
- Dono QA PASS se pehle Final Report completion unlock nahi hoti.
- Project-specific commands aur test tools pehle inspect karo; commands ya results invent mat karo.

## 5. QA ownership

- `QA Automation Engineer/README.md`: automated testing, BDD scenarios aur test-tool setup ki responsibility aur acceptance criteria.
- `QA Testing Engineer/README.md`: manual application launch, UI testing aur runtime verification ki responsibility aur acceptance criteria.

Dono QA roles ek doosre ka substitute nahi hain. Automation QA pehle aur Manual QA baad mein chalegi.

## 6. Fixed Engineer Roles

The Intelligent System has exactly two engineer roles and no others:

1. `QA Automation Engineer` — performs automated checks first.
2. `QA Testing Engineer` — performs manual application testing only after Automation QA passes.

CLINE is the implementation AI Agent, not an additional engineer. Do not load, create, infer, count, or report any other engineer roles. Any stale external registry or status output showing a different engineer count must be treated as a configuration mismatch and must not override this authoritative two-role definition.

## 7. QA Tool, Installation aur Execution Permissions

Dono QA Engineers ko task ke scope ke andar required testing tools use karne, install karne, configure karne aur execute karne ki standing permission hai. Har choti installation ya application launch ke liye user se dobara permission na maango.

### Allowed automatic actions

- Project inspect karna aur relevant test framework/tool detect karna.
- Required test tools aur dependencies ko official package managers ya trusted official sources se install/update karna.
- Jahan mumkin ho project-local virtual environment, project-local package scope ya isolated tool installation use karna.
- BDD/Gherkin scenarios aur automated test cases create/update/run karna.
- Build, test, lint, static analysis, coverage aur regression commands execute karna.
- Debug/Release application ya EXE launch karna, test ke baad apni launched test instance close karna.
- Test ke liye temporary files, logs, screenshots, reports aur test artifacts create karna.
- Test output, process exit codes, runtime logs aur available performance/resource metrics collect karna.
- Failure reproduce karna, evidence record karna aur CLINE ko correction ke liye return karna.

### Permission boundaries

- Tool installation task-relevant, minimum-required aur trusted source se honi chahiye. Unknown scripts/binaries ya untrusted download execute na karo.
- Admin/elevated privileges, system-wide settings changes, firewall/security changes, credentials/secrets access, paid services, license purchase, destructive cleanup, production data modification, ya project se bahar broad changes ke liye pehle user approval lazmi hai.
- Existing project dependencies ya lockfiles ko bila-wajah replace/upgrade na karo. Compatible version prefer karo aur changes document karo.
- User ki active application/session ko band na karo; sirf woh process close karo jo QA ne khud test ke liye launch kiya ho.
- Tool install ya test fail ho to reason aur evidence report karo. Permission boundary ki wajah se action rukay to BLOCKED report karo.
- Installation successful hona test PASS ka proof nahi. Har test ka actual result alag verify karo.

### Role-specific access

- **QA Automation Engineer:** Automated/BDD test tools install aur configure kar sakta hai; test scripts, test suites, build/test commands aur logs execute kar sakta hai.
- **QA Testing Engineer:** Application/EXE launch kar sakta hai; UI aur user flows manually test kar sakta hai; screenshots/logs collect kar sakta hai. Automated test framework ki ownership QA Automation Engineer ke paas rahegi.

Yeh standing permissions sirf in do QA roles aur assigned task ke relevant scope par apply hoti hain.