# Intelligent System

Yeh folder Intelligent System framework ki tamam implementation, configuration, documentation, testing, tools, monitoring, recovery aur reports ka exclusive home hai.

## Agent instructions and roadmap

Tamam agent-wide instructions, system overview, Engineering Discipline table, task roadmap, Golden Rules, governance, permissions, readiness workflow, QA gate aur final-report contract yahan maintain hote hain:

- `Agent System/README.md` — authoritative discovery hub aur required reading order.
- `Agent System/AGENT_ROADMAP.md` — system overview, component table, fixed 25-Engineer table, lifecycle aur workflow.
- `Agent System/GOLDEN_RULES.md` — permanent agent behavior aur end-to-end ownership.
- `Agent System/GOVERNANCE.md` — standing authorization, safety boundaries, readiness, development QA, architecture conventions aur report contract.

Repository root ka `AGENTS.md` sirf entry point hai. Agent ko sab se pehle `Agent System/README.md` discover aur read karna hai.

## Strict project file placement

- Intelligent System se related har file aur directory `Intelligent System/` ke andar hi banegi. Is mein source code, configuration, test scripts, test data, test results, reports, logs, screenshots, recordings, temporary files, caches aur generated artifacts shamil hain.
- Project root ko testing ya runtime output ke liye kabhi use na karo. Root mein test script, Python file, report, log, temporary file ya generated artifact create karna mana hai.
- Har Engineer ki domain-specific files, scripts, configurations, tests aur evidence usi Engineer ke apne folder ke andar rahenge: `Intelligent System/Engineer Team/<Engineer Name>/`.
- Shared framework-level testing infrastructure aur cross-Engineer test assets `Intelligent System/Testing/` mein rahenge. QA Automation aur QA Testing ke Engineer-owned assets unke apne Engineer folders mein rahenge.
- Tool Manager ki tamam managed tool files uske shared flat folder `Intelligent System/Tool Manager/Tools/` mein rahengi. Is folder ke andar Engineer, role, domain ya category ke subfolders nahi banenge.
- Kisi script ya test ko file likhne se pehle destination explicitly resolve aur validate karna hoga. Relative path ya current working directory par bharosa karke project root mein output create na karo.
- Test runners ko explicit working directory aur output paths do. Temporary artifacts bhi `Intelligent System/` ke andar designated location mein rakho aur kaam ke baad safe cleanup karo.
- Agar kisi tool ya host adapter ko project root se run karna zaroori ho, tab bhi uske generated outputs ka destination `Intelligent System/` ke andar explicitly set hona chahiye.
- Root-cleanliness check har test/QA cycle ka hissa hoga. Root mein ghair-manzur file mile to usay silently delete na karo; report karo aur owner ke through safe correction karo.

## Ownership

- `AGENTS.md` repository entry point hai; substantive agent/system policies `Agent System/` ke andar hain.
- Shared framework components apne relevant Intelligent System component folders mein rahenge.
- Engineer-specific implementation aur artifacts apne respective Engineer folders mein rahenge.
- Shared tools sirf `Tool Manager/Tools/` mein rahenge.

File placement ke is rule ko tamam 25 Engineers, QA workflows, Tool Manager, scripts aur connected AI Agent par consistently enforce karna lazmi hai.
