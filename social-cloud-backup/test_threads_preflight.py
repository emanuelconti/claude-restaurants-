"""A local timing refusal is provably pre-upload; API failures remain held."""
import contextlib, datetime as dt, io, json, os, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import test_controller as C
from policy import SINGAPORE
sys.path.insert(0,str(Path(__file__).parent/'publishers/gms'))
import threads_publish as T

class ControllerPreflight(unittest.TestCase):
 def fixture(self):
  ns,posts=C.RecoveryControllerTests().fixture('threads',at=dt.datetime(2026,12,11,20,17,tzinfo=SINGAPORE))
  ns['recover_today']=False;ns['sys'].argv=['controller.py']
  self.ns=ns;self.posts=posts
  return ns,posts
 def test_recent_remote_post_stops_before_attempt(self):
  ns,posts=self.fixture();posts.append(dict(title='Other',stamp='2026-12-11T11:36:00+00:00'))
  ns['run']=lambda *args:self.fail('publisher must not be invoked')
  self.assertFalse(ns['process_channel']('gms','threads'))
  self.assertEqual(ns['state'],{});self.assertEqual(ns['errors'],[])
 def test_second_history_catches_concurrent_post(self):
  ns,posts=self.fixture();reads=[]
  def history(*args):
   reads.append(args)
   return [] if len(reads)==1 else [dict(title='Other',stamp='2026-12-11T12:16:00+00:00')]
  ns['history']=history;ns['run']=lambda *args:self.fail('publisher must not be invoked')
  self.assertFalse(ns['process_channel']('gms','threads'))
  self.assertEqual(len(reads),2);self.assertEqual(ns['state'],{});self.assertEqual(ns['errors'],[])
 def test_durable_receipt_protects_lagging_history(self):
  ns,posts=self.fixture();ns['receipt_stamps']=lambda tag:[dict(title='',stamp='2026-12-11T12:00:00+00:00')]
  ns['run']=lambda *args:self.fail('publisher must not be invoked')
  self.assertFalse(ns['process_channel']('gms','threads'));self.assertEqual(ns['state'],{})
 def test_exact_gap_and_legacy_gap_are_preserved(self):
  for day,minutes in [('2026-12-04',1200),('2026-12-11',150)]:
   for elapsed in (minutes-1,minutes):
    now=dt.datetime.fromisoformat(day+'T20:17:00+08:00')
    ns,posts=C.RecoveryControllerTests().fixture('threads',at=now)
    ns['recover_today']=False;ns['sys'].argv=['controller.py']
    posts.append(dict(title='Other',stamp=(now-dt.timedelta(minutes=elapsed)).isoformat()))
    # Isolate the gap boundary; the existing suite separately tests daily caps.
    ns['count_known_posts']=lambda *args:0
    self.assertEqual(ns['process_channel']('gms','threads'),elapsed==minutes,(day,elapsed))
    self.assertEqual(ns['errors'],[])
 def test_local_child_skip_releases_only_new_attempt(self):
  for reason in ('minimum-gap','daily-cap'):
   ns,posts=self.fixture();ns['state']['older:threads']='confirmed remotely: existing'
   ns['run']=lambda *args:(0,'preflight skipped before upload: threads '+reason+'\ntoo soon: minimum 150, nothing published\n')
   self.assertFalse(ns['process_channel']('gms','threads'))
   self.assertEqual(ns['state'],{'older:threads':'confirmed remotely: existing'});self.assertEqual(ns['errors'],[])
 def test_real_restriction_or_ambiguous_api_error_remains_held(self):
  for rc,out,blocked in [(1,'Meta temporarily restricted',True),(1,'network reset after request',False),(1,'preflight skipped before upload: threads minimum-gap',False),(0,'nothing published',False)]:
   ns,posts=self.fixture();ns['run']=lambda *args:(rc,out)
   self.assertFalse(ns['process_channel']('gms','threads'))
   self.assertTrue(ns['state']['gms-0:threads'].startswith('held:'))
   self.assertEqual('platform_block:gms:threads' in ns['state'],blocked)
   self.assertEqual(len(ns['errors']),1)
 def test_existing_real_lock_is_never_cleared(self):
  ns,posts=self.fixture();ns['state']['platform_block:gms:threads']='operator review required'
  ns['history']=lambda *args:self.fail('no API probe while locked')
  self.assertFalse(ns['process_channel']('gms','threads'))
  self.assertEqual(ns['state'],{'platform_block:gms:threads':'operator review required'})

class PublisherPreflight(unittest.TestCase):
 def test_minimum_gap_and_daily_cap_perform_only_gets(self):
  now=dt.datetime(2026,12,11,12,tzinfo=dt.timezone.utc)
  class Clock:
   @staticmethod
   def now(zone):return now.astimezone(zone)
   strptime=dt.datetime.strptime
  for count,reason in [(1,'minimum-gap'),(T.FULL_MAX_PER_DAY,'daily-cap')]:  # the cap itself (6 from 20 December)
   with self.subTest(count=count),tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)/'2026-12-11/carousel-1';folder.mkdir(parents=True)
    (folder/'carousel.json').write_text(json.dumps({'title':'A new topic','caption':'A new topic\n\nUseful text.'}))
    calls=[]
    def call(method,path,*args):
     calls.append((method,path))
     self.assertEqual(method,'GET')
     return {'id':'test-user','username':'goodmessage_studio'} if path=='me' else {'data':[{'text':'Existing '+str(i),'timestamp':'2026-12-11T11:19:00+0000'} for i in range(count)]}
    output=io.StringIO()
    with patch.object(T,'call',call),patch.object(T.dt,'datetime',Clock),patch.object(T.sys,'argv',['threads_publish.py','--date','2026-12-11','--out',tmp]),patch.dict(os.environ,{'THREADS_TOKEN_GMS':'unit-test-only'}),contextlib.redirect_stdout(output):T.main()
    self.assertIn('preflight skipped before upload: threads '+reason,output.getvalue())
    self.assertEqual(calls,[('GET','me'),('GET','test-user/threads')])
    self.assertFalse((folder/'published-threads.json').exists())

if __name__=='__main__':unittest.main()
