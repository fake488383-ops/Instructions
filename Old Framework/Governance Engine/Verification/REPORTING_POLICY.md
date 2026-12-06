# Reporting and Project Health Policy

## Task Final Report
- Har completed task ka report task ke size aur risk ke mutabiq banao; small changes ke liye concise report aur substantial tasks ke liye complete report.
- Report mein sirf actual activity, verified results aur evidence include karo. Report ke ilawa extra commentary na do.
- Active agent ka supported native table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML na likho. Cline ASCII table use kare. Doosre agents apna supported native Markdown/table renderer use kar sakte hain.
- Report sections: BEFORE / AFTER, ENGINEER SUMMARY, EXECUTION SUMMARY, TESTING SUMMARY, PROBLEM AND SOLUTION, SUGGESTION SUMMARY.
- BEFORE / AFTER mein sirf affected features hon; missing feature ke liye `Missing` likho.
- ENGINEER SUMMARY mein Engineers ko 3 horizontal columns mein left-to-right arrange karo; har cell mein exact Engineer title aur uski short verified contribution ho.
- EXECUTION SUMMARY mein sirf actual Debug/Release ya relevant application EXE launches hon. Matrix mein measured startup/runtime aur CPU/RAM/GPU/FPS/latency metrics with units hon. Build steps ko EXE launch na samjho.
- TESTING SUMMARY mein test type, short feature title, measured result/check, actual test count aur PASS/FAIL ho. Sirf waqai chalaye gaye tests shamil karo.
- PROBLEM AND SOLUTION mein har actual problem ko uske matching fix ke saath show karo. Unresolved issues ko clearly mark karo. Agar koi issue nahi mila to `No Problems Encountered` likho.
- SUGGESTION SUMMARY sirf meaningful, evidence-based future improvements ke liye ho. Fixed suggestion count ya Apply All zaroori nahi; user approval ke baghair suggestions implement na karo.

### Suggested GFM layout
| BEFORE | AFTER |
|---|---|
| [Existing feature / Missing] | [Added or updated feature] |

| ENGINEER 1 | ENGINEER 2 | ENGINEER 3 |
|---|---|---|
| [Engineer title] — [Short verified contribution] | [Engineer title] — [Short verified contribution] | [Engineer title] — [Short verified contribution] |

| EXECUTION | MATRIX | STATUS |
|---|---|---|
| [Actual EXE launch] | [Measured time/performance] | [PASS/FAIL] |

| TESTING TYPE | TESTING FEATURE | MATRIX | TEST | STATUS |
|---|---|---|---:|---|
| [Actual test] | [Feature] | [Result + unit] | [Actual count] | [PASS/FAIL] |

| PROBLEM | SOLUTION |
|---|---|
| [Observed problem] | [Verified fix] |

| SUGGESTION |
|---|
| [Evidence-based future improvement, if any] |

## Project Health Report
- Full project health audit sirf user request, configured schedule, ya relevant failure/risk par run karo; har ordinary task par nahi.
- Audit read-only hota hai. Har finding ko evidence se verify karo, unique sequential ID do, duplicates merge karo, aur clean areas omit karo.
- Finding columns: ID, OBSERVED STATE, TARGET STATE, STATUS.
- OBSERVED STATE mein actual FINDING TITLE aur short ISSUE DESCRIPTION ho. TARGET STATE mein IMPROVEMENT TITLE aur short IMPROVEMENT DESCRIPTION ho. Descriptions simple Roman Urdu mein likho.
- Status evidence ke mutabiq BUG, FIX REQUIRED, MISSING, IMPROVEMENT, USELESS, RISK, PASS ya NOT VERIFIED ho sakta hai. Recommendation ko implemented na show karo.
- User sirf selected finding IDs approve kare to un par changes apply karo; har applied change verify karo.
- Engineer selection: `0` se 1–35 tak canonical Engineers list karo; selected number + Enter se us discipline ka scoped audit. `00` + Enter se all 35 Engineers ka full-team audit. Full-team audit mein har Engineer ka separate real runtime session aur role-specific evidence required hai.
- Uninspected ya blocked scope ko clearly disclose karo; findings fabricate na karo.

| ID | OBSERVED STATE | TARGET STATE | STATUS |
|---|---|---|---|
| [ID] | **FINDING TITLE** — [Issue description] | **IMPROVEMENT TITLE** — [Improvement description] | [Evidence-backed status] |

## Completion-only delivery
- Keep progress, intermediate diagnostics, retry history and partial test summaries inside the existing Governance operational state/logs; do not render them as user-facing Task Final Reports.
- Generate exactly one final Task Final Report only after every applicable acceptance criterion, required Engineer completion/output, self-check, QA result, defect retest and independent Governance evidence gate passes.
- If work is incomplete because of a genuine external blocker, do not label a partial status as a final report and do not claim success. Give the user only a concise blocker and the minimum action needed; preserve the checkpoint and resume the same task when unblocked.
- A retry limit, timeout, dispatch acceptance, build success or self-reported PASS is not completion evidence.
- The final report must be generated in the active Agent's own interface and must reconcile all actual evidence. Do not create a report file unless an existing Governance workflow explicitly requires one.

