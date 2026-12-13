"""CLI for the fixed 25-role Engineer assessment runner."""
import argparse, json
from .team_runner import run_all_assessments

def main():
    parser=argparse.ArgumentParser(description="Run all 25 domain assessments in fixed order")
    parser.add_argument("--task",required=True)
    parser.add_argument("--file",action="append",default=[])
    args=parser.parse_args()
    print(json.dumps(run_all_assessments(args.task,args.file),indent=2))
    return 0

if __name__=="__main__": raise SystemExit(main())
