# Cloud Testing Machine

Yeh setup GitHub Actions ke hosted Ubuntu runner par Docker image build karke repository ke Intelligent Agent code ko isolated cloud container mein verify karta hai. Is ke liye tumhara Windows laptop ya VS Code ON hona zaroori nahi.

## Cloud verification

- Workflow: `.github/workflows/cloud-testing-machine.yml`
- Manual run: GitHub repository > Actions > Cloud Testing Machine > Run workflow.
- `main` par Intelligent Agent ya Testing Machine changes push hon to workflow automatically bhi chalega.
- Workflow Docker image build karta hai, exactly 25 Engineer folders check karta hai, MCP Server entry file check karta hai aur Python files ki syntax validate karta hai.
- Failure par workflow FAIL hota hai; successful checks par PASS.

## Important limitation

GitHub-hosted runners temporary hote hain. Har run ke baad cloud machine destroy ho jati hai. Yeh persistent always-on server nahi hai aur abhi LLM-backed autonomous Engineer execution, live MCP client handshake, 25/25 assessment orchestration, QA fix/retest loop ya continuous background agent provide nahi karta. In capabilities ko alag se implement aur verify karna baqi hai. Secrets ya paid AI provider credentials abhi required nahi.

## Local Docker (optional)

Local PowerShell scripts sirf Windows par optional testing ke liye hain. Cloud workflow un par depend nahi karta.
