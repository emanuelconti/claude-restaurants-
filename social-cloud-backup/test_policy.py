import datetime as dt,unittest
from policy import TZ,target,seen,count_today,next_item,gap_ok,youtube_title,parse_ig_history,SINGAPORE,local_now,selected_brands,EU_CRON,GMS_CRON,SP_CRON,SIN_CRON,FB_RECOVERY_CRON,recovery_allowed,channel_plan,attempt_limit,count_known_posts
class QueuePolicyTests(unittest.TestCase):
 def setUp(self):
  self.day='2026-11-03';self.now=dt.datetime(2026,11,3,20,58,tzinfo=TZ)
  self.items=[dict(id=f'sp-{i}',brand='sp',date=self.day,title=f'Topic {i}') for i in range(8)]
 def test_completed_first_item_does_not_block_following_items(self):
  self.assertEqual(next_item(self.items,'sp','ig',self.day,{'sp-0:ig':'success'})['id'],'sp-1')
 def test_receipt_on_another_channel_does_not_consume_item(self):
  self.assertEqual(next_item(self.items,'sp','ig',self.day,{'sp-0:threads':'success'})['id'],'sp-0')
 def test_yesterday_is_not_reused_today(self):
  self.assertIsNone(next_item(self.items,'sp','ig','2026-11-04',{}))
 def test_timezone_boundary_counts_actual_local_day(self):
  self.assertEqual(count_today([dict(stamp='2026-11-02T23:05:00Z')],self.now),1)
  self.assertEqual(count_today([dict(stamp='2026-11-02T22:59:59Z')],self.now),0)
 def test_facebook_gap_is_sixty_actual_minutes(self):
  self.assertFalse(gap_ok([dict(stamp='2026-11-03T20:00:00+01:00')],self.now,60))
  self.assertTrue(gap_ok([dict(stamp='2026-11-03T19:58:00+01:00')],self.now,60))
 def test_short_title_match_uses_exact_published_truncation(self):
  item={'title':'A long original title '*5}
  self.assertTrue(seen(item,'youtube',[dict(title=youtube_title(item['title']))]))
  self.assertFalse(seen(item,'youtube',[dict(title='A long original title with a different ending')]))
 def test_targets_stop_at_eight(self):
  self.assertEqual([target(self.now.replace(hour=h)) for h in [6,7,8,9,13,14,15,19,20,23]],[0,0,0,0,0,1,1,1,2,2])
 def test_eight_posts_can_advance_without_republishing_first(self):
  state={};chosen=[]
  for _ in range(8):
   item=next_item(self.items,'sp','ig',self.day,state);chosen.append(item['id']);state[item['id']+':ig']='success'
  self.assertEqual(len(set(chosen)),8);self.assertIsNone(next_item(self.items,'sp','ig',self.day,state))
 def test_recovery_slots_fill_facebook_without_shortening_its_gap(self):
  posts=[];state={};minute_durations=[5,0,3,0,2,0,4,0,0,2,0,0,0,3,0,0,0]
  for hour,delay in zip(range(7,24),minute_durations):
   now=dt.datetime(2026,11,3,hour,17,tzinfo=SINGAPORE)+dt.timedelta(minutes=delay)
   if count_today(posts,now,'gms')>=target(now,'gms') or not gap_ok(posts,now,60):continue
   item=next_item(self.items,'sp','facebook',self.day,state)
   if item:
    state[item['id']+':facebook']='success';posts.append(dict(title=item['title'],stamp=now.isoformat()))
  self.assertEqual(len(posts),3)   # owner, 4 December: GMS 3 a day, other brands 2
 def test_empty_caption_still_counts_as_a_real_post(self):
  rows=parse_ig_history('2026-11-03T08:00:00+0000  \n2026-11-03T09:00:00+0000 A title\n')
  self.assertEqual(len(rows),2);self.assertEqual(rows[0]['title'],'');self.assertEqual(count_today(rows,self.now),2)
class FilmsWithoutAVoice(unittest.TestCase):
 def test_a_reel_may_be_silent_from_30_december_when_it_says_so(self):
  from policy import reel_tells_its_voice as ok
  silent=dict(voiced=False,voice='none')
  self.assertTrue(ok(silent,'2026-12-30') and ok(silent,'2027-01-02'))
  self.assertFalse(ok(silent,'2026-12-29'))
  self.assertTrue(ok(dict(voiced=True,voice='en-US-AvaMultilingualNeural'),'2026-12-13') and ok(dict(voiced=True,voice='recording'),'2027-01-02'))
 def test_a_file_that_forgot_its_voice_is_refused(self):
  from policy import reel_tells_its_voice as ok
  for meta in ({},dict(voiced=False),dict(voice='none'),dict(voiced=False,voice='en-US-AvaMultilingualNeural'),dict(voiced='no',voice='none')):self.assertFalse(ok(meta,'2027-01-02'),meta)
class SingaporeMarketTests(unittest.TestCase):
 def test_utc_recovery_keeps_each_market_clock_and_cap(self):
  from policy import WATCHDOG_CRON
  self.assertEqual(selected_brands(WATCHDOG_CRON),('sp','sin','gms'))
  now=dt.datetime(2026,11,4,0,41,tzinfo=dt.timezone.utc)
  self.assertEqual(target(now,'gms'),0)
  self.assertEqual(target(now,'sp'),0)
  self.assertEqual(target(now,'sin'),0)
  self.assertEqual(target(now.replace(hour=15),'gms'),3)
 def test_one_instant_has_two_different_calendar_days(self):
  now=dt.datetime(2026,11,3,17,tzinfo=dt.timezone.utc)
  self.assertEqual(local_now(now,'sp').date().isoformat(),'2026-11-03')
  self.assertEqual(local_now(now,'gms').date().isoformat(),'2026-11-04')
 def test_midnight_resets_gms_only_at_singapore_midnight(self):
  posts=[dict(stamp='2026-11-03T15:59:59Z'),dict(stamp='2026-11-03T16:00:00Z')]
  now=dt.datetime(2026,11,3,16,1,tzinfo=dt.timezone.utc)
  self.assertEqual(count_today(posts,now,'gms'),1)
  self.assertEqual(count_today(posts,now,'sp'),2)
 def test_gms_uses_singapore_slots_with_minutes(self):
  now=dt.datetime(2026,11,4,8,16,tzinfo=SINGAPORE)
  self.assertEqual(target(now,'gms'),0)
  self.assertEqual(target(now.replace(minute=17),'gms'),0)
  self.assertEqual(target(now.replace(hour=12,minute=17),'gms'),1)
  self.assertEqual(target(now.replace(hour=17,minute=17),'gms'),2)
  self.assertEqual(target(now.replace(hour=21,minute=17),'gms'),3)
 def test_european_trigger_cannot_publish_gms(self):
  self.assertEqual(selected_brands(EU_CRON),('sp','sin'))
  self.assertEqual(selected_brands(GMS_CRON),('gms',))
  self.assertEqual(selected_brands(SP_CRON),('sp',))
  self.assertEqual(selected_brands(SIN_CRON),('sin',))
  self.assertEqual(selected_brands('', 'gms'),('gms',))
  with self.assertRaises(ValueError):selected_brands('unrecognized schedule')
 def test_singapore_morning_runs_during_owners_night(self):
  singapore=dt.datetime(2026,11,4,8,17,tzinfo=SINGAPORE)
  self.assertEqual(singapore.astimezone(TZ).strftime('%H:%M'),'01:17')
  self.assertEqual(target(singapore,'gms'),0)   # owner, 4 December: first slot 12:17
  self.assertEqual(target(singapore,'sp'),0)
 def test_facebook_spacing_uses_actual_elapsed_time_in_singapore(self):
  now=dt.datetime(2026,11,4,15,17,tzinfo=SINGAPORE)
  self.assertFalse(gap_ok([dict(stamp='2026-11-04T06:18:00Z')],now,60))
  self.assertTrue(gap_ok([dict(stamp='2026-11-04T06:17:00Z')],now,60))
 def test_reviewed_queue_and_reel_match_local_time(self):
  import json
  from pathlib import Path
  items=json.loads((Path(__file__).parent/'queue.json').read_text())
  for day in sorted({x['date'] for x in items if x['brand']=='gms'}):
   ordered=sorted([x for x in items if x['brand']=='gms' and x['date']==day],key=lambda x:x['publish_order'])
   self.assertEqual([x['publish_order'] for x in ordered],list(range(1,len(ordered)+1)))
   if len(ordered)==8:self.assertEqual(ordered[2].get('kind'),'reel')
   else:
    # Owner, 4 December: two or three with one Reel; 12 December: 2-6; 20 December: GMS 15-20 a day, so a day holds
    # 2-20 items with at least one Reel and one carousel (policy.daily_inventory_complete decides).
    from policy import daily_inventory_complete,CADENCE_FROM
    self.assertTrue(daily_inventory_complete(ordered,day),day)
    if day<CADENCE_FROM:
     self.assertIn(len(ordered),(2,3))
     self.assertEqual(sum(x.get('kind')=='reel' for x in ordered),1)
   self.assertTrue(all(x['market_timezone']=='Asia/Singapore' for x in ordered))
 def test_all_gms_inner_guards_use_singapore(self):
  from pathlib import Path
  root=Path(__file__).parent/'publishers/gms'
  for filename in ('ig_publish.py','reel_publish.py','channel_guard.py','threads_publish.py','fb_publish.py'):
   source=(root/filename).read_text()
   self.assertIn('ZoneInfo("Asia/Singapore")',source)
   self.assertNotIn('ZoneInfo("Europe/',source)

class RecoveryExceptionTests(unittest.TestCase):
 def test_exception_is_gms_only_and_facebook_stays_one(self):
  now=dt.datetime(2026,11,3,14,30,tzinfo=SINGAPORE)
  self.assertEqual(attempt_limit('gms','ig',True,now),8)
  self.assertEqual(attempt_limit('gms','facebook',True,now),1)
  self.assertEqual(attempt_limit('sp','ig',True,now),1)
  self.assertEqual(attempt_limit('gms','ig',False,now),1)
 def test_exception_expires_at_singapore_midnight(self):
  self.assertFalse(recovery_allowed(dt.datetime(2026,11,3,16,tzinfo=dt.timezone.utc)))
  self.assertEqual(attempt_limit('gms','ig',True,dt.datetime(2026,11,4,8,tzinfo=SINGAPORE)),1)
 def test_extra_recovery_cron_is_only_facebook(self):
  self.assertEqual(selected_brands(FB_RECOVERY_CRON),('gms',))
  self.assertEqual(channel_plan('gms',FB_RECOVERY_CRON),('facebook',))

class DurableCounterTests(unittest.TestCase):
 def test_facebook_restriction_cannot_fall_back_to_another_token(self):
  import ast
  from pathlib import Path
  tree=ast.parse((Path(__file__).parent/'publishers/gms/fb_publish.py').read_text())
  node=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='page_token')
  class Stop(RuntimeError):pass
  def restricted(*args,**kwargs):raise Stop('Meta says temporarily restricted')
  scope={'Stop':Stop,'call':restricted};exec(compile(ast.Module(body=[node],type_ignores=[]),'facebook-restriction-guard','exec'),scope)
  with self.assertRaises(Stop):scope['page_token']('configured-page','test-placeholder')
 def test_facebook_cards_exclude_unverified_generic_hoodies(self):
  import ast
  from pathlib import Path
  tree=ast.parse((Path(__file__).parent/'publishers/gms/fb_publish.py').read_text())
  node=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='message_hoodies')
  scope={};exec(compile(ast.Module(body=[node],type_ignores=[]),'facebook-product-guard','exec'),scope)
  titles=['Oversized Pullover Hoodie','Oversized Half-Zip Hoodie','Vintage Cotton Hoodie','Enjoy The Little Things Hoodie','Peace Starts With Us Hoodie','Be Kind Rainbow Hoodie','Do What Makes You Happy Hoodie','Be Kind Tote']
  result=scope['message_hoodies']([dict(title=title,images=[{'src':'verified-product-image'}]) for title in titles])
  self.assertEqual([x['title'] for x in result],titles[3:7])
 def test_receipts_close_eventually_consistent_history_gap(self):
  now=dt.datetime(2026,11,3,15,tzinfo=SINGAPORE)
  items=[dict(id=f'gms-{i}',brand='gms',date='2026-11-03',title=f'Topic {i}') for i in range(6)]
  posts=[dict(title='Other 1',stamp=now.isoformat()),dict(title='Other 2',stamp=now.isoformat())]
  state={x['id']+':youtube':'success: public' for x in items}
  self.assertEqual(count_known_posts(posts,now,'gms','youtube',items,state),8)
  posts.append(dict(title=youtube_title('Topic 0'),stamp=now.isoformat()))
  self.assertEqual(count_known_posts(posts,now,'gms','youtube',items,state),8)
 def test_receipts_do_not_leak_across_channels_or_singapore_days(self):
  now=dt.datetime(2026,11,4,0,tzinfo=SINGAPORE)
  items=[dict(id='gms-0',brand='gms',date='2026-11-03',title='Topic')]
  self.assertEqual(count_known_posts([],now,'gms','youtube',items,{'gms-0:youtube':'success: public'}),0)
 def test_dst_changes_europe_but_never_singapore_clock(self):
  for month,paris_hour in ((1,5),(7,6)):
   local=dt.datetime(2027,month,4,12,17,tzinfo=SINGAPORE)
   self.assertEqual(local.astimezone(TZ).hour,paris_hour)
   self.assertEqual(target(local,'gms'),5)   # 08:17 to 12:17, every hour (owner, 20 December: GMS 15-20 a day)


class ThreadsCapTests(unittest.TestCase):
 def test_threads_paused_then_one_a_day(self):
  # Owner, 7 November: Meta removed Threads posts as spam at eight a day.
  from policy import daily_cap
  self.assertEqual([daily_cap('threads', t, '2026-11-15') for t in range(9)], [0] * 9)
  self.assertEqual([daily_cap('threads', t, '2026-11-16') for t in range(9)], [0, 0, 0, 0, 0, 0, 0, 1, 1])
  self.assertEqual(daily_cap('ig', 8), 2)

 def test_held_age(self):
  from policy import held_age_hours
  now = dt.datetime(2026, 11, 13, 15, 0, tzinfo=dt.timezone.utc)
  self.assertAlmostEqual(held_age_hours('held: publication attempt started at 2026-11-13T12:30:00+00:00; reconcile remotely before retry', now), 2.5)
  self.assertIsNone(held_age_hours('held: publication attempt started; reconcile remotely before retry', now))


class GmsEveryHour(unittest.TestCase):
    """Owner, 20 December 2026: GMS 15-20 posts a day, fewer on Threads, Sowld and SocialPerks unchanged."""

    def test_gms_has_sixteen_slots_and_lower_caps(self):
        import policy as P
        day = '2026-12-21'
        self.assertEqual(len(P.post_hours('gms', day)), 16)
        self.assertEqual(P.daily_cap('ig', 16, day, 'gms'), 16)
        self.assertEqual(P.daily_cap('facebook', 16, day, 'gms'), 16)
        self.assertEqual(P.daily_cap('threads', 16, day, 'gms'), 6)
        self.assertEqual(P.daily_cap('pinterest', 16, day, 'gms'), 4)
        self.assertEqual(P.daily_cap('youtube', 16, day, 'gms'), 6)

    def test_other_brands_unchanged(self):
        import policy as P
        self.assertEqual(P.post_hours('sp', '2026-12-21'), P.CADENCE_HOURS['sp'])
        self.assertEqual(P.post_hours('sin', '2026-12-21'), P.CADENCE_HOURS['sin'])

    def test_gms_day_may_hold_twenty_items(self):
        import policy as P
        items = [dict(brand='gms', slot=i, kind='reel' if i % 2 else 'carousel') for i in range(1, 19)]
        self.assertTrue(P.daily_inventory_complete(items, '2026-12-21'))
        self.assertFalse(P.daily_inventory_complete([dict(x, brand='sp') for x in items], '2026-12-21'))

if __name__=='__main__':unittest.main()
