# Automatic QA Tool Bootstrap

## Purpose

Jab koi AI Agent root `AGENTS.md` follow karke Development Readiness Gate start kare, to woh required QA tools khud detect, install aur verify kare. User ko routine installation ke liye PowerShell command manually chalane ko na kaha jaye.

## Required tools (source of truth)

Tool names, packages aur ownership `Core Configuration/qa_tools_manifest.json` mein defined hain:

- **QA Automation Engineer:** pytest, pytest-cov, Playwright + Chromium, Pyright, Ruff.
- **QA Testing Engineer:** pywinauto, uiautomation, Pillow, psutil.
- **Project-native detection only:** CTest + CMake/Qt Test. Existing project Qt/CMake installation reuse karo; SDK ko is bootstrap se install ya duplicate mat karo.

Har tool apne owner ke `Tools/<ToolName>/` folder mein isolated install hona chahiye. Python tools apne dedicated `.venv` mein hon; Pyright local npm prefix mein ho. Global/system-wide installs mana hain.

## Mandatory first-time procedure

1. Project root aur `Intelligent System/` locate karo. `Core Configuration/intelligent_system.config.json`, `Core Configuration/qa_tools_manifest.json` aur dono QA Engineers ke tool folders inspect karo.
2. Connected AI Agent apne integrated Terminal/PowerShell se project root par yeh bootstrap script khud execute kare:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File ".\Intelligent System\Core Configuration\bootstrap_qa_tools.ps1" -Engineer All
   ```

3. Bootstrap manifest ke tamam required packages, isolated environments, Pyright CLI aur Playwright Chromium ko check karta hai. Sab verified hon to installation skip hoti hai. Koi required tool missing ho to yeh existing `install_qa_tools.ps1` ko automatically invoke karta hai.
4. Installer complete hone ke baad bootstrap output, package versions, install paths aur `tool_installation_status.json` verify karo. Installation success ko QA test PASS na samjho; runtime smoke tests aur task-specific QA alag hain.
5. CTest/CMake/Qt Test ko detect-and-reuse karo. Qt SDK, project dependencies ya unrelated development tools ko is QA bootstrap se install/upgrade mat karo.
6. Tool installation ya verification fail ho to exact output record karo aur readiness ko `BLOCKED` ya `NOT_VERIFIED` rakho. Fake PASS mat do. Admin elevation, paid service ya project ke bahar system-wide change required ho to user approval lo.

## Agent execution rules

- Command AI Agent khud apne Terminal/PowerShell mein execute kare; user ko copy/paste karne ko na kahe.
- Terminal execution unavailable ho to `BLOCKED` report karo; execution ka jhoota claim mat karo.
- First-time bootstrap har naye project environment/machine par readiness gate ke waqt chalega.
- Already installed aur verified tools dobara install nahi honge.
- Development ke additional tools alag category hain: unhein sirf project ki actual requirements ke mutabiq discover/install karo.

## Files

- Bootstrap: `Intelligent System/Core Configuration/bootstrap_qa_tools.ps1`
- Installer: `Intelligent System/Core Configuration/install_qa_tools.ps1`
- Manifest: `Intelligent System/Core Configuration/qa_tools_manifest.json`
- Status: `Intelligent System/tool_installation_status.json`
