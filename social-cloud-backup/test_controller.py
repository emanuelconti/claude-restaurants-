"""Exercise the actual publish/reconcile function without a network or credentials."""
import ast,datetime as dt,types,unittest
from pathlib import Path
from policy import *
from content_review import EditorialReviewRequired

class RecoveryControllerTests(unittest.TestCase):
 def fixture(self,channel,already=0,at=None):
  source=(Path(__file__).parent/'controller.py').read_text()
  fn=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='process_channel')
  now=at or dt.datetime(2026,11,3,14,30,tzinfo=SINGAPORE)
  day=now.astimezone(SINGAPORE).date().isoformat()
  class Clock:
   @staticmethod
   def now(zone):return now.astimezone(zone)
  posts=[dict(title=f'Other {n}',stamp=now.isoformat()) for n in range(already)]
  items=[dict(id=f'gms-{n}',brand='gms',date=day,slot=n+1,title=f'Topic {n}',folder=f'queue/gms/{day}/carousel-{n+1}') for n in range(8)]
  def run(brand,script,*args):
   slot=int(args[args.index('--slot')+1]);item=items[slot-1]
   posts.append(dict(title=item['title'],stamp=now.isoformat()))
   return 0,'published: https://example.com/'+item['id']
  ns=dict(EditorialReviewRequired=EditorialReviewRequired,editorial_hold_issues=lambda root,items:[],gms_review_issues=lambda root,items:[],CARDS_ENABLED=False,receipt_stamps=lambda tag:[],facebook_format=lambda item,state:'editorial',reel_folder=lambda item:Path('/reviewed'),made_with_ai=lambda folder:False,dt=types.SimpleNamespace(datetime=Clock,timezone=dt.timezone),local_now=local_now,count_today=count_today,count_known_posts=count_known_posts,seen=seen,next_item=next_item,gap_ok=gap_ok,target=target,slots_due=slots_due,daily_cap=daily_cap,QUEUE_DAYS=QUEUE_DAYS,STOP_SIGNALS=STOP_SIGNALS,lane=lane,lane_posts=lane_posts,strangers_line=strangers_line,strangers_sent=strangers_sent,strangers_due=strangers_due,strangers_rest=strangers_rest,STRANGERS_REFUSED=STRANGERS_REFUSED,
   history=lambda b,c:list(posts),manifest=items,state={},save=lambda:None,errors=[],sys=types.SimpleNamespace(argv=['controller.py','--recover-gms']),recover_today=True,
   verify=lambda item:None,R=Path('/reviewed'),subprocess=types.SimpleNamespace(check_output=lambda *a,**kw:'reviewedcommit'),os=types.SimpleNamespace(environ={}),brands={'gms':('TOKEN_NAME','goodmessage_studio')},run=run)
  exec(compile(ast.Module(body=[fn],type_ignores=[]),'controller.py','exec'),ns)
  return ns,posts
 def test_platform_restriction_stops_following_runs_before_any_api_call(self):
  ns,posts=self.fixture('ig');calls=[]
  def blocked(b,c):
   calls.append((b,c));raise RuntimeError('Meta says temporarily restricted')
  ns['history']=blocked
  self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertIn('platform_block:gms:ig',ns['state'])
  self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertEqual(calls,[('gms','ig')])
  self.assertEqual(len(ns['errors']),1)
 def test_editorial_hold_stops_european_publication_before_api_without_receipt_changes(self):
  for brand in ('sp','sin'):
   ns,posts=self.fixture('ig',at=dt.datetime(2026,12,11,12,17,tzinfo=SINGAPORE))
   ns['sys'].argv=['controller.py'];ns['recover_today']=False
   for item in ns['manifest']:item['brand']=brand
   ns['state']={'older:ig':'confirmed remotely: existing post'}
   ns['editorial_hold_issues']=lambda root,items:['Owner usage limit changed the editorial brief; review required']
   calls=[];ns['history']=lambda *args:calls.append(args) or []
   self.assertFalse(ns['process_channel'](brand,'ig'))
   self.assertEqual(calls,[])
   self.assertEqual(ns['state'],{'older:ig':'confirmed remotely: existing post'})
   self.assertIn('Editorial review hold',ns['errors'][0])
 def test_editorial_hold_still_allows_explicit_read_only_account_check(self):
  ns,posts=self.fixture('ig',at=dt.datetime(2026,12,11,12,17,tzinfo=SINGAPORE))
  ns['sys'].argv=['controller.py','--check'];ns['recover_today']=False
  ns['editorial_hold_issues']=lambda root,items:['Owner changed the editorial brief']
  calls=[];ns['history']=lambda *args:calls.append(args) or []
  self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertEqual(calls,[('gms','ig')])
  self.assertEqual(ns['state'],{})
  self.assertEqual(ns['errors'],[])
 def test_standing_publication_continues_after_old_temporary_expiry(self):
  ns,posts=self.fixture('ig',at=dt.datetime(2026,11,7,12,41,tzinfo=SINGAPORE))
  ns['recover_today']=False;ns['sys'].argv=['controller.py']
  self.assertTrue(ns['process_channel']('gms','ig'))
  self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertEqual(len(posts),1)
  self.assertEqual(ns['errors'],[])
 def test_explicit_recovery_fills_only_missing_posts_up_to_eight(self):
  ns,posts=self.fixture('ig',2)
  for _ in range(8):
   if not ns['process_channel']('gms','ig'):break
  self.assertEqual(len(posts),8)
  self.assertEqual(len(ns['state']),6)
  self.assertEqual(ns['errors'],[])
 def test_facebook_does_not_bypass_existing_gap_in_recovery(self):
  ns,posts=self.fixture('facebook',1)
  self.assertFalse(ns['process_channel']('gms','facebook'))
  self.assertEqual(len(posts),1)
  self.assertEqual(ns['state'],{})

 def test_delayed_remote_history_cannot_cause_extra_uploads(self):
  ns,posts=self.fixture('ig',2)
  original=list(posts)
  ns['history']=lambda b,c:list(original)
  for _ in range(8):
   if not ns['process_channel']('gms','ig'):break
  self.assertEqual(len(posts),8)
  self.assertEqual(len(ns['state']),6)

 def test_two_post_schedule_admits_threads_and_pinterest_without_exceeding_caps(self):
  for channel,cap in [('ig',3),('pinterest',2),('threads',1)]:   # GMS: 3 a day (owner, 4 December)
   ns,posts=self.fixture(channel,at=dt.datetime(2026,12,4,20,17,tzinfo=SINGAPORE))
   ns['PINTEREST_READY']=True
   ns['recover_today']=False;ns['sys'].argv=['controller.py']
   for _ in range(4):ns['process_channel']('gms',channel)
   self.assertEqual(len(posts),cap,channel)
   self.assertEqual(ns['errors'],[],channel)

 def test_compact_day_does_not_repeat_its_only_pinterest_carousel(self):
  ns,posts=self.fixture('pinterest',at=dt.datetime(2026,12,4,20,17,tzinfo=SINGAPORE))
  ns.update(PINTEREST_READY=True,recover_today=False,daily_inventory_complete=daily_inventory_complete)
  ns['sys'].argv=['controller.py']
  ns['manifest']=ns['manifest'][:2]
  ns['manifest'][0]['kind']='reel'
  for _ in range(4):ns['process_channel']('gms','pinterest')
  self.assertEqual(len(posts),1)
  self.assertEqual(ns['errors'],[])

 def test_excluded_current_day_stops_before_api_without_platform_block(self):
  ns,posts=self.fixture('ig',at=dt.datetime(2026,12,7,12,17,tzinfo=SINGAPORE))
  ns['recover_today']=False;ns['sys'].argv=['controller.py']
  ns['gms_review_issues']=lambda root,items:['excluded Reel photo']
  calls=[];ns['history']=lambda *args:calls.append(args) or []
  self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertEqual(calls,[])
  self.assertEqual(ns['state'],{})
  self.assertIn('Editorial review hold',ns['errors'][0])

 def test_future_review_hold_does_not_stop_current_day(self):
  ns,posts=self.fixture('ig',at=dt.datetime(2026,12,5,12,17,tzinfo=SINGAPORE))
  ns['recover_today']=False;ns['sys'].argv=['controller.py']
  ns['manifest'].append(dict(id='future',brand='gms',date='2026-12-07',slot=1,title='Future topic',folder='queue/gms/2026-12-07/carousel-1'))
  ns['gms_review_issues']=lambda root,items:['future issue'] if any(x['date']=='2026-12-07' for x in items) else []
  self.assertTrue(ns['process_channel']('gms','ig'))
  self.assertEqual(len(posts),1)
  self.assertEqual(ns['errors'],[])

if __name__=='__main__':unittest.main()
