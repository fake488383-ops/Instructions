# QA Testing Engineer — Tools Directory

Sirf manual testing, UI inspection aur application observation utilities yahan install hongi.

## Required layout

```text
Tools/
  <ToolName>/
    <isolated utility files and environment>
```

Examples: `Tools/screenshot-utility/`, `Tools/accessibility-inspector/`, `Tools/log-viewer/`.

- Har utility apne dedicated subfolder mein rahe.
- Global, system-wide, user-profile-wide ya QA Automation Engineer ke folder mein install mana hai.
- Agar isolated installation support na ho to kahin aur install na karo; BLOCKED report karo.
- Uninstall se pehle active process aur dependency checks lazmi hain.
- Project source, user files, shared runtimes aur Automation QA tools ko touch/delete na karo.

Owner: QA Testing Engineer. Automated test frameworks aur 500-tool inventory QA Automation Engineer ke paas rahenge.
