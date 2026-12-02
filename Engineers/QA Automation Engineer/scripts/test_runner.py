"""Evidence-producing quality gate for the 35-Engineer framework."""
from __future__ import annotations
import argparse, json, platform, sys, time, unittest
from pathlib import Path
from typing import Any

HERE=Path(__file__).resolve()
ENGINEER_DIR=HERE.parents[1]
ENGINEERS_ROOT=ENGINEER_DIR.parent
REPO_ROOT=ENGINEERS_ROOT.parent
if str(ENGINEERS_ROOT) not in sys.path:
    sys.path.insert(0,str(ENGINEERS_ROOT))
from capability_registry import validate_registry

def discover_framework()->dict[str,Any]:
    roles=sorted(p for p in ENGINEERS_ROOT.iterdir() if p.is_dir() and (p/"ENGINEER.md").is_file())
    missing=[p.name for p in roles if not (p/"ENGINEER.md").is_file()]
    return {"engineer_count":len(roles),"engineers":[p.name for p in roles],"missing_charters":missing,
            "governance_present":(ENGINEERS_ROOT/"ENGINEERING_GOVERNANCE.md").is_file(),"expected_engineer_count":35}

def run_unittest_suite(test_dir:Path)->dict[str,Any]:
    loader=unittest.TestLoader()
    suite=loader.discover(str(test_dir),pattern="test_*.py",top_level_dir=str(test_dir))
    result=unittest.TestResult()
    started=time.time()
    suite.run(result)
    return {"tests_run":result.testsRun,
            "failures":[str(test)+": "+next((line for line in reversed(err.splitlines()) if line.strip()),"failure details unavailable") for test,err in result.failures],
            "errors":[str(test)+": "+next((line for line in reversed(err.splitlines()) if line.strip()),"error details unavailable") for test,err in result.errors],
            "skipped":[str(test)+": "+reason for test,reason in result.skipped],
            "duration_seconds":round(time.time()-started,3),"passed":result.wasSuccessful()}

def run_gate()->dict[str,Any]:
    checks=[]
    inventory=discover_framework()
    checks.append({"name":"35 Engineer folders and charters","passed":inventory["engineer_count"]==35 and not inventory["missing_charters"],"details":inventory})
    checks.append({"name":"shared governance","passed":inventory["governance_present"],"details":{"present":inventory["governance_present"]}})
    profile_result=validate_registry(ENGINEERS_ROOT)
    checks.append({"name":"35 machine-readable capability profiles","passed":profile_result["passed"],"details":profile_result})
    test_result=run_unittest_suite(ENGINEER_DIR/"tests")
    checks.append({"name":"QA Automation unit tests","passed":test_result["passed"] and test_result["tests_run"]>0,"details":test_result})
    return {"schema_version":2,"runner":"35-engineer-framework-quality-gate",
            "timestamp_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
            "python":sys.version,"platform":platform.platform(),"repository":str(REPO_ROOT),
            "checks":checks,"passed":all(c["passed"] for c in checks),
            "summary":{"passed":sum(c["passed"] for c in checks),"total":len(checks)}}

def main()->int:
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",help="Optional JSON report path")
    args=parser.parse_args()
    report=run_gate()
    rendered=json.dumps(report,indent=2)
    print(rendered)
    if args.output:
        out=Path(args.output); out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(rendered+"\n",encoding="utf-8")
    return 0 if report["passed"] else 1

if __name__=="__main__":
    raise SystemExit(main())
