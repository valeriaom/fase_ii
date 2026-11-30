import json,logging
from threading import Lock
from datetime import datetime,timezone
from uuid import uuid4
_lock=Lock()
_counts={'requests':0,'errors':0,'latency_ms_sum':0.}
def record(method,path,status,latency_ms):
    if path=='/metrics': return
    with _lock:
        _counts['requests']+=1
        _counts['errors']+=int(status>=400)
        _counts['latency_ms_sum']+=latency_ms
    logging.getLogger('mlops.audit').info(json.dumps({
        'event':'request_complete','request_id':str(uuid4()),
        'timestamp':datetime.now(timezone.utc).isoformat(),'method':method,
        'route':path,'status':status,'duration_ms':round(latency_ms,3),
        'contains_customer_features':False}))
def get_metrics():
    with _lock: result=dict(_counts)
    result['error_rate']=result['errors']/result['requests'] if result['requests'] else 0.
    result['average_latency_ms']=result['latency_ms_sum']/result['requests'] if result['requests'] else 0.
    return result
