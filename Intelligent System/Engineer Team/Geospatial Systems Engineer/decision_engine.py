"""Domain assessment helper; final applicability is decided after project inspection."""
def assess(task,domain):
 text=(str(task.get("prompt",""))+" "+str(task.get("context",""))).lower()
 terms=[x.lower() for x in domain.replace(","," ").replace("/"," ").split() if len(x)>3]
 return {"domain":domain,"matched_terms":sorted(set(x for x in terms if x in text)),"requires_project_inspection":True}
