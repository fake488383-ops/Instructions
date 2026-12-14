def update_status(result,status):
 result.status=status;result.events.append({"type":"STATUS_CHANGED","status":status.value})
