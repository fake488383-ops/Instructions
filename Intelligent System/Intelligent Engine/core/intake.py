def normalize_task(r):return {"task_id":r.task_id,"prompt":r.prompt.strip(),"workspace":r.workspace,"constraints":list(r.constraints),"acceptance_criteria":list(r.acceptance_criteria)}
