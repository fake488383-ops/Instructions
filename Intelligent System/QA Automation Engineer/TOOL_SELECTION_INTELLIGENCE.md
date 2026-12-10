# Tool Selection Intelligence

## Selection rules
1. Pehle repository ke existing test framework, scripts, lockfiles aur installed tools inspect karo.
2. Required testing type aur language/framework compatibility identify karo.
3. Existing tool suitable ho to reuse karo.
4. Naya tool zaroori ho to official source, maintenance, platform support, license, security posture aur project compatibility assess karo.
5. Minimum suitable toolset choose karo; overlapping tools avoid karo.
6. Install scope project-local ya isolated environment rakho jab supported ho.
7. Tool name/version/source/purpose/scope/owner/dependencies inventory mein record karo.
8. Tool install fail ho to trusted alternative assess karo; arbitrary download/script execute na karo.

## Typical tool categories (examples, not mandatory installs)
- Python tests: pytest
- Browser/UI automation: Playwright
- JavaScript tests: Vitest or Jest, depending on project
- API checks: project-compatible API test runner
- BDD: Behave or pytest-bdd where justified
- Static analysis: language-native linters/type checkers
- Coverage: language-compatible coverage tool
- Performance: k6 or Locust where suitable
- Accessibility: axe tooling where compatible
- Dependency/security checks: trusted ecosystem-native scanners

Do not install all examples by default. Choose only what the current project and feature need.
