# Intelligent Agent MCP Server

Yeh Intelligent Agent ka single MCP connection gateway hai. Kilo Code, Cline aur doosre compatible IDE clients isi server se connect karte hain. Har Engineer ya client ke liye alag MCP server ki zaroorat nahi.

## Responsibility boundaries

- **MCP Server:** MCP handshake, tool discovery, authorized workspace/host capabilities aur raw evidence persistence. Yeh task planning, Engineer selection, orchestration ya quality-gate decisions nahi karta.
- **Intelligent Agent:** Sirf main domain folder ka naam; iska koi separate executable workflow/controller nahi.
- **Execution Engine:** Task intake, project discovery, planning, decisions, tamam 25 Engineers ka assessment dispatch, implementation coordination, defect routing aur recovery ka sole operational owner.
- **Execution Engine:** Operational workflow, planning, decisions, Engineer coordination, execution, QA routing aur recovery ka runtime. Shared Engineer experience storage aur execution protocol bhi isi ke andar hain.
- **Monitor:** Governance, permissions, evidence audit aur independent quality gates. Runtime entry point Monitor/Runtime/Engine.py; gate implementation Monitor/Runtime/Gates.py.
- **Connected IDE AI client:** Apni native subagent capability se actual AI workers dispatch karta hai aur authorized host actions perform karta hai.

System-wide ownership aur Golden Rules ke liye Intelligent Agent/README.md authoritative hai. Complete readiness aur development lifecycle ke liye Intelligent Agent/Execution Engine/Autonomous Execution Protocol.md authoritative hai. Execution Engine 25 Engineer prompts banata, parallel task calls coordinate karta, reports collect karta aur implementation/QA/recovery manage karta hai. Is file mein sirf MCP aur client-integration details rakhi jati hain.

## Client subagent dispatch

Har task par Execution Engine tamam 25 Engineers ka ek assessment cohort mangta hai. Client ko tamam 25 independent subagent calls ek hi assistant message mein dispatch karni hain; har prompt mein exact Engineer role aur uski Engineer Team/<role>/Identity/Instruction.md file ka path dena hai. Tamam 25 distinct role-specific responses milne aur validate hone se pehle implementation shuru na karo. Serial execution, profile-read ko actual activation kehna, ya fabricated receipts allowed nahi.

**Kilo Code:** Native Task tool ka live schema use karo. Har call mein:
- subagent_type="general"
- non-empty, role-specific description
- role-specific prompt containing the Engineer identity and its Identity/Instruction.md path
- background=true

"general" Kilo Code ka generic worker type hai; yeh 25 Engineer roles mein se koi extra role nahi. Engineer ka domain identity prompt mein hota hai. Custom Kilo subagent tabhi use karo jab woh client mein waqai configured ho. Agar arguments reject hon, live Task schema dobara inspect karo aur sirf failed, abhi tak unstarted call correct karo. 25 calls ko ek hi assistant message mein issue karo.

Doosre IDE clients ke liye unka native live subagent/task schema follow karo; Kilo-specific arguments un par apply na karo. Agar client 25 independent workers support nahi karta, actual limitation ko BLOCKED report karo. Fake parallelism ya silent serial fallback mat karo.

## MCP configuration

Run the server with the configured Python interpreter:

~~~powershell
python "Intelligent Agent/MCP Server/Server.py"
~~~

Recommended environment variable:

~~~text
INTELLIGENT_AGENT_ROOT=<absolute path to the Intelligent Agent folder>
~~~

Agar variable omit ho, server apne location se root resolve kar sakta hai. Agar set karo to woh exact Intelligent Agent folder hona chahiye, repository root nahi. Obsolete INTELLIGENT_SYSTEM_ROOT supported nahi hai.

Ek hi client configuration entry rakho. Duplicate global/project entries create na karo jab tak client ki documented configuration precedence iski zaroorat na bataye. Configuration ke baad client reload/restart karo aur handshake, tools/list, aur kam az kam ek real tool invocation verify karo.

## Exposed host capabilities and safety

- Workspace-contained file discovery/read/write.
- Bounded project test/build commands through run_project_command.
- launch_project_application existing workspace-contained EXE launch karta hai aur process ID deta hai. Process launch GUI functionality ka proof nahi; QA Testing ko UI separately interact karni hoti hai.
- install_python_packages exact versions aur complete dependency closure ke SHA-256 hashes, HTTPS PyPI aur pip hash enforcement require karta hai. Installation flat Intelligent Agent/Tool Manager/ root mein hoti hai; global Python modify nahi hota aur existing compatible versions overwrite nahi hotay.
- record_managed_tool_usage actual managed-tool invocation ka Engineer, task aur evidence record karta hai. Isay har real managed-tool use ke baad call karo.
- cleanup_unused_managed_tools filhal fail-closed hai: trusted active-consumer registry verifier integrated nahi, is liye result BLOCKED hota hai aur kuch delete nahi hota. Caller-supplied lists ya manually authored registry se is gate ko bypass na karo.
- Arbitrary shell, arbitrary script, destructive Git, global software installation aur workspace se bahar access expose nahi kiya gaya.

Tamam runtime state, logs, test data aur generated artifacts Intelligent Agent/ ke andar rahenge. Root AGENTS.md protected hai.

## Verification commands

Repository root se:

~~~powershell
# Execution Engine
python -m unittest discover -s "Intelligent Agent/Execution Engine/Tests" -v


# MCP Server
python -m unittest discover -s "Intelligent Agent/MCP Server/Tests" -v
~~~

Agar listed test directory maujood na ho to usay assume ya recreate na karo; current repository inventory inspect karo. Passing unit tests live IDE connectivity, actual 25-worker dispatch, EXE launch ya GUI behavior ka substitute nahi hain. In ke liye connected host se fresh execution evidence zaroori hai.
