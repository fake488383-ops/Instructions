# Automatic QA Tool Bootstrap

## Purpose

Jab koi AI Agent root `AGENTS.md` follow karke Development Readiness Gate start kare, to woh required QA tools khud detect, install aur verify kare. User ko routine installation ke liye PowerShell command manually chalane ko na kaha jaye.

## Required tools (source of truth)

Tool packages aur ownership `Core Configuration/qa_tools_manifest.json` mein available catalog ke taur par defined hain. Catalog mandatory install checklist nahi hai. Connected AI Agent ko project technologies, existing test infrastructure, host support aur first-run readiness requirements dekh kar required baseline select karna hai; optional tools ko sirf tab install karna hai jab actual QA capability ke liye zaroori hon:

- **QA Automation Engineer:** pytest, pytest-cov, Playwright + Chromium, Pyright, Ruff.
- **QA Testing Engineer:** pywinauto, uiautomation, Pillow, psutil.
- **Project-native detection only:** CTest + CMake/Qt Test. Existing project Qt/CMake installation reuse karo; SDK ko is bootstrap se install ya duplicate mat karo.

Har selected tool apne owner ke `Tools/<ToolName>/` folder mein isolated install hona chahiye. Python tools apne dedicated `.venv` mein hon; Pyright local npm prefix mein ho. Global/system-wide installs mana hain. Existing verified tool ko reuse karo; catalog ke tamam tools ko bina need install mat karo.

## Mandatory first-time procedure

1. Project root aur `Intelligent System/` locate karo. `Core Configuration/intelligent_system.config.json`, `Core Configuration/qa_tools_manifest.json` aur dono QA Engineers ke tool folders inspect karo.
2. Connected AI Agent project aur dono QA roles ki required baseline capabilities determine kare. Existing verified tools reuse kare aur sirf selected/missing tools install kare. Bootstrap/installer explicit `-Tool` selection require karte hain aur sirf selected tools ko check/install karte hain. `-Engineer` owning role(s) ko scope karta hai; `-Tool` exact manifest tool names select karta hai. Empty tool selection par blanket installation reject hoti hai.

   Agent selected tools ko explicit `-Tool` arguments ke saath bootstrap kare. Misal ke taur par, agar sirf `pytest` aur `pywinauto` required hon to sirf yehi tools select hon; poora catalog install na ho.

3. Selected tool ke isolated environment, package versions, CLI/browser (jahan applicable ho) aur real invocation verify karo. Sirf selected aur genuinely required missing tool install ho. Optional tools aur unrelated development dependencies ko first-run par blanket install na karo.
4. Installer complete hone ke baad bootstrap output, package versions, install paths aur `tool_installation_status.json` verify karo. Installation success ko QA test PASS na samjho; runtime smoke tests aur task-specific QA alag hain.
5. CTest/CMake/Qt Test ko detect-and-reuse karo. Qt SDK, project dependencies ya unrelated development tools ko is QA bootstrap se install/upgrade mat karo.
6. Tool installation ya verification fail ho to exact output record karo aur readiness ko `BLOCKED` ya `NOT_VERIFIED` rakho. Fake PASS mat do. Admin elevation, paid service ya project ke bahar system-wide change required ho to user approval lo.

## Agent execution rules

- Command AI Agent khud apne Terminal/PowerShell mein execute kare; user ko copy/paste karne ko na kahe.
- Terminal execution unavailable ho to `BLOCKED` report karo; execution ka jhoota claim mat karo.
- First-time readiness har naye project environment/machine par capabilities assess karegi aur required baseline bootstrap karegi; task-specific tools baad mein actual need par add honge.
- Already installed aur verified tools dobara install nahi honge.
- Development ke additional tools alag category hain: unhein sirf project ki actual requirements ke mutabiq discover/install karo.

## Files

- Bootstrap: `Intelligent System/Core Configuration/bootstrap_qa_tools.ps1`
- Installer: `Intelligent System/Core Configuration/install_qa_tools.ps1`
- Manifest: `Intelligent System/Core Configuration/qa_tools_manifest.json`
- Status: `Intelligent System/tool_installation_status.json`
