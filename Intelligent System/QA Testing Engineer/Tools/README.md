# QA Testing Engineer — Tools

Yeh folder sirf QA Testing Engineer ke apne testing tools ke liye hai.

## Installation rules

- Har tool apne separate folder mein install ho: `Tools/<ToolName>/`.
- Har tool ka environment isolated ho.
- Sirf actual task need par tool discover aur install karo; koi fixed mandatory tool list nahi.
- Compatible existing tools ko pehle reuse karo.
- Trusted source, compatibility, security, license/cost aur isolation verify karo.
- Global, system-wide, user-profile, project-dependency ya kisi doosre engineer ke folder mein install mat karo.
- Actual installation aur version verify hone ke baad hi `../qa_tool_inventory.json` mein register karo.
- Inventory registration ke liye `../tool_manager.py` use karo. Yeh manager install/uninstall nahi karta.
- Sirf apne verified tools ko safe ownership, active-process aur dependency checks ke baad update/retire karo.
- User tools, project dependencies, shared runtimes aur QA Automation Engineer ke tools protected hain.
- Admin access, paid services, secrets, destructive cleanup ya folder se bahar changes ke liye approval lo.

Maximum 500 distinct managed packages ki hard ceiling hai, target nahi. QA Automation Engineer ki inventory aur limit alag hain.

Complete decision-making, tool selection aur lifecycle guidance ke liye parent folder ki `ENGINEER.md` dekho.
