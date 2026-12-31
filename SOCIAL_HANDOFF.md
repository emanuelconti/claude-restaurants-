# State on 25 December 2026 (read this block first; where older text below disagrees, this block wins)

**The living rulebook is `AUTOMATION_RULES.md` at the root of branch `codex/social-cloud-backup`** (`git fetch origin codex/social-cloud-backup && git show FETCH_HEAD:AUTOMATION_RULES.md`), then the owner blocks at the top of `SOCIAL_MARKET_RULES.md` on the same branch. This file only says where to look and what changed.

| Account | Audience | Token variable |
|---|---|---|
| SocialPerks: Instagram **@trysocialperks** (was @socialperks.es), site **trysocialperks.com**, mail info@trysocialperks.com | people who go out in Spain, plus one post a day for venues, before dinner: 19:47 Madrid until 6 January, 17:47 from 7 January | `INSTAGRAM_ACCESS_TOKEN` |
| Good Message Studio: @goodmessage_studio and its other channels | women in Singapore, Australia, New Zealand, Hong Kong, Malaysia | `INSTAGRAM_TOKEN_SOWLD` |
| Sowld: **@sowld_robotics** (was @sincronia.live) | people curious about robots, founders | `INSTAGRAM_TOKEN_SINCRONIA` |

**Owner, 31 December 2026, evening: never off-topic, always the right buyer** (AUTOMATION_RULES.md 0k): every story must lead by itself to what the account sells; SocialPerks films need `moral=` (a friend told or invited, a gift, a quiet hour) or the kit refuses them. Corrected the same night: nine films had been called off-topic after reading only their captions; looked at, every one had its linking line, and seven are back in the queue (two wait in the reserve for other reasons). What was wrong were 22 captions that jumped from the story to the offer: they now have the sentence that ties them, `sp_post` refuses a caption without it, and `tools.py thread` shows the linking line of every queued film. A film is judged by the film, never by its caption; every Good Message Studio caption carries a hashtag of one of its five markets before the tag of who buys.

**Owner's decisions of 22 to 24 December**
- **Holidays, 22 December to 6 January, triple volume:** SocialPerks and Sowld up to 8 posts a day, Good Message Studio 16. From 7 January SocialPerks and Sowld go back to 6 by themselves (`policy.py`). Optimise every 3 to 4 hours.
- **Carousels:** each one solves a problem or gives something ("5 things that...", "8 signs..."): 3 to 8 points, each with its reason, the number in the title equal to the points. First replace the weak ones already queued, in the same slot, then add new days. Never empty a slot, never touch a published post. The tools refuse the rest.
- **Reels:** only real moving footage, or the daily "magic" Reel of `social-cloud-backup/flowkit`. No still-photo Reels, no empty paper backgrounds. The voice speaks English; Spanish only in written posts. Jokes and POV are Reels, not carousels.
- **Nothing waits for the owner** and he gets no messages, except when a network blocks an account or a login expires.
- **What SocialPerks sells** (section 6 of `AUTOMATION_RULES.md`): the venue sells its own gifts, the customer pays the venue at once, we take 10% of the gifts sold, 290 euro at the start as an advance on that 10%, trying is free. Older prices and promises are cancelled.

**What is ready, 25 December 09:55 UTC**
- **SocialPerks and Sowld, 25 December to 7 January:** no old one-line carousel is left (`content_review.py todo` finds nothing). All 120, 64 and 56, are lists that give something, made and looked at slide by slide (rows 92, 93, 95, 96, 97 and 100 of `VIDEO_FILM_TASKS.md`; pull requests #115 to #126 and #130 to #133). Titles, photos and sources are in `editor-kit/days/`. The Reels of those days are real footage.
- **From 8 January on nothing is queued yet.** "Editor social" adds the next date by itself as soon as fewer than 14 days are left, so 8 January arrives on the 26th. From 7 January the posts say birthdays and "gracias", not Reyes.
- **Good Message Studio:** 16 a day until 28 December, 29 December from slot 5 on to fill, by its own task (rows 98, 99, 102).

- **The way to make a day changed on 25 December (row 103, pull request #135).** `social-cloud-backup/editor-kit/README.md` is new: from an empty folder to the push, tried command by command in a new clone. With it, `editor-kit/photo_desk.py` (what is missing, where a photo was used, candidates on one sheet, points already said, the hour of each post, the last check before a push) and `editor-kit/PHOTOS.md` (about 600 photos already looked at, by subject, and those never to use). Start there for 8 January and after.

**How a session works without stepping on another one**
1. Read the last rows of `social-cloud-backup/VIDEO_FILM_TASKS.md`, claim brand, day and slots in one row, push it (branch `claude/<topic>`, pull request into `codex/social-cloud-backup`, merge commit), then work. A claim older than 24 hours without a commit is free.
2. The guide with every command is `social-cloud-backup/editor-kit/README.md`. Photo posts for SocialPerks and Sowld: `editor-kit/europe_photo_item.py` (`check`, `render`, look at every slide twice, then `replace` for a slot that exists or `queue` for a new one). Good Message Studio: `gms_photo_item.py`. Real-footage Reels: `videokit3d/clipreel.py`. `python3 social-cloud-backup/content_review.py todo sp` (or `sin`, `gms`) lists what is still old.
3. Before pushing run every test in an environment that has only pillow, numpy, certifi and ffmpeg: one failing test stops all accounts.
4. Never publish by hand: GitHub Actions publishes from that branch. Never clone the whole repository (over 4 GB), and never run `git ls-tree -l` in a small clone: it downloads everything.

**Things learned**
- **A slot number is not an hour.** The publisher alternates Reels and carousels, a Reel first; inside each kind the order is `publish_order`, else `slot`. Two posts in a row never use the same text box (white, black, bare). `photo_desk.py order sp <day>` prints the hours; on 7 January it showed the venue post at 22:47, now 17:47.
- After every branch switch in a sparse clone `queue/` is empty. `europe_photo_item.py` now reads the missing posts from git by itself (PR #122); the other two tools still need the `carousel.json` and `reel.json` files of the weeks around yours.
- Open the primary source of every fact, not only the search summary. Dropped because no page confirmed them: Hubble's software used on mammograms, the weight of the Fukushima sample, the 36 seconds of the bells of Puerta del Sol, hospital robots with UV light.
- Some Pexels photos answer 404 as `.jpeg` and exist as `.png`; the numbers next to a good photo are often the same shoot. Pexels search pages can be read by a `web-fetch` agent. Words never on a face, on hands at work or on the subject, no third-party logo on a cover, no readable name of a real venue in a post about bad signs.
- **Views cannot be read with today's logins, by any route.** On 25 December the public counter of Business Discovery (`view_count`) was tried once per account: same answer as the insights, "(#10) Application does not have permission". Do not look for another way.

**Numbers, 25 December 08:44 UTC** (`performance/OPTIMISATION.md`, rewritten every 4 hours): followers SocialPerks 1055, Good Message Studio 20, Sowld 13, unchanged since 22 December. Median likes, comments and shares per post: 0 on every account. Best: the SocialPerks Reel "I only had a salad" (12) and the Sowld Reel on the snake robot (6), both real footage. Nothing is viral yet; the first useful lists of SocialPerks and Sowld go out on 25 December, so they have no numbers yet.

**Only the owner can do:** renew the three Instagram logins with the `instagram_manage_insights` permission (without it no session can see views, so we optimise almost blind), and look at Settings, Account status, in the app for each account.

---

> Current owner instruction, 3 November 2026: read SOCIAL_MARKET_RULES.md and SOCIAL_CLOUD_RUNBOOK.md FIRST. The cloud is the sole standing publisher, also after Thursday. Chrome Claude is primary editor; Safari Claude is backup editor only. Each brand has its own audience and market calendar; GMS is English, women in Singapore AND Australia since 28 November 2026 (see the top of the GMS section in SOCIAL_MARKET_RULES.md: no Australia shipping claims until the shop ships there; vary the site photos), calendar Asia/Singapore. Older schedules and channel lists below are historical.

# Social accounts: shared handoff (read this before touching any of them)

For every Claude, Codex or person who works on @socialperks.es, Good Message Studio (@goodmessage_studio, formerly @sowld.ai, and its Facebook Page) or @sincronia.live. Last updated 2 November 2026 (10 a day). The owner is Emanuel; everything below is his decision unless marked otherwise. Keep this file current when something changes.

## Animated voiced Reels, paper layout (owner, 13 December 2026)

"Anche cose più animate e con voce così": the owner sent a tutorial Reel (kinetic words on a paper background, voice, cards popping in). Built as `videokit3d/voicepaper.html`, used by `voicestory.py` with `"layout": "paper"` (codex/social-cloud-backup, PR #38). First story `stories/sp-tupperware-paper.json` (SocialPerks, Andrew voice, 30 s), checked and sent to the owner; queueing it is row 19 of `social-cloud-backup/VIDEO_FILM_TASKS.md`. Rule at the top of SOCIAL_MARKET_RULES.md: at least one paper Reel a day per account from 14 December, the numbers decide the mix, daily optimisation as before.

**Later on 13 December (owner):** Reels talk about everyday things people like and share, linked to the brand only at the end; never a how-to that teaches venues our method. Reels are split: Claude main account = SocialPerks (daily scheduled task "Reel con voce SocialPerks (stile carta)", 07:37 Madrid, fresh session), Claude second account = GMS, Codex = Sowld Reels and all carousels, anyone fills gaps from health.json. Model Reel: sp-2026-12-13-4 (why you pick the restaurant with the queue).

## Where things live

| Account | Branch | Folder | Token variable (Default environment) |
|---|---|---|---|
| @socialperks.es (Spanish, B2B: owners of cafés, restaurants, bars, gyms, salons, spas, hotels, shops) | `claude/socialperks-continuous-build-lgdgd6` | `social-video/` | `INSTAGRAM_ACCESS_TOKEN` |
| Good Message Studio, Instagram + Facebook Page (English, women 18 to 38 in Singapore, shop goodmessagestudio.com) | `claude/ricerche-automatiche-performance-x5pstt` | `sowld-social/` | `INSTAGRAM_TOKEN_SOWLD`; Facebook `FB_PAGE_TOKEN_GMS` (may be the owner's user token: `fb_publish.py` derives the Page token itself) and `FB_PAGE_ID_GMS` |
| @sincronia.live (English, founders and startups looking for funding) | `claude/graduate-deadlines-consulting-k8obxv` | `sincronia/social/` | `INSTAGRAM_TOKEN_SINCRONIA` (`SINCRONIA_IG_ID` holds a wrong value; the script falls back to the right id 17841404632479565 by itself) |

Each folder's `STYLE.md` is the brief (strategy, "Professional and unattackable" checklist, photos, layouts) and its `README.md` the commands. Good Message Studio also has `CHANNELS.md` (status of Threads, Pinterest, YouTube, TikTok).

## Rules that never change

- Never remove, lower or get around the limits in the scripts: **10 posts a day per account and per channel** (the owner, 2 November: we start from zero followers and must grow); **at least 60 minutes between two posts of the same account**, so never in a burst; at least 20 minutes between publishes on different accounts or channels. A routine run may publish up to 3 posts per account (2 for Good Message Studio), waiting 60 minutes between them. (31 October: a burst of posts got the Meta app blocked.)
- Any answer with blocked, limit, spam, restricted, temporarily or "too soon": stop, do not retry, report.
- Never print, log or commit a token or any part of one.
- Never publish a carousel in plain colours: the renderers stop when a photo is missing.
- Never post the same caption twice; scripts check the account first.
- Before a manual post, count the account's posts today on Instagram (`ig_publish.py --recent 60`).

## Look and content decisions (owner, 31 October to 2 November)

- **Covers:** no photo may open two of any 12 posts in a row (the profile grid shows 12). The renderer picks the cover from one fixed sequence per account; do not choose covers by hand.
- **Good Message Studio is premium:** openers are hero shots (the back with the printed message, real lifestyle) or typographic covers in DM Serif Display on a soft colour; never the plain front of a blank hoodie, never supplier images, never `gm-city.jpg` / `gm-studio.jpg` (the model looks AI-generated), never the balaclava photo or the "19" print. Serif headings in sentence case, no text boxes on photos, text never over the printed message. Slides alternate product card / words only / photo with text.
- **Reels (Good Message Studio, one a day at 12:17 Singapore):** always open on the typographic hook; real product photos only; original beat; `reel.py` + `reel_publish.py`.
- **Every Good Message Studio post leads to the shop:** Instagram captions say "link in bio" (bio link = goodmessagestudio.com); Facebook and Threads get "Shop now: https://goodmessagestudio.com" as a real link.
- **Facebook:** one swipeable link carousel (cards that open the shop), never a grid of small photos. Card images must be uploaded to the Page first (`fb_publish.py` does it): images left on the temporary hosts expire and the cards turn white (seen on 2 November).
- **SocialPerks:** B2B. One of the day's three is about running a place and ends with `"cta": "business"`; the others stay likeable everyday or owner-life topics.
- **Sincronia:** up to 10 posts a day, about funding readiness, grants vs equity, founder life. Never promise money or funding.
- Captions carry a searchable paragraph (`"caption"`) and 8 to 12 mixed hashtags, never the same block twice in a row; no engagement bait ("tag 3 friends").

## Scheduled routines (claude.ai/code/routines, Default environment)

**4 December 2026 (owner: "quando si blocca deve ripartire da solo"): every routine starts in a FRESH session each run.**
From 30 November to 3 December the chat that hosted most routines stalled and 98 runs piled up undone. Routines bound to one
chat die with it, so they now start a new session every time and take everything from git:
- Social editor: `Editor social: tre mercati (ogni giorno, sessione nuova)`, 00:13 UTC. Its whole workspace is rebuilt from
  `social-cloud-backup/editor-kit/` on codex/social-cloud-backup (`bootstrap.sh`, `README.md`; fonts and logos restored from
  the branches that track them, never committed under publishers/). Target: 4 future days per brand.
- New-venue alert (hourly, push), showcase of new Founding Partners (daily 19:13 Madrid), weekly Instagram report (Monday 9:41 Rome)
  and a daily `Controllo routine giornaliero` (12:31 Rome) that re-fires any routine that failed or did not run and checks the
  queue and the publisher.
- The six email routines (Vienna, associations and creators, Paris venues, ambassador-city venues, investors, marketing manager)
  need Gmail/Drive, which a fresh-session routine created by Claude cannot get. They run in a small dedicated chat,
  "Outreach email (routine)" (session_01YVrzGXQQLDizvuAeTpp8gY), and each run reads its full instructions from
  routines/email/<name>.txt on claude/socialperks-continuous-build-lgdgd6: change the instructions there, not in the routine.
  The daily check warns the owner if that chat stops running them.
- Gmail link rewriting (seen 9 November to 4 December): the Gmail connector turns every link and bare domain into a
  google.com/url redirect. Email routines test it on themselves first and, while it happens, send no link at all.

| Routine | When | What |
|---|---|---|
| Good Message Studio | 08:17, 10:17, 12:17 (reel), 15:17, 18:17, 21:17 Singapore | up to 2 posts per run, 60 min apart, to reach 10 a day: Instagram, then Facebook 20 min later (Threads when enabled) |
| Caroselli (principale) | 08:47, 12:47, 16:47, 20:47 Madrid | up to 3 posts per account per run, SocialPerks and Sincronia alternating 20 min apart, each account 60 min apart, to reach 10 a day each |
| Instagram backup | 23:41 Madrid | fills only what SocialPerks or Sincronia are missing |
| Recupero automatico ogni ora | hourly at :59 | **disabled** since 1 November 23:54 (not by the session that created it); ask the owner before turning it on |
| Controllo mattutino | 10:07 Madrid | token health for all accounts + authorization status of the other channels |
| Reminders | 16 November (15-day review, decide TikTok/Pinterest/Carousell); 15 January 2027 (renew the Facebook token before it loses data access on 30 January 2027) | |

## Other channels (Good Message Studio)

Threads, Pinterest, YouTube Shorts and TikTok scripts exist and are **OFF**: they need the owner's accounts, OAuth/audits and `GMS_<CHANNEL>_ENABLED=1`. Exact steps and variable names in `sowld-social/CHANNELS.md`. No channel counts as automatic until a real post went out on it. Carousell: decision on 16 November (account probably not registered).

## Known open points (2 November)

- Two Facebook posts of 1 November ("6 signs she is your soul sister", "5 gifts for the friend who always checks on you") show white cards; the owner deletes them by hand. Posts made before the fix of 2 November 09:15 may turn white too.
- Instagram API cannot delete posts; the owner deletes from the app.
- Sessions started by another session (not by the owner) may be stopped by the permission check and wait for the owner's "sì"; scheduled routines run on their own.


## 2 November 2026, afternoon: channels go out together (owner)

The owner removed the 20-minute gap between different channels of the same account: Instagram, Facebook, Threads, Pinterest and TikTok now go out one right after the other (CROSS_GAP = 0 in sowld-social/channel_guard.py). Still unchanged: 60 minutes between two posts on the same channel, 10 a day per channel, stop without retry on blocked/limit/spam/restricted/temporarily/too soon.

## Learning from results (owner, 2 November 2026)

Every account has a PERFORMANCE.md in its folder (sowld-social/, social-video/, sincronia/social/), written once a day by the routine "Ottimizzazione giornaliera". Every publishing routine reads it before choosing topics: more of what got likes, comments, saves and shares; less of the topics people ignored; competitor ideas adapted, never copied. Instagram, Facebook and Threads give these numbers through their APIs; Pinterest and TikTok only once their access is approved.


## 2 November 2026, evening: ONE routine, 3 runs a day (owner: usage limit almost gone)

Only the routine "SOCIAL UNICA" publishes now: 07:43, 13:43, 19:43 Madrid, all three accounts in the same run, about 5 posts a day per account (2 + 2 + 1), every channel of an account right after the other (Instagram, Facebook, Threads, Pinterest, TikTok). The 07:43 run also starts with the Good Message Studio reel and writes a short PERFORMANCE.md per account. All the other publishing, backup, optimisation and check routines are OFF. Any other Claude: do not create new routines or extra runs; keep work short and cheap; script limits stay (10/day, 60 min per channel).

Update (owner, 2 Nov evening): no 60-minute wait on Instagram, Threads (MIN_GAP = 0). Only Facebook keeps 60 minutes between Page posts. Daily caps unchanged.


## CONTEXT RULE FOR EVERY IMAGE (owner, 2 November 2026, very important; for every Claude and for Codex)

Every photo must show exactly what its slide talks about, for that account audience. A post about where to eat shows food, a table, a restaurant; never a bicycle, a random street, an object with no link to the text. SocialPerks: cafés, restaurants, bars, gyms, salons, spas, hotels, shops, owners at work. Sincronia: founders at work, desks, meetings, money/pitch scenes. Good Message Studio: only the message hoodies and real life scenes that match the line. Before publishing, look at EVERY slide image (not only the cover) and ask: does this photo obviously belong to this sentence? If not, change the photo or do not publish. A photo that does not fit is worse than no post.


## Lessons of 2 November 2026, evening (owner) — read before every run

- YouTube (Good Message Studio only): Shorts are ALWAYS public. Links in a Short description are not clickable: the description says "Shop now: goodmessagestudio.com (tap the link on our channel page)", the title ends with "| goodmessagestudio.com", and every reel/slideshow end card shows goodmessagestudio.com and "link in bio". Quality must be sharp: slideshows are encoded at 1080x1920, lanczos, crf 16 (YouTube shows low resolution for a few minutes while it processes HD; that is normal).
- Facebook link carousel is now right (verified): 5 cards, each a real message hoodie with photo, name and "Shop now at goodmessagestudio.com · price". Plain hoodies, caps, tees are never used.
- Always keep the target in mind (GMS: women in Singapore; SocialPerks: owners of venues in Spain; Sincronia: founders seeking funding) and optimise from PERFORMANCE.md (more of what gets likes/saves, less of what is ignored).
- Only one routine runs ("SOCIAL UNICA", 07:43/13:43/19:43 Madrid). Any Claude or Codex: you do not need to create routines; just read this file.


## TOP PRIORITY (owner, 2 November 2026): publishing must NEVER stop

If one channel fails, the others go on. Every morning (07:43 run) all tokens are checked; anything broken or expiring within 10 days goes in the FIRST line of the report (push notification) with the exact fix. Known expiries: Pinterest refresh token ~1 Jan 2027 (reminder 27 Dec); Threads token ~1 Jan 2027 (reminder 27 Dec); Facebook user token 30 Jan 2027 (reminder 15 Jan); Instagram long-lived tokens ~60 days; TikTok refresh 365 days; YouTube app in Production (refresh token does not expire unless revoked). New tokens can only be saved in the environment by the owner: any Claude or Codex prepares the exact link/steps immediately, never stops the other channels.

Token alarm: routine "ALLARME TOKEN social" (07:11 Madrid daily, push + EMAIL to the owner) runs sowld-social/token_keepalive.py and every --check-token. Instagram tokens are Facebook-login (EAA) tokens: they cannot be renewed in place. Threads gives a NEW value on refresh, so it must be saved by the owner. Any Claude/Codex that sees a broken token: tell the owner at once with the exact link/steps; never stop the other channels.

SocialPerks: written topics must include "point_sets" (one photo set per point). See social-video/STYLE.md.


## 4 November 2026 (owner): MORE REELS + premium carousels, all three Instagram profiles

- REELS: 3-4 Reels a day on EVERY Instagram profile, besides the 8 carousels. Tool: carousel_reel.py in each account folder: render a carousel made FOR the Reel (new topic, own slot, strong hook on the first slide), then `python3 carousel_reel.py --date <today> --slot <n> --publish --token-env <account token>`. Vertical 1080x1920, slow zoom, cross-fades, original synthesized music (never copyrighted tracks). Max 4 Reels/day per account (script cap); Instagram daily cap is now 13 posts. Look at one frame per slide before publishing. Good Message Studio: its daily reel.py reel counts as one of the 4.
- CAROUSELS must look like the ones the owner liked at the start: a cover that is a full-bleed REAL photo matching the topic, with a short bold title on it; clean inner slides; every photo obviously about its line; no strange objects, no random stock, no ugly or busy graphics. If a slide looks cheap, re-render or do not publish. Targeted always: GMS = women in Singapore, only message hoodies; SocialPerks = venue owners in Spain; Sincronia = founders seeking funding. These posts are our advertising: they must look like great ads.


## CONTENT DIRECTION (owner, 6 November 2026) — overrides older topic lists

People do not care about narrow, niche tips (e.g. "5 details to enjoy the bar without thinking about the photo"). Write about LIFE: everyday moments, motivation, encouragement, small wins, friendship, courage to start, keep going, be kind to yourself, enjoy the people around you. Human, warm, short lines people want to save and send to a friend. Then connect it naturally to us: SocialPerks = share the places you love with your friends and get rewarded / owners: your regulars are your best advertising (invite to join, link in bio); Good Message Studio = wear the message that keeps you going (message hoodies, link in bio). At least 8 posts out of 10 must be life/motivation first, product second. Reels especially: one strong motivating hook in the first second.

## Threads (owner, 7 November 2026)

Threads kept removing Good Message Studio posts as spam. The cloud publisher (codex/social-cloud-backup) now sends at most two Threads posts a day, at the lunch and evening slots, with the topic text only: no shop link, no hashtags, no repeated closing lines. Do not raise it or add the link back without the owner.
## THREADS SPAM WARNING (6 November 2026)

Threads removed a Good Message Studio post for spam ("actions at high volume"). Now: at most 3 Threads posts a day, at least 3 hours apart, NO link in the post text (link only in the profile bio), and only the strongest, most human topics go to Threads. Every Claude and Codex: never raise these, never post the same text on Threads twice, and if Threads or any platform warns about spam, lower the volume on that channel at once and tell the owner.

## Organic growth playbook (owner, 9 November 2026: zero views, zero sales; find a way)

Posting alone does not grow a new account. What the routines must do every run (GMS first, same logic for SocialPerks and Sincronia):
- Reels are the reach engine: 4 a day, first second = a human, motivating hook in big type; 7-15 s; loopable; on-screen text that people want to send to a friend ("send this to her"). Carousels are for saves.
- Shareable life lines (motivation, friendship, small wins), product only as the natural answer; 1 post in 5 may sell.
- Captions end with one question that invites a comment, and a "send this to..." line. Local hashtags (Singapore for GMS, Spanish cities for SocialPerks), 5-8, mixed sizes.
- Read PERFORMANCE.md every run and copy the format of the best post of the week (hook, length, cover type).
Growth the owner must do by hand (platform rules forbid automating likes, follows, comments, DMs): 15 minutes a day replying to comments, commenting on 10 local accounts, and sending the best Reel to friends and groups; gifting 1 hoodie a week to a Singapore micro-creator (2k-20k followers) in exchange for an honest post.


## Comments (owner, 9 November 2026: he cannot do it by hand)

Every run: `python3 comments.py --token-env <account token> --list`, then answer each real comment with `--reply <id> "text"`: warm, human, short, in the comment language, often with a question back; max 20 per run. Ignore and never answer spam/scam comments (e.g. "can we repost it, send me DM", promo pages, crypto). Only our own posts: never like, follow, comment or DM other accounts (forbidden automation).


## Free growth levers for SocialPerks (owner, 9 November 2026: no budget, no time, no site changes)

- Ride what Spain is talking about: at least 1 post in 3 about this week in Spain (Black Friday and Christmas season for bars and restaurants, "puente", Navidad, Reyes on 6 January, rebajas, the cold months when terraces empty, La Liga nights, Monday blues), warm and human, linked to "your regulars bring their friends".
- Search brings owners without followers: YouTube/Reel titles and captions use what owners search in Spanish ("cómo atraer clientes a mi bar", "marketing para restaurantes", "fidelizar clientes cafetería").
- Test and copy: every day one new Reel hook style; PERFORMANCE.md keeps the winner, the next days use it more.

## 3D Reels, every day (27 November 2026)

Every Reel is now made with `social-cloud-backup/videokit3d/reel3d.py` on codex/social-cloud-backup (owner, 26 November: videokit3d for every Reel and video). It turns a reviewed queue item into an 18.6 s vertical 3D Reel: the topic's reviewed photos float as framed panels over a lit sea, the camera flies between them on the beat, one short line at a time, bloom, brand end card, original music from `music3d.py`. Palette, layout, camera and music change per item. See the README in that folder. The GMS lunch Reel (slot 5) goes in the `reel/` folder without `reel_dir`; the other GMS Reels (1, 6, 7) are approved together, or the publisher's tests fail.

## Editors on two Claude accounts (owner, 9 November 2026)

GitHub Actions (branch codex/social-cloud-backup) publishes every channel, Pinterest included. One Claude account runs the primary editor routine, the other (Safari) must run the backup editor routine. If you are on the Safari account, read "Two editors, one on each Claude account" at the top of SOCIAL_MARKET_RULES.md on codex/social-cloud-backup and create the backup routine described there if it does not exist yet.

## 3D VIDEOS MADE WITH CODE, ON EVERY CHANNEL (owner, 27 November 2026) — overrides older video rules

The owner: new videos must look like the latest Y Combinator launch videos (Boat, YC F26): ultra-modern, soft pastel 3D worlds, cinematic camera, few words. We have few photos, so we build the images ourselves with code.

- **How:** `social-video/three3d/` (README there): a Three.js scene in one HTML file, rendered frame by frame with Playwright, ffmpeg. Free, no generator credits. Vertical 1080x1920, 8 to 15 seconds, captions large and short, the brand at the end. First scene: `socialperks-city.html` (padel court, café, tattoo studio, car park; a customer shares a link, new customers arrive, verified visit).
- **Which brands:** SocialPerks (owners of padel/sports centres, gyms, tattoo studios, car parks, salons, hotels; restaurants last; "customers who bring new customers", never "friends") and Good Message Studio (gifts and kind messages, Singapore, soft pastel). Sincronia when the budget allows.
- **Where:** every channel where the brand has an account, the same day: Instagram Reels, Facebook (Page Reels / video) and, as soon as they are enabled, YouTube Shorts and TikTok (Good Message Studio: `sowld-social/CHANNELS.md`; they stay OFF until the owner finishes the accounts and audits, so say what is missing instead of pretending they post).
- **Rhythm:** at least one 3D video a day per brand, replacing a carousel, never adding to the volume (1 to 2 posts a day in all).
- **Optimise every day** from likes, comments, shares and saves (`scripts/social/weekly_ig_report.py` logic, daily): keep the scene style, captions and hooks that get interactions, change one thing at a time, write the change in this file.
- **Never** a real brand, person or venue we do not have rights to; no logos of others; only our own words and colours.

## GMS: five markets (owner, 4 December 2026; for every Claude and for Codex)
Every GMS post on every channel, videos included, targets women 18-38 in Singapore, Australia, New Zealand, Hong Kong and Malaysia (shop policies cover all five since 4 December). Full rule: the FIVE MARKETS bullet in SOCIAL_MARKET_RULES.md.
- **Topics:** about half work everywhere; the rest rotate one local moment (Singapore, Sydney/Melbourne, Auckland, Hong Kong, Kuala Lumpur; December is summer in Australia and New Zealand).
- **Captions:** end with "Ships to Singapore, Australia, New Zealand, Hong Kong & Malaysia." before the hashtags; videos say "Ships to SG · AU · NZ · HK · MY".
- **Hashtags:** #goodmessagestudio #singapore #australia #newzealand #hongkong #malaysia plus a daily local pair (the publisher's market_caption() adds them); never "made in" tags.
- **Products:** include the 6 new message hoodies of 4 December; photos only from goodmessagestudio.com (store p2u3i4-wt), never the old store jkny4d-ig.
