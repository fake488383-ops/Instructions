# QA Testing Engineer — Shared Toolchain

Tool Manager owns installation, updates, storage, registry metadata, and removal. QA Testing Engineer requests tools and uses authorized shared installations; it does not install or delete tools directly.



- Postman desktop application
- Fiddler Everywhere
- OBS Studio
- Chrome or Microsoft Edge with built-in Developer Tools (verify browser availability and that DevTools opens; DevTools is not a separate install)

Appium is optional and is not part of unconditional bootstrap.

## Installation and evidence rules

- Check for compatible existing installations first; do not reinstall or duplicate them.
- Install only through supported installers in the authorized host environment. Do not create accounts, accept paid plans, or bypass licensing on the Owner's behalf.
- Keep QA-owned configuration and records in this directory; do not commit installers, executables, caches, recordings, screenshots containing private data, or generated/binary artifacts to Git.
- Verify each application's actual version and launchability; verify browser Developer Tools can open.
- Record each item as INSTALLED, REUSED, or BLOCKED with version, verification evidence, and exact blocker where applicable.
- An empty project is not a reason to skip bootstrap. An incomplete or unverified baseline must be reported as BLOCKED and prevents overall Ready status.
- The Owner explicitly authorized this named baseline bootstrap; do not expand that authorization to unrelated software, paid licenses, credentials, or unrelated system changes.
- The connected IDE AI Agent/runtime performs host operations and enforces permissions. This directory does not itself grant OS permissions.
