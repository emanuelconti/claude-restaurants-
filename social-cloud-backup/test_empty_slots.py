"""A held carousel can leave one safe Reel; empty later slots do nothing."""
import contextlib
import datetime as dt
import io
import unittest
import test_controller as C
from policy import SINGAPORE, daily_inventory_complete, held_age_hours

class EmptySlots(unittest.TestCase):
 def fixture(self):
  ns,posts=C.RecoveryControllerTests().fixture('ig',at=dt.datetime(2026,12,13,22,17,tzinfo=SINGAPORE))
  ns.update(recover_today=False,daily_inventory_complete=daily_inventory_complete)
  ns['sys'].argv=['controller.py']
  ns['manifest']=ns['manifest'][:1]
  ns['manifest'][0]['kind']='reel'
  return ns,posts
 def test_used_reel_and_held_carousels_leave_an_empty_slot_without_error(self):
  ns,posts=self.fixture();ns['state']['gms-0:ig']='confirmed remotely: Topic0'
  ns['run']=lambda *args:self.fail('No remaining reviewed item may be uploaded')
  self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertEqual(ns['errors'],[])
  self.assertEqual(ns['state'],{'gms-0:ig':'confirmed remotely: Topic0'})
 def test_no_pinterest_carousel_does_not_fall_back_to_a_reel(self):
  ns,posts=self.fixture();ns['PINTEREST_READY']=True
  ns['run']=lambda *args:self.fail('A Reel must never be published as a Pin')
  self.assertFalse(ns['process_channel']('gms','pinterest'))
  self.assertEqual(ns['errors'],[]);self.assertEqual(ns['state'],{})
 def test_usable_reel_still_publishes_once_then_skips_the_next_slot(self):
  ns,posts=self.fixture()
  def publish(*args):
   posts.append(dict(title='Topic 0',stamp='2026-12-13T14:17:00+00:00'))
   return 0,'published: https://example.com/one-reviewed-reel'
  ns['run']=publish
  self.assertTrue(ns['process_channel']('gms','ig'))
  self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertEqual(len(posts),1);self.assertEqual(ns['errors'],[])
 def test_missing_market_day_publishes_nothing_and_is_a_warning_not_a_failed_run(self):
  ns,posts=self.fixture();ns['manifest']=[]
  ns['run']=lambda *args:self.fail('Missing inventory must never be invented')
  out=io.StringIO()
  with contextlib.redirect_stdout(out):self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertIn('::warning::gms:ig: no reviewed content',out.getvalue())
  self.assertEqual(ns['errors'],[])
  self.assertEqual(ns['state'],{})
 def test_fresh_ambiguous_attempt_waits_quietly_and_is_never_resent(self):
  ns,posts=self.fixture();ns['held_age_hours']=held_age_hours
  held='held: publication attempt started at 2026-12-13T13:30:00+00:00; reconcile remotely before retry'
  ns['state']={'gms-0:ig':held}
  ns['run']=lambda *args:self.fail('An ambiguous item must never be resent')
  out=io.StringIO()
  with contextlib.redirect_stdout(out):self.assertFalse(ns['process_channel']('gms','ig'))
  self.assertIn('::warning::gms:ig: an earlier publication is still being checked',out.getvalue())
  self.assertEqual(ns['errors'],[]);self.assertEqual(ns['state'],{'gms-0:ig':held})

if __name__=='__main__':unittest.main()
