"""Select existing tools; installation requests always require policy and approval checks."""
def select_tools(task,available_tools):
 words=set(str(task.get("prompt","")).lower().split())
 return [t for t in available_tools if t.get("available") and any(w in t.get("description","").lower() for w in words if len(w)>3)]
def request_install(tool,reason): return {"tool":tool,"reason":reason,"requires_compatibility_review":True,"requires_security_review":True,"requires_approval":True}
