def classify_failure(error):
 transient=isinstance(error,(TimeoutError,ConnectionError))
 return {"category":type(error).__name__,"reason":str(error),"retry_recommended":transient,"requires_review":not transient}
