"""Public-result snapshots every four hours (owner, 22 December 2026) and a single changing queue-health alert."""
import base64,datetime as dt,json,os,subprocess,sys,urllib.request
from collections import defaultdict
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo
from policy import timezone_for,daily_inventory_complete
from content_review import gms_review_issues,editorial_hold_issues
R=Path(__file__).resolve().parent
REFRESH_HOURS=4
def snapshot_due(old,market_date,now,schema):
 """A new market day, an old format, or four hours since the last numbers (owner, 22 December: optimise every 3-4 hours)."""
 if old.get('market_date')!=market_date or old.get('schema_version')!=schema or not old.get('taken_at'):return True
 return (now-dt.datetime.fromisoformat(old['taken_at'])).total_seconds()>=REFRESH_HOURS*3600-300
now=dt.datetime.now(dt.timezone.utc)
repo='emanuelconti/claude-restaurants-'
config=json.loads(os.environ['SOCIAL_BACKUP_ENV'])
config.update({k:os.environ[k] for k in ('PINTEREST_APP_ID_GMS','PINTEREST_APP_SECRET_GMS','PINTEREST_REFRESH_TOKEN_GMS','PINTEREST_BOARD_GMS','YOUTUBE_REFRESH_TOKEN_GMS','YOUTUBE_CLIENT_ID_GMS','YOUTUBE_CLIENT_SECRET_GMS') if os.environ.get(k)})
for v in config.values():
 if len(str(v))>15 and os.environ.get('GITHUB_ACTIONS'):print('::add-mask::'+str(v))
# Owner, 5 December 2026: Threads GMS and Pinterest renew themselves, no new secret (token_store.py).
try:
 import token_store
 for _l in token_store.renew(config,R/'tokens.enc.json'):print(_l,flush=True)
except Exception as _e:print('token store skipped:',type(_e).__name__,flush=True)
(R/'private').mkdir(exist_ok=True)
p=R/'private/environment.json';p.write_text(json.dumps(config));p.chmod(0o600)
manifest=json.loads((R/'queue.json').read_text())
state_path=R/'state.json'
platform_state=json.loads(state_path.read_text()) if state_path.exists() else {}
(R/'performance').mkdir(exist_ok=True)
# Explicit check only; scheduled publishers never repeatedly probe denied grants.
event_path=os.environ.get('GITHUB_EVENT_PATH')
event=json.loads(Path(event_path).read_text()) if event_path else {}
diagnostic=R/'performance'/'sp-access-diagnostic.json'
sp_paused=any(k.startswith('platform_block:sp:') and v for k,v in platform_state.items())
if event.get('inputs',{}).get('mode')=='check' and event.get('inputs',{}).get('brand')=='sp' and not diagnostic.exists() and not sp_paused:
 result=subprocess.run([sys.executable,str(R/'run.py'),'sp','insights_access_check.py'],capture_output=True,text=True)
 if result.returncode==0:
  try:diagnostic.write_text(json.dumps(json.loads(result.stdout),indent=2)+'\n')
  except ValueError:print('Insights diagnosis returned no usable result.')
 else:print('Insights diagnosis unavailable; publishing unchanged.')
health={'day_utc':now.date().isoformat(),'brands':{}}
for brand,variable,handle in [('sp','INSTAGRAM_ACCESS_TOKEN','socialperks.es'),('sin','INSTAGRAM_TOKEN_SINCRONIA','sincronia.live'),('gms','INSTAGRAM_TOKEN_SOWLD','goodmessage_studio')]:
 zone=timezone_for(brand);day=now.astimezone(zone).date();key=day.isoformat()
 path=R/'performance'/f'{brand}.json'
 old=json.loads(path.read_text()) if path.exists() else {}
 paused=any(k.startswith('platform_block:'+brand+':') and v for k,v in platform_state.items())
 if paused:print(f'Public metrics for {brand} retained while a platform restriction requires verification; no extra API probes.')
 if not paused and snapshot_due(old,key,now,5 if brand=='sp' else 3):
  result=subprocess.run([sys.executable,str(R/'run.py'),brand,'performance_snapshot.py',brand,variable,handle,str(zone)],capture_output=True,text=True)
  if result.returncode:
   print(f'Public results unavailable for {brand}; publication remains independent.')
  else:
   try:
    snapshot=json.loads(result.stdout);snapshot['market_date']=key;snapshot['taken_at']=now.isoformat(timespec='seconds')
    groups=defaultdict(list)
    for post in snapshot['posts']:
     age=(now-dt.datetime.fromisoformat(post['stamp'])).total_seconds()/3600
     if 24<=age<=168 and post['likes'] is not None and post['comments'] is not None:groups[post['local_hour']].append(post['likes']+post['comments'])
    snapshot['mature_hour_summary']=[{'local_hour':h,'posts':len(xs),'median_public_interactions':median(xs)} for h,xs in sorted(groups.items())]
    view_groups=defaultdict(list)
    for post in snapshot['posts']:
     age=(now-dt.datetime.fromisoformat(post['stamp'])).total_seconds()/3600
     if 24<=age<=168 and post.get('views') is not None:
      view_groups[(post.get('format','unknown'),'24-72h' if age<72 else '72h-7d')].append(post)
    snapshot['view_cohorts']=[{'format':fmt,'age':age,'posts':len(xs),'median_views':median(p['views'] for p in xs),'status':'insufficient comparable samples' if len(xs)<10 else 'review content and qualified inquiries before scaling'} for (fmt,age),xs in sorted(view_groups.items())]
    snapshot['timing_status']='insufficient comparable samples' if sum(len(v) for v in groups.values())<30 else 'editor review required before changing schedule'
    path.write_text(json.dumps(snapshot,indent=2)+'\n')
    lines=[f'# {brand}: daily measured results',f'Market date: {key}. Timezone: {zone}.',snapshot['limits'],f"Observed posts: {len(snapshot['posts'])}.",f"Timing: {snapshot['timing_status']}."]
    for row in snapshot['mature_hour_summary']:lines.append(f"Hour {row['local_hour']:02d}:00: n={row['posts']}, median public likes+comments={row['median_public_interactions']} (posts 24h to 7d old).")
    if snapshot.get('insights_error'):lines.append('Instagram insights unavailable: '+snapshot['insights_error'])
    for cohort in snapshot['view_cohorts']:lines.append(f"{cohort['format']} {cohort['age']}: n={cohort['posts']}, median views={cohort['median_views']}; {cohort['status']}.")
    lines.append('Instagram views, reach, saves and shares remain null when unavailable. Do not compare Reel views with static-post views or treat missing permission as zero performance.')
    for channel,entry in snapshot.get('channels',{}).items():lines.append(f"{channel}: {entry['availability']}; observed posts={len(entry.get('posts',[]))}. Per-post public counters are in the JSON snapshot; missing counters are not zero.")
    lines.append('Primary editor adapts future reviewed themes, captions and local windows from this evidence. Do not infer purchase conversion, causality or demographic targeting from these counters.')
    (R/'performance'/f'{brand}.md').write_text('\n'.join(lines)+'\n')
   except (ValueError,KeyError):print(f'Invalid public-result response for {brand}; retained previous snapshot.')
 coverage=[]
 for offset in range(7):
  date=(day+dt.timedelta(days=offset)).isoformat()
  items=[x for x in manifest if x['brand']==brand and x['date']==date]
  review=gms_review_issues(R,items)+editorial_hold_issues(R,items)
  coverage.append({'date':date,'queued_items':len(items),'approved_items':0 if review else len(items),
                   'complete':daily_inventory_complete(items,date) and not review,'review_required':review})
 contiguous=0
 for d in coverage:
  if not d['complete']:break
  contiguous+=1
 health['brands'][brand]={'timezone':str(zone),'market_date':key,'days_covered_including_today':contiguous,'coverage':coverage,'paused_channels':[k.split(':',2)[2] for k,v in platform_state.items() if k.startswith('platform_block:'+brand+':') and v]}
(R/'health.json').write_text(json.dumps(health,indent=2)+'\n')
needs=[f"{b}: {v['days_covered_including_today']} reviewed days including today ({v['timezone']})." for b,v in health['brands'].items() if v['days_covered_including_today']<3]
def api(method,path,body=None):
 token=os.environ.get('GH_TOKEN')
 if not token:return None
 data=json.dumps(body).encode() if body is not None else None
 req=urllib.request.Request('https://api.github.com/repos/'+repo+'/'+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=30) as response:return json.load(response)
# Owner, 22 December 2026: GitHub answering 503 here turned a run red after its post was already out. The reminder
# issue is only a reminder: a network error is a warning and the next run, 45 minutes later, writes it.
if os.environ.get('GH_TOKEN'):
 try:
  title='Social publisher: reviewed queue needs attention'
  issues=api('GET','issues?state=open&per_page=100') or []
  existing=next((i for i in issues if i['title']==title and 'pull_request' not in i),None)
  if needs:
   body='Primary/backup editors must replenish the reviewed queue. Publishing never invents or repeats missing content.\n\n'+'\n'.join(needs)+'\n\nSee SOCIAL_CLOUD_RUNBOOK.md and social-cloud-backup/health.json on codex/social-cloud-backup. No secrets are included.'
   if not existing:api('POST','issues',{'title':title,'body':body})
   elif existing.get('body')!=body:api('PATCH',f"issues/{existing['number']}",{'body':body})
  elif existing:api('PATCH',f"issues/{existing['number']}",{'state':'closed'})
 try:
  import optimise
  optimise.main(R,now)
 except Exception as error:print('Optimiser skipped:',type(error).__name__,'(publishing unaffected)')
 except OSError as e:print('::warning::queue reminder not updated this time ('+type(e).__name__+'); the next run retries.')
print('Market result snapshots and independent queue-coverage checks completed.')
