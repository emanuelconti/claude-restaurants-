import datetime as dt
from zoneinfo import ZoneInfo

TZ = ZoneInfo('Europe/Paris')  # temporary-backup expiry and European brands
SINGAPORE = ZoneInfo('Asia/Singapore')
HOURS = (9, 11, 14, 16, 17, 18, 20, 22)
SIN_HOURS = (8, 10, 12, 14, 16, 18, 20, 21)
GMS_HOURS = (8, 10, 12, 14, 15, 18, 20, 21)
POST_HOURS = {'sp': (14, 20), 'sin': (12, 20), 'gms': (12, 17, 20)}   # owner, 4 December 2026: 2 a day; GMS 3 (owner, 4 December: more on its own channels)
# Owner, 12 December 2026: more Reels every day, set from the numbers (SOCIAL_MARKET_RULES.md, top block). From
# CADENCE_FROM each account has room for its daily maximum; the day's queue decides how many actually go out
# (a slot with nothing left to publish does nothing). SocialPerks and GMS up to 6, Sowld up to 3.
CADENCE_FROM = '2026-12-13'
CADENCE_HOURS = {'sp': (10, 12, 14, 17, 20, 22), 'sin': (12, 17, 20), 'gms': (9, 12, 15, 17, 20, 22)}

# Owner, 20 December 2026: "postiamo 15/20 volte al giorno su GMS ... un po' meno su Threads, negli altri a manetta;
# SocialPerks e Sowld rimangono uguali". From GMS_MAX_FROM Good Message Studio has a slot every hour from 08:17 to
# 23:17 Singapore (16 a day) on Instagram and Facebook; Threads, Pinterest and YouTube keep lower caps (spam history,
# API quota). The day's queue still decides how many go out.
GMS_MAX_FROM = '2026-12-20'
GMS_MAX_HOURS = tuple(range(8, 24))
# Owner, 22 December 2026: "pubblichiamo il triplo in tutti gli account". Sowld goes from 2-3 to 6 slots a day
# (SocialPerks already has 6, GMS 16); the producers fill 6 a day for SocialPerks and Sowld.
TRIPLE_FROM = '2026-12-22'
TRIPLE_SIN_HOURS = (9, 11, 13, 15, 18, 21)
GMS_CHANNEL_CAPS = {'threads': 6, 'pinterest': 4, 'youtube': 6}
# Owner, 22 December 2026: "il triplo in tutti gli account per le vacanze, impostala come regola". Until Epiphany
# SocialPerks and Sowld have eight slots a day, the ceiling of their own publishers (DAILY_CAP): six posts plus room
# for Reels made of real footage. Owner, 30 December 2026: "per ste vacanze almeno fino al 10/15 facciamone uscire
# tantissimi, poi sempre tanti al giorno ma pochi meno": the window ends on 15 January, and after it ten a day stay.
HOLIDAY_FROM, HOLIDAY_TO = '2026-12-22', '2027-01-15'
AFTER_HOURS = {'sp': (9, 11, 12, 13, 14, 16, 17, 19, 20, 22), 'sin': (8, 9, 11, 12, 13, 15, 17, 18, 20, 21)}
HOLIDAY_HOURS = {'sp': (10, 12, 13, 14, 17, 19, 20, 22), 'sin': (9, 11, 13, 15, 17, 18, 20, 21)}
# Owner, 29 December 2026: "non possiamo farne postare anche per ora per vacanze tipo un 30 al giorno a profilo?" Until
# HOLIDAY_TO the profiles have one slot every hour of the day; the queue decides how many go out, and paced() spreads them.
EVERY_HOUR_FROM = '2026-12-30'
EVERY_HOUR = {'sp': tuple(range(9, 24)), 'sin': tuple(range(8, 24))}
# The other half of the 30 never touches the profile. Slots 21 to 40 are the lane for strangers: trial Reels, which
# Instagram shows only to people who do not follow the account. A joke, or a second opening of a good video, is tried
# there without spoiling what a visitor finds; one that does well is shared with the followers by Instagram itself.
# Meta does not publish the ceiling of trial Reels: the number grows day by day, and a refusal closes this lane for a
# day, never the channel. The lane is a line: a Reel that did not leave on its day leaves on the next one.
STRANGERS_SLOT = 21
STRANGERS_BRANDS = ('sp',)   # the account needs about a thousand followers; the other two have a few dozen
# Owner, 30 December 2026, 08:53 UTC, with Instagram's page of the trial Reels in the picture: "perché spuntano in trial reels? [...] pubblica
# sempre ... e non si possono mettere in normali?" The lane is closed: every Reel is an ordinary one, on the profile.
STRANGERS_STEPS = (('2026-12-29', 1), ('2026-12-30', 0))
STRANGERS_HOURS = tuple(range(9, 24))
STRANGERS_REFUSED = 'strangers refused, nothing sent:'   # the same words as publishers/reel_common.py

# Owner, 26 December 2026: "prendi i video che fanno piu' views, sempre, ogni giorno, e replica quelli, non quelli che
# fanno 0". His screenshots of the three grids that morning: Reels 57 to 1,550 views, photo carousels 0 to 15. From
# VIDEO_FROM only Reels go out where a Reel can go; a carousel still in the queue stays there unpublished until a Reel
# takes its slot. Pinterest takes no Reels and Threads shows the words, so both keep what they had. No cap changes.
VIDEO_FROM = '2026-12-26'
VIDEO_CHANNELS = ('ig', 'facebook', 'youtube')

def video_only(channel, day): return bool(day) and day >= VIDEO_FROM and channel in VIDEO_CHANNELS

# Owner, 30 December 2026, nine in the morning: "postane intanto una trentina ora proprio diretti su ig ... poi 15 normali
# per ogni profilo durante giorno ... non far bloccare o aver problemi profilo". On these days Instagram goes by the
# clock of the last Reel and not by the hour: RUSH_GAP minutes between two Reels of the same profile until RUSH_UNTIL
# (UTC), then RUSH_LATER, up to RUSH_MOST in the day. The lane for strangers keeps its own clock, halfway. Nothing else
# changes: the holds, the history read twice before each Reel, the stop of the channel at the first refusal.
RUSH_DAYS = ('2026-12-30',)
RUSH_UNTIL, RUSH_GAP, RUSH_LATER, RUSH_MOST = 11, 8, 50, 20
RUSH_MINUTES = 24   # a run starts no other round after this minute of its job: it has 40 in all, and its receipts must be saved

def rush(brand, channel, day): return channel == 'ig' and day in RUSH_DAYS

def hurry(brand, now):
 """True while the Reels of the morning leave one after the other."""
 return rush(brand, 'ig', local_now(now, brand).date().isoformat()) and now.astimezone(dt.timezone.utc).hour < RUSH_UNTIL

def rush_gap(brand, now): return RUSH_GAP if hurry(brand, now) else RUSH_LATER

def minutes_gone(root, now=None):
 """Minutes since this job began, its checkout included (a whole one takes ten): the first thing git writes is .git."""
 import os, time
 try: began = os.stat(os.path.join(str(root), '.git', 'description')).st_mtime
 except OSError: return RUSH_MINUTES
 return ((now or time.time()) - began) / 60

# Owner, 30 December 2026, 14:12 UTC: "io dicevo 30 per profilo [...] i gms non 30 totali". A day that holds more Reels than hours uses
# the half hours too: up to FULL_MOST on each profile, one every thirty minutes, never two of them less than FULL_GAP minutes apart, until
# HOLIDAY_TO. Only Instagram: Facebook keeps its hour, Threads, Pinterest and YouTube their lower caps. A day with fewer Reels goes by the
# hour as before: the number that leaves is the number of good ones in the queue, never the ceiling.
FULL_FROM, FULL_MOST, FULL_GAP = '2026-12-31', 30, 22
FULL_STUCK = 70
FULL_LAST = 33   # on a full day a run stays and sends each Reel at its minute; none after this minute of its job: it has 40 in all

def most_slots(brand, day):
 """How many posts one day of one profile may hold."""
 if FULL_FROM <= day <= HOLIDAY_TO: return FULL_MOST
 return 20 if brand == 'gms' else min(15, len(post_hours(brand, day)))

def half_hours(brand, day):
 """The thirty places of a full day, (hour, minute): every half hour, counted back from the last hour of the day."""
 last = post_hours(brand, day)[-1] * 60 + MINUTE[brand]
 return [divmod(last - 30 * k, 60) for k in range(FULL_MOST - 1, -1, -1)]

def full(items, brand, channel, day, state):
 """True when a day holds more Reels than hours."""
 return channel == 'ig' and FULL_FROM <= day <= HOLIDAY_TO and planned(items, brand, channel, day, state) > len(post_hours(brand, day))

def next_in(items, brand, now, state):
 """Minutes until the next Reel of a full day may leave: its place in the day, and FULL_GAP minutes after the last one. None: none waits."""
 local = local_now(now, brand); day = local.date().isoformat()
 if not full(items, brand, 'ig', day, state) or state.get('platform_block:' + brand + ':ig'): return None
 posts = planned(items, brand, 'ig', day, state)
 out = sum(x['brand'] == brand and x['date'] == day and bool(state.get(x['id'] + ':ig')) for x in items)
 if out >= posts: return None
 hour, minute = half_hours(brand, day)[leaves(out, posts, FULL_MOST)]
 wait = hour * 60 + minute - local.hour * 60 - local.minute - local.second / 60
 return max(0, wait, FULL_GAP - since_last(brand, now, state))

def since_last(brand, now, state):
 """Minutes since the last Reel of a profile that our receipts know of."""
 last = state.get('last_publish_utc:' + brand + ':ig')
 return (now - dt.datetime.fromisoformat(last)).total_seconds() / 60 if last else 24 * 60

def goes_on(items, now, state):
 """True when the next run must start at once and not after the 45 minutes of the timer: on a full day a Reel waits within FULL_LAST minutes. A
 profile that sent nothing for FULL_STUCK minutes although a Reel was due does not count: something else is wrong there, and the timer is enough."""
 return any(wait is not None and wait <= FULL_LAST and (wait > 0 or since_last(brand, now, state) < FULL_STUCK)
            for brand in ('sp', 'sin', 'gms') for wait in [next_in(items, brand, now, state)])

def timetable(brand, day, posts):
 """When each of the Reels of a day leaves, "HH:MM" on the clock of its market."""
 crowded = posts > len(post_hours(brand, day)) and FULL_FROM <= day <= HOLIDAY_TO
 places = half_hours(brand, day) if crowded else [(h, MINUTE[brand]) for h in post_hours(brand, day)]
 return ['%02d:%02d' % places[k] for k in (leaves(n, posts, len(places)) for n in range(posts)) if k < len(places)]

def paced(slots_due, posts, slots):
 """How many of the day's posts may be out by now: fewer posts than slots are spread over the whole day, the evening
 included, instead of leaving one after the other in the morning. Never more than the slots already due."""
 if not 0 < posts < slots: return slots_due
 return sum(leaves(k, posts, slots) < slots_due for k in range(posts))

def leaves(k, posts, slots):
 """The slot (from 0) at which post k (from 0) of a day leaves."""
 return int((k + 0.5) * slots / posts) if posts < slots else k

def planned(items, brand, channel, day, state):
 """The posts of a day that go out on a channel: those already out and those that still may."""
 return sum(x['brand'] == brand and x['date'] == day and (bool(state.get(x['id'] + ':' + channel)) or
            (x.get('kind') == 'reel' if video_only(channel, day) else channel != 'pinterest' or x.get('kind') != 'reel')) for x in items)

def slots_due(now, brand, channel, items, state):
 """The posts that may be out by now on one channel, before the daily cap of that channel."""
 local = local_now(now, brand)
 day = local.date().isoformat()
 if full(items, brand, channel, day, state):
  return paced(sum((local.hour, local.minute) >= place for place in half_hours(brand, day)), planned(items, brand, channel, day, state), FULL_MOST)
 due = target(now, brand)
 return due if day < VIDEO_FROM else paced(due, planned(items, brand, channel, day, state), len(post_hours(brand, day)))

def post_hours(brand, day=None):
 """The publishing hours of one account on one market day."""
 if brand == 'gms' and day and day >= GMS_MAX_FROM: return GMS_MAX_HOURS
 if brand in HOLIDAY_HOURS and day and HOLIDAY_FROM <= day <= HOLIDAY_TO: return (EVERY_HOUR if day >= EVERY_HOUR_FROM else HOLIDAY_HOURS)[brand]
 if brand in AFTER_HOURS and day and day > HOLIDAY_TO: return AFTER_HOURS[brand]
 if brand == 'sin' and day and day >= TRIPLE_FROM: return TRIPLE_SIN_HOURS
 return CADENCE_HOURS[brand] if day and day >= CADENCE_FROM else POST_HOURS[brand]
EU_CRON = '58 6-22 3-5 11 *'  # accepted only for older queued workflow events
SP_CRON = '47 9-23 * * *'  # 09:47-23:47 Madrid
SIN_CRON = '23 8-23 * * *'  # 08:23-23:23 Paris
FB_RECOVERY_CRON = '7,27,37,47,57 6-15 3 11 *'  # owner-authorized 3 November recovery only
GMS_CRON = '17 8-23 * * *'  # 08:17-23:17 Singapore, including recovery checks
WATCHDOG_CRON = '41 0-23 * * *'  # Independent UTC recovery; target() always uses each market's own clock.
QUEUE_DAYS = frozenset(('2026-11-03', '2026-11-04', '2026-11-05'))
STOP_SIGNALS = ('blocked', 'limit', 'spam', 'restricted', 'temporarily', 'too soon', 'quota')

def timezone_for(brand):
 return {'gms': SINGAPORE, 'sp': ZoneInfo('Europe/Madrid'), 'sin': TZ}[brand]

MINUTE = {'gms': 17, 'sp': 47, 'sin': 23}

def local_now(now, brand):
 if now.tzinfo is None:
  raise ValueError('An aware timestamp is required')
 return now.astimezone(timezone_for(brand))

def target(now, brand='sp'):
 local = local_now(now, brand)
 minute = MINUTE[brand]
 hours = {'gms':GMS_HOURS,'sp':HOURS,'sin':SIN_HOURS}[brand]
 # Owner, 4 December 2026: at most 2 posts a day per account, the best ones, optimised daily: one at lunch, one in
 # the evening (each market's own clock). Reels go first (next_item), so a day publishes its two best items.
 hours = post_hours(brand, local.date().isoformat())
 return sum((local.hour, local.minute) >= (hour, minute) for hour in hours)

def selected_brands(cron='', requested='all'):
 if cron:
  if cron in (WATCHDOG_CRON, '41 * * * *'): return ('sp', 'sin', 'gms')
  if cron == EU_CRON: return ('sp', 'sin')
  if cron == SP_CRON: return ('sp',)
  if cron == SIN_CRON: return ('sin',)
  if cron in (GMS_CRON, FB_RECOVERY_CRON): return ('gms',)
  raise ValueError('Unknown cloud schedule; refusing to publish')
 if requested == 'all': return ('sp', 'sin', 'gms')
 if requested in ('sp', 'sin', 'gms'): return (requested,)
 raise ValueError('Unknown brand')

def youtube_title(title): return (title[:62]+' | goodmessagestudio.com #Shorts')[:100]
def seen(item, channel, posts):
 wanted = youtube_title(item['title']) if channel == 'youtube' else item['title']
 return next((p for p in posts if p['title'] == wanted), None)
def count_today(posts, now, brand='sp'):
 day = local_now(now, brand).date()
 zone = timezone_for(brand)
 return sum(dt.datetime.fromisoformat(p['stamp'].replace('Z','+00:00')).astimezone(zone).date() == day for p in posts if p.get('stamp'))
def next_item(items, brand, channel, day, state):
 ordered = sorted(items, key=lambda x: (x.get('kind') != 'reel', x.get('publish_order', x.get('slot', 0))))   # reels first (owner, 4 December)
 if day and day >= CADENCE_FROM:
  # Owner, 12 December: Reels and carousels alternate through the day, a Reel first (R, C, R, C, R, R...).
  mine = [x for x in items if x['brand'] == brand and x['date'] == day]
  order = lambda x: x.get('publish_order', x.get('slot', 0))
  reels = sorted((x for x in mine if x.get('kind') == 'reel'), key=order)
  others = [] if video_only(channel, day) else sorted((x for x in mine if x.get('kind') != 'reel'), key=order)
  ordered = []
  while reels or others:
   if reels: ordered.append(reels.pop(0))
   if others: ordered.append(others.pop(0))
 return next((x for x in ordered if x['brand'] == brand and x['date'] == day and not state.get(x['id']+':'+channel)), None)
def strangers(item):
 """A Reel for people who do not follow the account: it is known by its slot, on a day when that lane is open. Since the lane is closed (30
 December 2026) the slots from 21 of a later day belong to the profile like the others."""
 if item.get('slot', 0) < STRANGERS_SLOT or item.get('brand') not in STRANGERS_BRANDS: return False
 return item.get('date', '') < FULL_FROM or strangers_cap(item['brand'], item['date']) > 0

def in_play(item, state, today=None):
 """Whether a run needs the films of this item (days_in_play.py): the days around today, a date of UTC, and the line that waits."""
 today = today or dt.datetime.now(dt.timezone.utc).date()
 if not item.get('date'): return True
 if today - dt.timedelta(days=2) <= dt.date.fromisoformat(item['date']) <= today + dt.timedelta(days=1): return True
 return strangers(item) and item['date'] <= today.isoformat() and not state.get(item['id'] + ':ig')

def lane(items, to_strangers):
 return [x for x in items if strangers(x) == to_strangers]

def lane_posts(posts, items, to_strangers):
 """What an account's history says about one lane only: a Reel for strangers is known by its title."""
 names = {x['title'] for x in items if strangers(x)}
 return [p for p in posts if (p['title'] in names) == to_strangers]

def strangers_cap(brand, day):
 """How many Reels a day go to strangers."""
 return next((n for since, n in reversed(STRANGERS_STEPS) if day >= since), 0) if brand in STRANGERS_BRANDS else 0

def strangers_line(items, brand, channel, day, state):
 """Those still waiting, the oldest first; a Reel dated in the future waits for its day."""
 return sorted((x for x in items if strangers(x) and x['brand'] == brand and x['date'] <= day and not state.get(x['id'] + ':' + channel)), key=lambda x: (x['date'], x['slot']))

def strangers_sent(state, tag, day):
 """How many left today, by our own receipts: the history of the account may not show them."""
 when, _, n = state.get('strangers_sent:' + tag, '').partition(' ')
 return int(n) if when == day else 0

def strangers_due(now, brand, sent, waiting):
 """How many may be out by now: the day's number, spread from the morning to the night like the others."""
 local = local_now(now, brand)
 hours = sum((local.hour, local.minute) >= (h, MINUTE[brand]) for h in STRANGERS_HOURS)
 if not strangers_cap(brand, local.date().isoformat()): return 0      # the lane is closed on that day
 if rush(brand, 'ig', local.date().isoformat()): return min(strangers_cap(brand, local.date().isoformat()), sent + waiting)
 return paced(hours, min(strangers_cap(brand, local.date().isoformat()), sent + waiting), len(STRANGERS_HOURS)) if sent + waiting else 0

def strangers_rest(state, tag, now):
 """True for a day after a refusal."""
 since = state.get('strangers_off:' + tag)
 return bool(since) and (now - dt.datetime.fromisoformat(since)).total_seconds() < 24 * 3600

def gap_ok(posts, now, minutes):
 stamps = [dt.datetime.fromisoformat(p['stamp'].replace('Z','+00:00')) for p in posts if p.get('stamp')]
 return not stamps or (now-max(stamps)).total_seconds() >= minutes*60

def parse_ig_history(text):
 import re
 rows=[]
 for line in text.splitlines():
  if re.match(r'\d{4}-\d\d-\d\dT',line):
   parts=line.split(None,1)
   rows.append(dict(stamp=parts[0],title=parts[1].strip() if len(parts)>1 else ''))
 return rows


def recovery_allowed(now):
 return local_now(now, 'gms').date().isoformat() == '2026-11-03'

def channel_plan(brand, cron='', recover=False):
 if cron == FB_RECOVERY_CRON: return ('facebook',)
 return ('ig',) if brand != 'gms' else ('ig','threads','youtube','facebook','pinterest')

THREADS_RESUME = '2026-11-16'

def daily_cap(channel, slots_due, day=None, brand=None):
 """Posts allowed so far today on one channel. Threads (owner, 7 and 13 November): Meta removed 9 posts
 as spam on 6-7 November, so Threads is paused until 16 November, then one post a day in the evening slot
 (about 24 hours apart, never the 20-hour minimum broken)."""
 # Owner, 4 December: target() now returns 0, 1 or 2. Old slot 7 would
 # disable Threads forever, and old Pinterest slots 2/5/8 skip lunch.
 if day is None or day >= '2026-12-04':
  # Owner, 4 December (later): GMS may post more on its own channels: three a day on Instagram, Facebook and
  # YouTube (lunch, afternoon, evening, Singapore). Threads stays at one in the evening (spam removals of
  # 6-7 November) and Pinterest at two. Other brands keep two.
  slots = len(post_hours(brand, day)) if brand in POST_HOURS else 2
  due = max(0, min(slots_due, slots))
  if brand == 'gms' and day and day >= GMS_MAX_FROM:
   return min(due, GMS_CHANNEL_CAPS.get(channel, due))
  if channel == 'threads':
   # Owner, 4 December: GMS Threads posts every slot from 5 December (videos and carousels, not just text).
   # Owner, 12 December: more slots for Reels, never more Threads: three a day at most (spam removals of November).
   if brand == 'gms' and day and day >= '2026-12-05': return min(due, 3)
   return int(due == slots)
  return min(due, 2) if channel == 'pinterest' else due
 if channel == 'threads':
  if day and day < THREADS_RESUME: return 0
  return 1 if slots_due >= 7 else 0
 # Pinterest (owner, 9 November, Standard access approved): three Pins a day, morning, afternoon, evening.
 if channel == 'pinterest': return sum(slots_due >= k for k in (2, 5, 8))
 return min(slots_due, 8)

SILENT_FROM = '2026-12-30'


def reel_tells_its_voice(meta, day):
    """Owner, 12 December 2026 (evening): every Reel has a voice. Owner, 30 December 2026 ("spunta AI content, trova il modo"): from that
    day a Reel may have none, told by real pictures with their own sound, music and a few words on the screen. It must say so in reel.json,
    "voiced": false with "voice": "none" (AUTOMATION_RULES.md, 0i): a file that forgot its voice is still refused."""
    return meta.get('voiced') is True or (meta.get('voiced') is False and meta.get('voice') == 'none' and day >= SILENT_FROM)


def daily_inventory_complete(items, day):
 """Keep old approved days; a new compact day needs a Reel and a carousel (GMS days may add a third item)."""
 if len({x['slot'] for x in items}) != len(items):return False
 items = lane(items, False)   # the lane for strangers is a line, not a part of the day
 # Owner, 26 December: videos only. A day needs Reels, a carousel is not asked for any more; the ceilings are the same.
 if day >= VIDEO_FROM:
  gms = bool(items) and all(x.get('brand') == 'gms' for x in items)
  most = FULL_MOST if FULL_FROM <= day <= HOLIDAY_TO else 20 if gms or day in RUSH_DAYS else min(map(len, AFTER_HOURS.values())) if day > HOLIDAY_TO else min(len(EVERY_HOUR[b]) for b in EVERY_HOUR) if day >= EVERY_HOUR_FROM else 8
  return 1 <= sum(x.get('kind') == 'reel' for x in items) and len(items) <= most
 if len(items) == 8:return True
 reels = sum(x.get('kind') == 'reel' for x in items)
 # Owner, 20 December: a GMS day may hold up to 20 items (15-20 posts a day), still at least one Reel and one carousel.
 if day >= GMS_MAX_FROM and items and all(x.get('brand') == 'gms' for x in items):
  return 2 <= len(items) <= 20 and 1 <= reels < len(items)
 # Owner, 22 December: up to eight in the holiday window, still at least one Reel and one carousel.
 if HOLIDAY_FROM <= day <= HOLIDAY_TO: return 2 <= len(items) <= 8 and 1 <= reels < len(items)
 # Owner, 12 December: from CADENCE_FROM a day holds 2 to 6 items, at least one Reel and one carousel.
 if day >= CADENCE_FROM: return 2 <= len(items) <= 6 and 1 <= reels < len(items)
 return day >= '2026-12-04' and len(items) in (2, 3) and 1 <= reels < len(items)

def attempt_limit(brand, channel, recover, now):
 # Explicit one-day exception requested by owner; Facebook never bypasses 60 minutes.
 return 8 if recover and recovery_allowed(now) and brand == 'gms' and channel != 'facebook' else 1


def count_known_posts(posts, now, brand, channel, items, state):
 """Include durable success receipts while the platform history is still catching up."""
 day=local_now(now,brand).date().isoformat()
 remote=[p for p in posts if (channel!='youtube' or p.get('visibility','public')=='public') and p.get('stamp') and dt.datetime.fromisoformat(p['stamp'].replace('Z','+00:00')).astimezone(timezone_for(brand)).date().isoformat()==day]
 remote_titles={p['title'] for p in remote}
 extra=0
 for item in items:
  if item['brand']!=brand or item['date']!=day:continue
  receipt=state.get(item['id']+':'+channel,'')
  if not receipt.startswith(('success:', 'confirmed remotely')):continue
  title=youtube_title(item['title']) if channel=='youtube' else item['title']
  if title not in remote_titles:extra+=1
 return len(remote)+extra


def held_age_hours(value, now):
 """Hours since a 'held:' publication attempt started, or None when the receipt has no start time."""
 import re
 m = re.search(r'started at (\S+?);', value or '')
 if not m: return None
 return (now - dt.datetime.fromisoformat(m.group(1))).total_seconds() / 3600
