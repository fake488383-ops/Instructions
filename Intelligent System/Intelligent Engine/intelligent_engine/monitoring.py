from datetime import datetime,timezone
def record_event(result,event_type,data=None):
 result.events.append({"timestamp":datetime.now(timezone.utc).isoformat(),"type":event_type,"data":data or {}})
