"""Cloud publisher for exact assets that passed local visual QA."""
import datetime as dt,hashlib,json,os,re,subprocess,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from policy import TZ,target,seen,count_today,next_item,gap_ok,parse_ig_history,local_now,selected_brands,QUEUE_DAYS,FB_RECOVERY_CRON,recovery_allowed,channel_plan,attempt_limit,count_known_posts,STOP_SIGNALS,daily_cap,held_age_hours,daily_inventory_complete,slots_due,lane,lane_posts,strangers,strangers_cap,strangers_line,strangers_sent,strangers_due,strangers_rest,STRANGERS_REFUSED,STRANGERS_BRANDS,hurry,RUSH_GAP,RUSH_MINUTES,minutes_gone
from content_review import gms_review_issues,editorial_hold_issues,EditorialReviewRequired,text_only_carousel_issues,wordy_issues,useful_issues
R=Path(__file__).resolve().parent
now=dt.datetime.now(TZ)
# Owner, 3 November: keep the cloud publisher running after the Claude quota reset.
manifest=json.loads((R/'queue.json').read_text())
def reel_folder(item):
 name=item.get('reel_dir','reel')
 assert Path(name).name==name and re.fullmatch(r'reel(-([1-9]|[1-3]\d|40))?',name),name
 return R/'queue'/item['brand']/item['date']/name
def made_with_ai(folder):
 """A Reel with a synthetic voice or generated footage must carry each network's AI label (not a real recording)."""
 path=folder/'reel.json'
 meta=json.loads(path.read_text()) if path.exists() else {}
 return (meta.get('voiced') is True and meta.get('voice_source')!='recording') or meta.get('ai_generated') is True
def verify(item):
 folder=R/item['folder']
 assert folder.resolve().is_relative_to((R/'queue').resolve())
 for name,digest in item['sha256'].items():
  assert Path(name).name==name
  assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==digest
 # Reel hashes are relative to the reel folder of the date (reel, reel-<slot>), not to the carousel folder.
 for name,digest in item.get('reel_sha256',{}).items():
  p=reel_folder(item)/name
  assert Path(name).name==name and hashlib.sha256(p.read_bytes()).hexdigest()==digest
# Owner, 22 December 2026 ("non mi arrivano piu errori"): one item pushed before its slides stopped every brand
# (run 51087590370). When publishing, a broken item is set aside with a warning and never sent; everything else goes
# out. --validate and --check stay strict, so whoever prepares an item still sees the fault before pushing it.
STRICT='--validate' in sys.argv or '--check' in sys.argv
_receipts=json.loads((R/'state.json').read_text()) if (R/'state.json').exists() else {}
for item in manifest:
 try:verify(item)
 except (OSError,AssertionError,KeyError) as problem:
  if STRICT:raise
  item['_broken']=True
  # 30 December 2026: a run downloads the days in play only (days_in_play.py); the others are set aside in silence.
  from policy import in_play   # here and below: the tests run these blocks on their own
  if in_play(item,_receipts):print(f"::warning::{item['id']}: media missing or changed ({type(problem).__name__}); set aside, not published.",flush=True)
# Owner, 12 December 2026 (evening): a held item waits for its replacement and is never published, but the rest
# of the day still goes out (a hold on one carousel had silenced a whole brand). Validate still reports holds.
if '--validate' not in sys.argv and '--check' not in sys.argv:
 _held={i.split(':',1)[0] for i in editorial_hold_issues(R,manifest)}
 manifest=[x for x in manifest if x['id'] not in _held or any(k.startswith(x['id']+':') for k in _receipts)]
if '--validate' in sys.argv or '--check' in sys.argv:
 import shutil
 if shutil.which('ffprobe'):
  import media_checks as M
  expected=[]
  for x in manifest:
   if 'tiktok.mp4' in x['sha256']:expected.append((x,R/x['folder']/'tiktok.mp4',False))
   if x.get('kind')=='reel':expected.append((x,reel_folder(x)/'reel.mp4',True))
  actual={p.resolve() for p in (R/'queue').rglob('*.mp4')}
  assert actual=={p.resolve() for _,p,_ in expected},('Every MP4 must be a reviewed queue asset',len(actual),len(expected))
  assert all(x['brand']=='gms' or reel for x,_,reel in expected),'Only GMS has prebuilt Shorts'
  assert len([1 for x in manifest if x['brand']=='gms' and 'tiktok.mp4' not in x['sha256'] and x.get('kind')!='reel'])==0,'One reviewed video per GMS topic'
  for x,video,reel in expected:
   meta=json.loads((reel_folder(x)/'reel.json').read_text()) if reel and (reel_folder(x)/'reel.json').exists() else {}
   voiced=meta.get('voiced') is True or meta.get('voice')=='none'   # a film told by a voice or by words on the screen: 7 to 45 seconds
   M.check_video(video,new_reel=reel and x.get('reel_dir','reel')!='reel',legacy_silent_ok=x['date']<'2026-11-04',voiced=voiced)
   if reel:M.check_reel_folder(reel_folder(x),x['title'])
  print(f'PASS: {len(expected)} actual MP4 files are 1080x1920 H.264 with decoded non-silent AAC audio (3 November legacy Shorts exempt); new reels are 30 fps, 7 s or more, with matching covers and captions.')
if '--validate' in sys.argv:
 assert len({x['id'] for x in manifest})==len(manifest),'Duplicate queue IDs'
 assert len({(x['brand'],x['title']) for x in manifest})==len(manifest),'Repeated brand/topic title'
 for b,day in {(x['brand'],x['date']) for x in manifest}:
  daily=[x for x in manifest if x['brand']==b and x['date']==day]
  assert daily_inventory_complete(daily,day),(b,day)
 # A Reel has a voice, or says that it has none (policy.reel_tells_its_voice; owner, 12 and 30 December 2026).
 from policy import reel_tells_its_voice
 for x in manifest:
  if x.get('kind')=='reel' and x['date']>='2026-12-13':
   rj=reel_folder(x)/'reel.json'
   assert reel_tells_its_voice(json.loads(rj.read_text()) if rj.exists() else {},x['date']),('Reel without a voice that does not say so',x['id'])
 # Owner, 22 December 2026 ("non mi arrivano piu errori"): a hold is a decision that is waiting, not a fault. The
 # publisher already skips every held item (see the filter above), so holds are listed here without failing the run.
 # A broken hold registry still fails: then nobody can tell what is held.
 holds=editorial_hold_issues(R,manifest)
 for h in holds:print('HELD, not published: '+h[:220])
 issues=text_only_carousel_issues(R,manifest)+wordy_issues(R,manifest)+useful_issues(R,manifest)+gms_review_issues(R,manifest)+[h for h in holds if 'registry invalid' in h]
 assert not issues,'Editorial review required: '+'; '.join(issues[:5])
 print(f'PASS: {len(manifest)} reviewed queue items, complete daily inventory (legacy eight or reviewed Reel plus carousel); asset hashes match. No credentials loaded or publications attempted.')
 sys.exit()
cfg=json.loads(os.environ['SOCIAL_BACKUP_ENV'])
# Pinterest has its own repository secrets (owner, 9 November), so the main JSON secret is never rewritten.
cfg.update({k:os.environ[k] for k in ('PINTEREST_APP_ID_GMS','PINTEREST_APP_SECRET_GMS','PINTEREST_REFRESH_TOKEN_GMS','PINTEREST_BOARD_GMS','YOUTUBE_REFRESH_TOKEN_GMS','YOUTUBE_CLIENT_ID_GMS','YOUTUBE_CLIENT_SECRET_GMS') if os.environ.get(k)})
for v in cfg.values():
 if len(str(v))>15 and os.environ.get('GITHUB_ACTIONS'):print('::add-mask::'+str(v))
# Owner, 5 December 2026: Threads GMS and Pinterest renew themselves, no new secret (token_store.py).
try:
 import token_store
 for _l in token_store.renew(cfg,R/'tokens.enc.json'):print(_l,flush=True)
except Exception as _e:print('token store skipped:',type(_e).__name__,flush=True)
# Pinterest goes live only when its credentials are in SOCIAL_BACKUP_ENV (owner, 9 November: Standard access approved).
PINTEREST_READY=bool(cfg.get('PINTEREST_BOARD_GMS') and (cfg.get('PINTEREST_TOKEN_GMS') or (cfg.get('PINTEREST_REFRESH_TOKEN_GMS') and cfg.get('PINTEREST_APP_SECRET_GMS'))))
# YouTube and Threads are approved channels (SOCIAL_MARKET_RULES.md): switched on here, not by a flag in the secret.
cfg.update(GMS_YOUTUBE_ENABLED='1',GMS_THREADS_ENABLED='1',GMS_PINTEREST_ENABLED='1' if PINTEREST_READY else '0',GMS_TIKTOK_ENABLED='0',GMS_YOUTUBE_PRIVACY='public')
(R/'private').mkdir(exist_ok=True);(R/'private/environment.json').write_text(json.dumps(cfg));os.chmod(R/'private/environment.json',0o600)
def run(b,script,*args,quiet=False):
 for attempt in (1,2):
  p=subprocess.run([sys.executable,str(R/'run.py'),b,script,*args],capture_output=True,text=True)
  text=p.stdout+p.stderr
  # quiet=True is only used to read an account (history). A passing network error there gets one second look; a
  # publication is never repeated, and neither is a read that a platform refused.
  if not quiet or not p.returncode or attempt==2 or any(word in text.lower() for word in STOP_SIGNALS):break
  time.sleep(20)
 if not quiet or p.returncode:print(text,flush=True)
 return p.returncode,text
brands={'sp':('INSTAGRAM_ACCESS_TOKEN','socialperks.es'),'sin':('INSTAGRAM_TOKEN_SINCRONIA','sincronia.live'),'gms':('INSTAGRAM_TOKEN_SOWLD','goodmessage_studio')}
statepath=R/'state.json';state=json.loads(statepath.read_text()) if statepath.exists() else {}
errors=[]
def save():statepath.write_text(json.dumps(state,indent=2))
def history(b,channel):
 if channel=='ig':
  token,handle=brands[b]
  rc,out=run(b,'ig_publish.py','--token-env',token,'--check-token',quiet=True)
  # The Sowld and SocialPerks publishers verify the pinned numeric identity themselves. run.py masks
  # configured IDs in stdout, so the parent must not compare the redacted ID.
  if rc or 'token ok:' not in out or (b not in ('sin','sp') and '@'+handle not in out):raise RuntimeError('Instagram account check failed')
  rc,out=run(b,'ig_publish.py','--token-env',token,'--recent','50',quiet=True)
  if rc:raise RuntimeError('Instagram history unavailable')
  return parse_ig_history(out)
 rc,out=run('gms','cloud_channel_stats.py',channel,quiet=True)
 if rc:raise RuntimeError(channel+' identity/history unavailable')
 return json.loads(out)['posts']
cron=os.environ.get('BACKUP_CRON','')
owner_test='--owner-av-test-20261103' in sys.argv
if owner_test and not (dt.datetime(2026,11,3,20,tzinfo=dt.timezone.utc) <= dt.datetime.now(dt.timezone.utc) < dt.datetime(2026,11,4,0,tzinfo=dt.timezone.utc)):
 raise SystemExit('The dated owner audiovisual test has expired; nothing published.')
recover='--recover-gms' in sys.argv
recover_today=owner_test or (recovery_allowed(now) and (recover or cron==FB_RECOVERY_CRON))
if recover and not recovery_allowed(now):
 raise SystemExit('The owner-authorized GMS catch-up exception has expired; nothing published.')
def receipt_stamps(tag):
 # Facebook history can lag (Reels especially); the durable receipt also enforces the 60-minute gap.
 stamp=state.get('last_publish_utc:'+tag)
 return [dict(title='',stamp=stamp)] if stamp else []
CARDS_ENABLED=False
def facebook_format(item,state):
 # Owner, 5 November: about one Facebook post in three is clickable product cards (orders 2, 5, 8);
 # reels at lunch/evening (3, 7); reviewed editorial photo posts otherwise (1, 4, 6).
 order=item.get('publish_order',item['slot'])
 # 6 November evidence (check run 42155005771): the first card post passed its read-back at 02:33 UTC,
 # but 40 minutes later Meta's external image cache served 2 of 3 card pictures as 1x1 blanks, and older
 # posts flip between real and blank. External card pictures are not persistent, so cards stay OFF and
 # these slots use the native photo showcase (Meta-hosted photos, product URLs in the caption).
 if order in (2,5,8):return 'cards' if CARDS_ENABLED and not state.get('fb_cards_paused') else 'products'
 return 'editorial'
def process_channel(b,channel,to_strangers=False):
 # Owner, 29 December 2026: Instagram has two lanes, the profile (slots 1 to 20) and the Reels for strangers only (21 to
 # 40, trial Reels). They share the account, its identity and its restrictions; each one has its own count and its own line.
 from policy import rush,rush_gap,RUSH_MOST,full,FULL_GAP
 tag=b+':'+channel
 block_key='platform_block:'+tag
 if channel=='pinterest' and not PINTEREST_READY:
  print(tag+': Pinterest credentials not in SOCIAL_BACKUP_ENV yet; skipped.',flush=True)
  return False
 if state.get(block_key):
  print(tag+': paused after a platform restriction; no API retry until verified operator clearance.',flush=True)
  return False
 if to_strangers and strangers_rest(state,tag,dt.datetime.now(dt.timezone.utc)):
  print(tag+': Instagram refused a Reel for strangers less than a day ago; this lane rests, the profile goes on.',flush=True)
  return False
 mine=lane(manifest,to_strangers)
 try:
  brand_now=local_now(dt.datetime.now(dt.timezone.utc),b)
  daily=[x for x in mine if x['brand']==b and x['date']==brand_now.date().isoformat() and not x.get('_broken')]
  review=editorial_hold_issues(R,daily)
  if '--check' not in sys.argv and review:raise EditorialReviewRequired('Editorial review hold for '+brand_now.date().isoformat()+': '+review[0])
  if '--check' not in sys.argv and b=='gms':
   issues=gms_review_issues(R,daily)
   if issues:raise EditorialReviewRequired('Editorial review hold for '+brand_now.date().isoformat()+': '+issues[0])
  posts=history(b,channel)
  if '--check' not in sys.argv and not to_strangers and not any(x['brand']==b and x['date']==brand_now.date().isoformat() for x in manifest):
   # Owner, 22 December 2026: an empty day used to fail every run (one failure e-mail every 45 minutes for days).
   # It is a content shortage, reported once in the "reviewed queue needs attention" issue by health_report.py.
   print(f'::warning::{tag}: no reviewed content for {brand_now.date()}; nothing published, nothing invented or repeated.',flush=True)
   return False
  def out_today(history_now,at):
   known=count_known_posts(lane_posts(history_now,manifest,to_strangers),at,b,channel,mine,state)
   return max(known,strangers_sent(state,tag,at.date().isoformat())) if to_strangers else known
  count=out_today(posts,brand_now)
  print(f'{tag}: identity verified; {count} posts today'+(' for strangers' if to_strangers else '')+f' ({brand_now.tzinfo}, {brand_now.date()}).',flush=True)
  if '--check' in sys.argv:return False
  # Reconcile completed and ambiguous attempts against actual remote titles first.
  for item in mine:
   if item['brand']==b and not state.get(item['id']+':'+channel,'').startswith('withdrawn:') and (found:=seen(item,channel,posts)):
    if channel=='youtube' and found.get('visibility')!='public':
     raise RuntimeError('An expected public YouTube upload is not public; do not upload it again. Check Google approval or processing status.')
    state[item['id']+':'+channel]='confirmed remotely: '+(found.get('url') or item['title'])
  save()
  theirs={x['id']+':'+channel for x in lane(manifest,not to_strangers)}   # an open question on one lane does not stop the other
  held=[k for k,v in state.items() if k.endswith(':'+channel) and k.startswith(b+'-') and v.startswith('held:') and k not in theirs]
  # Owner, 13 November: a held attempt must not stop the channel for good. The loop above already turned
  # every held item found on the platform into 'confirmed remotely'; one still absent two hours after its
  # start is recorded as not published (never resent) and the channel goes on with the next item.
  for k in list(held):
   age=held_age_hours(state[k],dt.datetime.now(dt.timezone.utc))
   if age is not None and age>=2:
    state[k]=f'not published: absent from the remote history {age:.1f} hours after the attempt (automatic check); not resent'
    held.remove(k);print(tag+': '+k+' verified absent after 2 hours; recorded as not published, not resent.',flush=True)
  save()
  if held and all(held_age_hours(state[k],dt.datetime.now(dt.timezone.utc)) is not None for k in held):
   # Owner, 22 December 2026: the first ambiguous answer already failed its own run. Until the two-hour automatic
   # check settles it, later runs only wait; they are not new faults.
   print(f'::warning::{tag}: an earlier publication is still being checked; this channel waits, nothing resent.',flush=True)
   return False
  if held:raise RuntimeError('An earlier publication is ambiguous; reconcile it before sending another item')
  # Owner, 26 December: videos only; a day with fewer posts than hours spreads them up to the evening (policy.paced).
  day=brand_now.date().isoformat()
  crowded=not to_strangers and full([x for x in mine if not x.get('_broken')],b,channel,day,state)   # more Reels than hours: the half hours too
  if to_strangers:
   line=strangers_line([x for x in mine if not x.get('_broken') and x.get('kind')=='reel'],b,channel,day,state)
   cap=strangers_due(brand_now,b,count,len(line))
  else:
   due=slots_due(brand_now,b,channel,[x for x in mine if not x.get('_broken')],state)
   cap=8 if recover_today and channel!='threads' else RUSH_MOST if rush(b,channel,day) else due if crowded else daily_cap(channel,due,day,b)
  if count>=cap:return False
  clock=tag+(':strangers' if to_strangers else '')
  if rush(b,channel,day) and not gap_ok(lane_posts(posts,manifest,to_strangers)+receipt_stamps(clock),brand_now,rush_gap(b,brand_now)-1):
   print(clock+': the last Reel left a few minutes ago; skipped.',flush=True);return False
  if crowded and not gap_ok(lane_posts(posts,manifest,to_strangers)+receipt_stamps(clock),brand_now,FULL_GAP-1):
   print(clock+': less than '+str(FULL_GAP)+' minutes since the last Reel; skipped.',flush=True);return False
  # Owner, 20 December: GMS posts every hour; a 50-minute Facebook gap lets hourly runs a few seconds early still post.
  fb_gap=50 if b=='gms' else 60
  if channel=='facebook' and not gap_ok(posts+receipt_stamps(tag),brand_now,fb_gap):
   print(tag+f': Facebook {fb_gap}-minute gap respected; skipped.');return False
  if channel=='threads' and not gap_ok(posts+receipt_stamps(tag),brand_now,150 if brand_now.date().isoformat()>='2026-12-05' else 1200):
   print(tag+': Threads minimum gap respected; skipped before an attempt.');return False
  # Owner, 24 December 2026: Reels with AI-made people (flowkit, "ai_generated": true) go out only where the API declares
  # them as AI: Instagram and Facebook is_ai_generated, Threads is_made_with_ai, YouTube, TikTok (test_ai_label.py).
  # Pinterest has no such field in its publisher, and it never receives a Reel.
  item=next(iter(line),None) if to_strangers else next_item([x for x in mine if not x.get('_broken') and (channel!='pinterest' or x.get('kind')!='reel') and (not x.get('ai_generated') or channel in ('ig','facebook','threads','youtube','tiktok'))],b,channel,brand_now.date().isoformat(),state)
  if item is None:
   # Owner,12December evening: holds skip one item, not the rest of the
   # day. Filtering held carousels may leave only one safe Reel. An empty
   # later slot is not a failed upload or permission to replay that Reel.
   # A wholly missing market day was already reported before this point.
   print(tag+': no unused eligible reviewed item; empty slot skipped, nothing repeated.');return False
  verify(item);key=item['id']+':'+channel
  # Second remote read immediately before publication reduces overlap with Claude.
  latest=history(b,channel)
  fresh_now=local_now(dt.datetime.now(dt.timezone.utc),b)
  if fresh_now.date()!=brand_now.date():
   print(tag+': local date changed while checking; skipped.');return False
  if out_today(latest,fresh_now)>=cap:return False
  if seen(item,channel,latest):state[key]='confirmed remotely';save();return False
  if channel=='facebook' and not gap_ok(latest+receipt_stamps(tag),fresh_now,fb_gap):return False
  if channel=='threads' and not gap_ok(latest+receipt_stamps(tag),fresh_now,150 if fresh_now.date().isoformat()>='2026-12-05' else 1200):return False
  state[key]='held: publication attempt started at '+dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')+'; reconcile remotely before retry';save()
  args=['--date',item['date'],'--out',str(R/'queue'/b)]
  reel=item.get('kind')=='reel'
  sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
  asset_base=f'https://raw.githubusercontent.com/emanuelconti/claude-restaurants-/{sha}/social-cloud-backup/'+item['folder']
  os.environ['GMS_PUBLIC_ASSET_BASE']=asset_base
  reel_dir=item.get('reel_dir','reel')
  reel_base=f'https://raw.githubusercontent.com/emanuelconti/claude-restaurants-/{sha}/social-cloud-backup/queue/{b}/{item["date"]}/{reel_dir}/'
  os.environ['REEL_PUBLIC_VIDEO_URL']=os.environ['GMS_PUBLIC_VIDEO_URL']=reel_base+'reel.mp4' if reel else ''
  os.environ['REEL_PUBLIC_COVER_URL']=reel_base+'cover.jpg' if reel and 'cover.jpg' in item.get('reel_sha256',{}) else ''
  # Owner, 22 December 2026: a synthetic voice or generated footage is declared on every network. Threads reads this
  # flag (its publisher only sees the companion carousel); the Reel publishers read reel.json themselves.
  os.environ['REEL_MADE_WITH_AI']='1' if reel and made_with_ai(reel_folder(item)) else ''
  if channel=='ig':
   script='reel_publish.py' if reel else 'ig_publish.py'
   args+=['--token-env',brands[b][0]]
   args+=['--reel-dir',reel_dir] if reel else ['--slot',str(item['slot']),'--base-url',asset_base]
  elif channel=='youtube':
   script='youtube_publish.py';args+=['--publish']
   args+=['--reel-dir',reel_dir] if reel else ['--carousel-slot',str(item['slot'])]
  elif channel=='facebook' and reel:
   script='fb_reel_publish.py';args+=['--reel-dir',reel_dir]
  elif channel=='facebook':
   script='fb_publish.py';args+=['--slot',str(item['slot']),'--format',facebook_format(item,state)]
  elif channel=='pinterest':
   script='pinterest_publish.py';args+=['--slot',str(item['slot']),'--publish','--base-url',asset_base]
  else:
   script='threads_publish.py';args+=['--slot',str(item['slot']),'--base-url',asset_base]
  rc,out=run(b,script,*args)
  if channel=='facebook':
   for marker in ('cards_withdrawn:','cards_unavailable:'):
    if marker in out:
     # Fail safe: stop trying the card format until an operator reviews the evidence.
     state['fb_cards_paused']=marker+' '+out.split(marker,1)[1].split('\n',1)[0].strip()[:300];save()
  if to_strangers and STRANGERS_REFUSED in out:
   # Nothing was sent: the Reel stays in its line, the lane rests for a day, the profile and the channel go on.
   del state[key];state['strangers_off:'+tag]=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds');save()
   print('::warning::'+tag+': '+out.split(STRANGERS_REFUSED,1)[1].split('\n',1)[0].strip()[:200]+'; no Reel for strangers for a day, nothing resent.',flush=True)
   return False
  success=any(x in out for x in ['published:','published (public):','already published:'])
  if channel=='threads' and rc==0 and any(line in ('preflight skipped before upload: threads minimum-gap','preflight skipped before upload: threads daily-cap') for line in out.splitlines()):
   # These two local exits precede every media/container/publish POST. A
   # fresh history may have changed since our last read. No ambiguous API
   # response or platform restriction can use this protocol.
   del state[key];save()
   print(tag+': local preflight skipped without upload; no hold or platform lock.',flush=True)
   return False
  if rc or not success:
   if any(word in out.lower() for word in STOP_SIGNALS):
    state[block_key]='Platform restriction: operator verification required before clearing this lock.';save()
   elif to_strangers:
    # One unclear answer about a Reel for strangers is no fault of the profile: the two-hour check settles it.
    state['strangers_off:'+tag]=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds');save()
    print('::warning::'+key+': unclear answer about a Reel for strangers; this lane rests for a day, nothing resent.',flush=True)
    return False
   # All errors retain a hold. A later remote read can reconcile a successful-but-uncertain request.
   raise RuntimeError('Publisher stopped or response was ambiguous. No automatic retry.')
  state[key]='success: '+out.strip()
  if to_strangers:state['strangers_sent:'+tag]=day+' '+str(strangers_sent(state,tag,day)+1)
  if channel in ('facebook','threads') or crowded or rush(b,channel,day):state['last_publish_utc:'+clock]=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
  save()
  return True
  # A YouTube public request must actually produce a public video; publisher verifies status.
 except Exception as e:
  if not isinstance(e,EditorialReviewRequired) and any(word in str(e).lower() for word in STOP_SIGNALS):
   state[block_key]='Platform restriction: operator verification required before clearing this lock.';save()
  errors.append(tag+': '+str(e));print('ERROR '+errors[-1],flush=True);return False
if owner_test:
 # Owner explicitly requested exactly three new YouTube Shorts and one normal
 # Facebook carousel, once on 3 November evening. Same lock, identities,
 # hashes, remote dedupe, daily caps and Facebook gap as ordinary publication.
 for channel,ceiling in (('youtube',3),('facebook',1)):
  key='owner_av_test_20261103:'+channel
  while int(state.get(key,0)) < ceiling:
   if not process_channel('gms',channel):break
   state[key]=int(state.get(key,0))+1;save()
else:
 if 'gms' in (('gms',) if recover else selected_brands(cron,os.environ.get('BACKUP_BRAND','all'))):
  for post in json.loads((R/'facebook_withdraw.json').read_text()) if (R/'facebook_withdraw.json').exists() else []:
   key='withdrawn_fb:'+post['post_id']
   if not state.get(key):  # one attempt; Meta refuses deletion for New Pages Experience (6 Nov), so no hourly retries
    rc,out=run('gms','fb_publish.py','--withdraw',post['post_id'])
    state[key]=('withdrawn: ' if rc==0 else 'withdraw failed: ')+post['reason'];save()
 for b in (('gms',) if recover else selected_brands(cron,os.environ.get('BACKUP_BRAND','all'))):
  for channel in channel_plan(b,cron,recover):
   for attempt in range(attempt_limit(b,channel,recover,now)):
    if not process_channel(b,channel):break
   if channel=='ig' and b in STRANGERS_BRANDS and strangers_cap(b,local_now(dt.datetime.now(dt.timezone.utc),b).date().isoformat()):process_channel(b,channel,True)
 # Owner, 30 December 2026: thirty a day on each profile. A run started by the clock of one market also serves every other profile whose day
 # is full, and then stays: it sends each Reel at its own minute until FULL_LAST, never two of a profile less than FULL_GAP minutes apart.
 from policy import next_in,FULL_LAST
 mine=[x for x in lane(manifest,False) if not x.get('_broken')]
 asked=selected_brands('',os.environ.get('BACKUP_BRAND') or 'all') if not cron else ('sp','sin','gms')
 def waits():return {b:w for b in asked if not any(e.startswith(b+':ig') for e in errors) for w in [next_in(mine,b,dt.datetime.now(dt.timezone.utc),state)] if w is not None}
 if not recover and '--check' not in sys.argv:
  for b,w in waits().items():
   if w==0 and b not in selected_brands(cron,os.environ.get('BACKUP_BRAND','all')):process_channel(b,'ig')
  while waits() and minutes_gone(R.parent)+min(waits().values())<=FULL_LAST:
   rest=min(waits().values())
   print('Full day: the next Reel in %d minutes.'%round(rest),flush=True)
   time.sleep(rest*60+5)
   if not any([process_channel(b,'ig') for b,w in waits().items() if w==0]):break
 # Owner, 30 December 2026: on a morning of rush the same run goes on for every profile, one Reel each RUSH_GAP minutes
 # and one for strangers halfway, until a round sends nothing or the time is over; the next run takes it from there.
 def in_a_hurry():return [b for b in (('sp','sin','gms') if cron else selected_brands('',os.environ.get('BACKUP_BRAND') or 'all')) if hurry(b,dt.datetime.now(dt.timezone.utc))]
 going=not recover and '--check' not in sys.argv
 while going and in_a_hurry() and minutes_gone(R.parent)<RUSH_MINUTES:
  going=False
  for to_strangers in (True,False):
   time.sleep(RUSH_GAP*30)
   for b in in_a_hurry():
    # A closed lane is not visited: what waits there on hold would end the run in red and stop the round of every profile.
    if to_strangers and not (b in STRANGERS_BRANDS and strangers_cap(b,local_now(dt.datetime.now(dt.timezone.utc),b).date().isoformat())):continue
    if process_channel(b,'ig',to_strangers):going=True
  going=going and not errors
if errors:raise SystemExit('\n'.join(errors))
if '--check' in sys.argv and os.environ.get('BACKUP_BRAND','all') in ('all','gms'):
 # Read-only evidence for the clickable product-card format; never publishes.
 rc,out=run('gms','fb_publish.py','--diagnose-cards')
 if rc:print('Facebook card diagnostics unavailable (exit %d); publishing is unaffected.'%rc)
if '--check' in sys.argv:
 import urllib.request
 sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
 paths=['queue/'+b+'/2026-11-03/carousel-1/slide-01.jpg' for b in brands]+['queue/gms/2026-11-03/reel/reel.mp4']
 paths+=[str(reel_folder(x).relative_to(R)/'reel.mp4') for x in manifest if x.get('reel_dir','reel')!='reel'][:3]
 for path in paths:
  url=f'https://raw.githubusercontent.com/emanuelconti/claude-restaurants-/{sha}/social-cloud-backup/'+path
  with urllib.request.urlopen(urllib.request.Request(url,headers={'Range':'bytes=0-63'}),timeout=60) as response:header=response.read(64)
  assert header[4:8]==b'ftyp' if path.endswith('.mp4') else header[:3]==b'\xff\xd8\xff',path
 print('PASS: public cloud image and video URLs serve real JPEG/MP4 files.')
print('Cloud account checks completed.' if '--check' in sys.argv else 'Cloud approved queue processed with actual per-market counts and channel limits.')
