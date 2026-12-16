"""Domain Engineer runtime: capability persistence, permission checks and test discovery."""
import json,os,re,subprocess,sys,tempfile
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
CAPABILITIES_PATH=ROOT/'Identity'/'Capabilities.json'
def load(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def validate_capabilities(doc):
 d=doc['domain_capabilities']; cats=d['starter_capability_categories']
 if doc.get('autonomy')!='FULL_DOMAIN_AUTONOMY' or d.get('mode')!='SELF_DISCOVERING_AND_EXPANDING' or not cats: raise RuntimeError('Invalid autonomy/capability configuration')
 seen=set()
 for x in d['discovered_capabilities']:
  if not isinstance(x,dict) or any(not isinstance(x.get(k),str) or not x[k].strip() for k in ('capability_id','name','category','description','source','status')): raise RuntimeError('Invalid capability record')
  if x['category'] not in cats or x['status'] not in ('UNVERIFIED','VERIFIED') or (x['status']=='VERIFIED' and not x.get('validation_evidence')): raise RuntimeError('Invalid capability status/category/evidence')
  if x['capability_id'] in seen: raise RuntimeError('Duplicate capability id')
  seen.add(x['capability_id'])
 p=d['expansion_policy']
 if any(p.get(k) is not True for k in ('runtime_persistence_required','atomic_write_required','verified_capabilities_reused','duplicate_capabilities_rejected')) or p.get('permission_escalation_allowed') is not False: raise RuntimeError('Unsafe capability expansion policy')
 return d
def authorize_action(a,p):
 if a in p.get('deny',[]) or a not in p.get('allow',[]): raise PermissionError('Action not authorized')
 if a in p.get('approval_required',[]): raise PermissionError('Explicit approval required')
 return True
def get_verified_capabilities(path=None): return [x for x in validate_capabilities(load(path or CAPABILITIES_PATH))['discovered_capabilities'] if x['status']=='VERIFIED']
def register_discovered_capability(r,p,path=None):
 authorize_action('record_discovered_capability',p); target=Path(path or CAPABILITIES_PATH); doc=load(target); d=validate_capabilities(doc)
 for k in ('capability_id','name','category','description','source'):
  if not isinstance(r.get(k),str) or not r[k].strip(): raise ValueError('Missing capability field '+k)
 if not re.fullmatch(r'[a-z0-9][a-z0-9_-]{1,79}',r['capability_id']) or r['category'] not in d['starter_capability_categories']: raise ValueError('Invalid/out-of-domain capability')
 status=r.get('status','UNVERIFIED'); evidence=r.get('validation_evidence',[])
 if status not in ('UNVERIFIED','VERIFIED') or (status=='VERIFIED' and not evidence): raise ValueError('Invalid status/evidence')
 items=d['discovered_capabilities']; old=next((x for x in items if x['capability_id']==r['capability_id']),None)
 if any(x['name'].casefold()==r['name'].casefold() and x['capability_id']!=r['capability_id'] for x in items): raise ValueError('Duplicate capability name')
 if old and old['name'].casefold()!=r['name'].casefold(): raise ValueError('Capability id reassignment denied')
 now=datetime.now(timezone.utc).isoformat(); saved={**r,'status':status,'validation_evidence':evidence,'created_at':old.get('created_at',now) if old else now,'updated_at':now,'version':old.get('version',0)+1 if old else 1}
 if old: items[items.index(old)]=saved
 else: items.append(saved)
 tmp=None
 try:
  with tempfile.NamedTemporaryFile('w',encoding='utf-8',dir=str(target.parent),delete=False) as f: tmp=f.name; json.dump(doc,f,indent=2); f.flush(); os.fsync(f.fileno())
  validate_capabilities(load(tmp)); os.replace(tmp,target); tmp=None
 finally:
  if tmp and os.path.exists(tmp): os.unlink(tmp)
 return saved
def discover_relevant_tests():
 t=(ROOT/'Tests').resolve(); return sorted(p for p in t.rglob('*.py') if p.name.casefold().startswith('test_') and t in p.resolve().parents)
def run_autonomous_tests(policy,timeout=300):
 authorize_action('run_domain_checks',policy); fs=discover_relevant_tests()
 if not fs: return {'status':'NO_TESTS','checks':[],'evidence':[]}
 cmd=[sys.executable,'-m','pytest','-q','-o','python_files=Test_*.py,test_*.py,*_test.py']+[str(p.relative_to(ROOT)) for p in fs]
 try: r=subprocess.run(cmd,cwd=str(ROOT),capture_output=True,text=True,timeout=timeout,check=False)
 except Exception as e: return {'status':'RUNNER_ERROR','checks':cmd,'evidence':[str(e)]}
 return {'status':'PASS' if r.returncode==0 else 'FAIL','checks':cmd,'evidence':[{'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr}]}
