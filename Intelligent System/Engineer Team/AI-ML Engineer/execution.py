"""Permission-gated handoff to the existing IDE AI Agent; no local agent is fabricated."""
def execute(task, policy, capabilities, adapter, approval_provider=None):
 if adapter is None or not callable(getattr(adapter,"execute",None)): raise RuntimeError("IDE AI Agent adapter not connected; nothing executed")
 for action in task.get("requested_actions",[]):
  if action in policy["denied"]: raise PermissionError("Denied action: "+action)
  if action in policy["approval_required"] and (approval_provider is None or not approval_provider(action,task)): raise PermissionError("Approval required: "+action)
 payload={"task":task,"role":policy["role"],"domain":policy["domain"],"capabilities":capabilities,"permissions":policy}
 result=adapter.execute(payload)
 if not isinstance(result,dict): raise TypeError("Agent adapter must return an evidence dictionary")
 return result
