"""Evaluate Backend quality using test and defect evidence."""
def evaluate(context):
    tests=context.get("test_results",{})
    defects=context.get("defects",[])
    return {"evaluation":"Quality","status":"REVIEW_REQUIRED" if tests or defects else "INSUFFICIENT_EVIDENCE","test_results":tests,"defects":defects,"evidence":context.get("evidence",[])}