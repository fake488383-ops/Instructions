"""Automated QA planning owned by QA Automation Engineer."""
def build_assessment_request(task,role,domain):
    if role!="QA Automation Engineer": raise ValueError("Wrong Engineer role")
    return {"role":role,"domain":domain,"task":task,"qa_kind":"AUTOMATED_FINAL_QA","quality_stage":"FINAL_QA",
    "plan":[
    "Inspect repository root, manifests, source changes, build/test configuration, existing suites and CI.",
    "Map changed components to relevant automated tests and select scope independently.",
    "Discover compatible installed tools and versions; reuse existing installations.",
    "Select applicable unit, component, integration, API/contract, browser/UI E2E, regression, static, type, lint, security, performance and coverage checks.",
    "Add meaningful automated tests where needed; never weaken or suppress failing assertions.",
    "Run actual commands through Intelligent Engine's existing Agent Gateway; Kilo Code invokes connected MCP host tools.",
    "Inspect exact commands, working directories, exit codes, counts, output and evidence; configuration/discovery is not execution proof.",
    "Report defects only to Intelligent Engine; after Engine-coordinated repair, rerun failed checks and relevant regression coverage."],
    "tool_policy":"Tool Manager/Tools is a passive shared folder. No default installation; discover/install only task-required tools through authorized existing MCP host operations.",
    "path_policy":"Use checkout-derived repository-relative paths. Keep QA-owned tests and evidence inside this Engineer folder; never generate QA artifacts in repository root.",
    "completion":"PASS only with actual automated execution and inspected evidence; otherwise FAIL, BLOCKED, PARTIAL or justified NO_CHANGE."}
