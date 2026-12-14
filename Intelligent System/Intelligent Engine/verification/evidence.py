def validate_execution_result(result,expected_id):
 if not isinstance(result,dict) or result.get("item_id")!=expected_id:raise ValueError("Execution evidence identity mismatch.")
 if str(result.get("status","")).upper() not in {"PASS","COMPLETED"} or not result.get("evidence"):raise ValueError("Execution must pass and include evidence.")
