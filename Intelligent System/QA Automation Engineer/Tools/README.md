# QA Automation Engineer — Tools Directory

Sirf QA Automation Engineer ke automated testing tools yahan install honge.

## Required layout

```text
Tools/
  <ToolName>/
    <isolated tool files and environment>
```

Examples: `Tools/pytest/`, `Tools/playwright/`, `Tools/pyright/`, `Tools/lighthouse/`.

- Python tools: tool-specific virtual environment inside its own folder.
- Node tools: local package prefix/environment inside its own folder.
- Portable binaries: same dedicated tool folder.
- Global, system-wide, user-profile-wide ya doosre engineer ke folder mein install mana hai.
- Project application dependencies/lockfiles mein tools mix na karo.
- Agar isolated installation support na ho to kahin aur install na karo; BLOCKED report karo.
- Inventory mein exact path, version, package manager, source aur verification evidence record karo.
- Cleanup se pehle active process, dependency aur evidence checks lazmi hain.

Owner: QA Automation Engineer. 500-tool limit hard ceiling hai, target nahi.
