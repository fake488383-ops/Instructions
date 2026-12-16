"""Manual application QA planning owned by QA Testing Engineer."""
def build_assessment_request(task,role,domain):
    if role!="QA Testing Engineer": raise ValueError("Wrong Engineer role")
    return {"role":role,"domain":domain,"task":task,"qa_kind":"MANUAL_FINAL_QA","quality_stage":"FINAL_QA",
    "plan":[
    "Inspect repository structure, manifests, build configuration, changed features, target platforms and run instructions.",
    "Determine whether a runnable application is affected; identify its build target from actual project configuration.",
    "Find the newest relevant artifact from build output and metadata; never guess a path or select a stale executable.",
    "If a fresh artifact is missing, report the build requirement to Intelligent Engine for coordination with the owning Engineer.",
    "Launch the current artifact through the existing Agent Gateway and Kilo Code host capabilities; record repository-relative path, build identity, launch method and process result.",
    "Exercise real user workflows using UI, browser, keyboard, mouse, accessibility or desktop capabilities actually exposed by the host.",
    "Inspect navigation, controls, inputs, validation, persistence, errors, responsiveness, compatibility, crashes, hangs and freezes.",
    "Record reproducible steps, expected/actual results and evidence; report defects only to Intelligent Engine.",
    "After Engine-coordinated repair, repeat affected workflows and relevant regression scenarios."],
    "tool_policy":"Tool Manager/Tools is a passive shared folder. No default installation; use existing host/browser tools and install only task-required tools through authorized MCP host operations.",
    "desktop_limitation":"If GUI access is unavailable, report BLOCKED and list unperformed checks; never claim a launch or visual inspection without evidence.",
    "path_policy":"Use checkout-derived repository-relative paths. Keep QA-owned tests and evidence inside this Engineer folder; never generate QA artifacts in repository root.",
    "completion":"PASS only after actual launch and applicable real-user workflows pass; otherwise FAIL, BLOCKED, PARTIAL or justified NOT_APPLICABLE."}
