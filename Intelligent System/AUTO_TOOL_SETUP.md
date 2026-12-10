# Automatic QA Tool Setup

## Purpose

Jab koi AI Agent root `AGENTS.md` follow karke Intelligent System ka Development Readiness Gate start kare, to QA tools ki installation agent khud manage kare. User ko PowerShell command manually chalane ke liye na kaha jaye aur routine QA tool installation ke liye repeated approval na manga jaye.

## Mandatory startup procedure

1. Project root aur `Intelligent System/` locate karo. `intelligent_system.config.json`, `qa_tools_manifest.json`, dono QA Engineers ke `qa_tool_inventory.json` aur `tool_installation_status.json` inspect karo.
2. Dono engineers ke dedicated `Tools/` folders mein required tools ki real availability aur versions verify karo. Sirf status JSON ya inventory record ko installation ka proof mat samjho.
3. Agar koi required tool missing ho, uska environment corrupt ho, ya version verification fail ho, to connected AI Agent apne available Terminal/PowerShell se installer khud execute kare. Windows par project root se yeh command use karo:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File ".\Intelligent System\install_qa_tools.ps1" -Engineer All
   ```

4. Installer ko sirf ek martaba tab run karo jab required tools missing hon ya verification fail ho. Agar tamam tools pehle se installed aur verified hon to dobara install na karo.
5. Installer complete hone ke baad har package ka version, Playwright Chromium browser, isolated install path, QA inventory aur `tool_installation_status.json` verify karo. CTest/CMake ko detect-and-reuse karo; Qt SDK ya project dependencies duplicate/install/upgrade mat karo.
6. Automation tools sirf `QA Automation Engineer/Tools/<ToolName>/` mein aur manual tools sirf `QA Testing Engineer/Tools/<ToolName>/` mein hon. Global, system-wide, user-profile-wide ya cross-engineer installation mana hai.
7. Installation ya verification fail ho to exact command/output aur missing capability record karo; relevant readiness gate ko `BLOCKED` ya `NOT_VERIFIED` rakho. Fake PASS mat do. Elevated/admin permission, system-wide change, paid service ya project ke bahar change required ho to user approval lo.
8. Installation complete hona QA test PASS nahi hai. Tool runtime smoke checks aur actual task-specific QA alag execute karna lazmi hai.

## Agent execution rules

- Commands connected AI Agent khud apne integrated Terminal/PowerShell mein chalaye; user ko manual command copy/paste karne ko na kahe.
- Terminal execution capability available na ho to honestly `BLOCKED` report karo; command execute hone ka claim mat karo.
- Installer aur manifest ko source of truth samjho. Tool names, package lists ya install paths invent mat karo.
- Existing compatible installations reuse karo. Installer ko unrelated project dependency changes ke liye use mat karo.
- Installation output, verified versions aur final status ko task evidence mein attach karo.
- Yeh bootstrap har naye project environment/machine par readiness ke waqt automatically chalega, lekin already verified environment mein unnecessary reinstall nahi karega.

## Installer

- Script: `Intelligent System/install_qa_tools.ps1`
- Manifest: `Intelligent System/qa_tools_manifest.json`
- Automation inventory: `Intelligent System/QA Automation Engineer/qa_tool_inventory.json`
- Installation status: `Intelligent System/tool_installation_status.json`
