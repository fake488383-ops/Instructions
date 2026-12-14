def validate_execution_result(result,expected_id):
 if not isinstance(result,dict) or result.get("item_id")!=expected_id:raise ValueError("Execution result identity mismatch.")
 if str(result.get("status","")).upper() not in {"PASS","COMPLETED"}:raise ValueError("Execution item did not complete.")
 if not result.get("evidence"):raise ValueError("Execution evidence is required.")
