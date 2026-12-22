# Editor kit: one new market day for SocialPerks, Sincronia and GMS

The daily social editor runs in a fresh cloud session every time (owner, 4
December 2026: routines must never depend on one session staying alive).
Everything it needs is in git: this folder, `videokit3d/`, `reelkit/`, the
publishers, and the fonts and logos listed in `assets.manifest` (restored from
the branches that track them).

## Current compact days, owner rules of 4 December

From the first missing date, prepare only two items for SocialPerks, two for
Sincronia and up to three for GMS, with a reviewed Reel and carousel mix.
The eight-topic commands and day files below are historical examples; do not
run their hard-coded eight-item loops unchanged for a new compact day. The
8 December editorial JSON blocks and queue entries are the current compact
examples. Render them with the same publisher carousel functions and bind
only actually inspected media. No automatic QA text is evidence of review.

For `story3d-4`, `--card-keys` and `--lead-card` can constrain **every** scene
to exact previously reviewed registry photos; an unselected catalogue image
cannot enter the mosaic. Check source photos against prior three-date media,
including visual duplicates with different file names. Registered photo
aliases are not new pictures. Keep current product-page price/currency
evidence and genuine scene/audio review before approval.

## 0. Workspace (2-4 minutes)

```bash
cd <repo> && git fetch origin codex/social-cloud-backup && git checkout -B codex/social-cloud-backup origin/codex/social-cloud-backup
bash social-cloud-backup/editor-kit/bootstrap.sh /tmp/edk
cd /tmp/edk
```

## 1. Which day is missing

A brand needs a new day when fewer than 4 market days from today (inclusive)
are in `social-cloud-backup/queue.json`. Add exactly ONE date, the earliest
date missing for any brand below 4; build only the brands missing that date.

## 2. Topics: write `spgen/dayDD.py`

Copy the newest file in `spgen/` (`day06.py` is the model) and change `D`,
the topics and the photo lists. Never reuse a title already in queue.json.

- **SP** (Spanish, Spain): 8 topics, alternating life (`False`) and venue
  business (`True`, with the https://www.trysocialperks.com/ link in the
  caption). Business niches, in this order (owner, 4 December 2026): independent
  salons (nails, lashes and brows, barbers, hairdressers) and tattoo studios, then
  gyms and boutique studios, padel for empty weekday hours; hotels, restaurants
  and cafés rarely. The business message: the venue pays only for customers who
  are really new, checked against its own client list, so never a regular; B2B
  and discreet ("<Venue> by SocialPerks"). No numbers or results invented. Each point's last field is its photo
  set (`life cafe city wellness restaurant beauty gym shop`). `SP_PH` picks
  photo numbers; match them to the topic (cafés 0 8 10 59 65 67 70, city 74,
  drinks 25, restaurants 11 13 15 17 21 22 23 24 26, beauty 27-34, wellness
  36 39 40 41, gym 42-45 60, shops 46-49).
- **SIN** (English, European founders, funding readiness, general guidance):
  8 topics, point sets `work life city`.
- **GMS** (English, women 18-38 in Singapore, Australia, New Zealand, Hong Kong
  and Malaysia; owner, 4 December 2026): 8 topics as `(title, hook, hashtags, points)`;
  about half work for every market (friendship, self-kindness, gifting), the rest
  rotate one local moment (Singapore, Sydney/Melbourne, Auckland, Hong Kong,
  Kuala Lumpur; December is summer in Australia and New Zealand); 2 product
  showcases a day (message hoodies, including the 6 new ones of 4 December), the
  rest life first. Hashtags: any topic tags you like; the publisher
  (carousels.market_caption) always adds #singapore #australia #newzealand
  #hongkong #malaysia plus a daily local pair, and the line "Ships to Singapore,
  Australia, New Zealand, Hong Kong & Malaysia." Never prices in a currency or
  delivery times the shop does not show, never #australianmade or "made in".
- No em dashes. Only brands missing the day: `NOGMS=1` leaves GMS out.

```bash
cd spgen
../pyenv/bin/python mkday.py topics dayDD.py          # must end "topics ok"
for b in sp sin gms; do ../pyenv/bin/python mkday.py render dayDD.py $b; done
for b in sp sin gms; do ../pyenv/bin/python sheet.py ../social/social-cloud-backup/queue $b 2026-MM-DD sheet-$b.jpg; done
```

Look at each `sheet-*.jpg` (one per brand). Every photo must fit its line; fix
the photo numbers and render that brand again if not.

## 3. Queue, GMS media, reels

```bash
sed 's/2026-12-06/2026-MM-DD/g' gmsqa-template.json > gmsqa-2026-MM-DD.json
../pyenv/bin/python mkday.py queue dayDD.py sp  "Every slide of the eight carousels visually inspected on contact sheets, <today>"
../pyenv/bin/python mkday.py queue dayDD.py sin "Every slide of the eight carousels visually inspected on contact sheets, <today>; founder preparation, general guidance only"
../pyenv/bin/python mkday.py queue dayDD.py gms "All seven slides visually inspected in contact sheets, <today>"
(cd ../social && SSL_CERT_FILE=${SSL_CERT_FILE:-} ../pyenv/bin/python social-cloud-backup/reelkit/fb_modern.py --ids gms-DAY-1,gms-DAY-4,gms-DAY-6 --cache /tmp/edk/cache/rk --sheets /tmp/edk/spgen/fb)
../pyenv/bin/python gms_media.py 2026-MM-DD
../pyenv/bin/python mkday.py queue dayDD.py gms "All seven slides visually inspected in contact sheets, <today>"
cd ../vk3 && ../pyenv/bin/python reel3d.py gms-DAY-1 gms-DAY-5 gms-DAY-6 gms-DAY-7 sp-DAY-1 sp-DAY-3 sp-DAY-5 sp-DAY-7 sin-DAY-1 sin-DAY-3 sin-DAY-5 sin-DAY-7
```

Reels take about a minute each: run them in the background. Look at the
contact sheets in `vk3/sheets/` (one combined image per brand), then bind:

```bash
cd ../social && B=social-cloud-backup
mkdir -p $B/editorial/qa-reels-DAY && cp /tmp/edk/vk3/sheets/*-DAY-*.jpg $B/editorial/qa-reels-DAY/
../pyenv/bin/python $B/reelkit/approve.py --ids gms-DAY-1,gms-DAY-5,gms-DAY-6,gms-DAY-7 --qa "Contact sheet of the videokit3d 3D Reel inspected <today>: hook readable from the first frame, real message-hoodie photos only, one short line per scene, shop end card correct;"
../pyenv/bin/python $B/reelkit/approve.py --ids sp-DAY-1,sp-DAY-3,sp-DAY-5,sp-DAY-7,sin-DAY-1,sin-DAY-3,sin-DAY-5,sin-DAY-7 --qa "Contact sheet of the videokit3d film-style Reel inspected <today>: hook readable from the first frame, one short line per scene, every photo is from its reviewed slides, brand end card correct;"
# Since 5 December 2026 reel3d.py renders SocialPerks and Sincronia in the film style (film9x16.html); see VIDEO_FILM_TASKS.md.
../pyenv/bin/python -m unittest discover -s $B -p 'test_*.py'
```

## 4. Publish

```bash
COMMIT_TRAILERS="<the session's Co-Authored-By and Claude-Session lines>" bash /tmp/edk/spgen/publish.sh "Social queue DAY: ..." \
  $B/queue.json $B/editorial/europe-DAY.txt $B/editorial/gms-DAY.txt $B/editorial/qa-reels-DAY $B/queue/sp/DAY $B/queue/sin/DAY $B/queue/gms/DAY
```

Commit `spgen/dayDD.py` into `editor-kit/days/` in the same push, so the next
run sees the newest model. Never commit `publishers/*/fonts` or
`publishers/*/assets`.
