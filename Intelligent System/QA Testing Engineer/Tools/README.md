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

Owner: QA Testing Engineer. Is engineer ka independent managed-tool inventory 500 packages tak hai. QA Automation Engineer ka apna separate 500-package inventory hai; dono inventories independent rahengi.


## Core baseline
- pywinauto: isolated Python venv for Windows desktop UI controls.
- uiautomation: isolated Python venv for UI Automation tree inspection.
- screenshot-utility: isolated Python venv with Pillow and psutil for screenshots and process/resource observation.

Windows built-in UI Automation is reused; no system-wide utility installation is required. Actual packages are installed by running `install_qa_tools.ps1 -Engineer Manual` from the Intelligent System root.

- For Qt WebEngine desktop UI, use pywinauto/uiautomation for native window and control inspection. Playwright may attach to the embedded page only through an explicitly enabled test-only CDP endpoint; do not enable remote debugging in production builds.


## Inventory registration

After a package is actually installed in its isolated tool folder and its version is verified, register it in `../qa_tool_inventory.json` using `../tool_manager.py`. The registry manager does not install or uninstall packages. Follow `../TOOL_INVENTORY_POLICY.md` and `../TOOL_LIFECYCLE_ENGINE.md`.
