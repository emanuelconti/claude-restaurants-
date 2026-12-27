# Editor kit: a day of SocialPerks and Sowld, from an empty folder

For any Claude or Codex session, with nothing in memory. Every command here was run from an empty folder on 25 December 2026, all
but the final push. Good Message Studio has its own tool: section 7.

**Reels of real footage, which is all that goes out now: `film/README.md`.** This file has the workspace, the queue and the push.

**These win over this file and over the prompt that started you:** `AUTOMATION_RULES.md` (who does what; section 6: what
SocialPerks says), then the blocks at the top of `SOCIAL_MARKET_RULES.md`, 26 December first (Reels like the two most watched). A prompt may still ask for
older things. What the owner wants now:

| | Now | No longer |
|---|---|---|
| Carousel | None. The publisher sends no list on Instagram, Facebook and YouTube since 26 December (`policy.VIDEO_FROM`): sections 2 and 3 stay only for the drawing of a Reel's companion | Lists, quizzes, jokes on photos: the app shows them at 0 to 15 views |
| Reel | Real moving footage, English voice, made like the two winners: 12 to 17 seconds, 8 shots or more, a cut every 1.3 to 1.9 seconds, about 3 words a second | Still photos, paper background, 3D scenes, Spanish synthetic voice |
| How many | Reels only, from 27 December: SocialPerks 4 a day, Good Message Studio 6, Sowld 6, none of them ordinary (section 0d of `AUTOMATION_RULES.md`). A day with fewer spreads them up to the evening by itself | Half lists |
| SocialPerks | @trysocialperks, trysocialperks.com, the idea only: the terms are being rewritten | @socialperks.es, any price, percentage or free trial ("10% of the gifts", "try it free") |

GitHub Actions publishes what `queue.json` holds. Never post by hand, never change a post that is already out.

## 0. Workspace (half a minute)

```bash
git clone -q --depth 30 --filter=blob:none --no-checkout -b codex/social-cloud-backup https://github.com/emanuelconti/claude-restaurants- soc && cd soc
git sparse-checkout set --no-cone '/*.md' '/.github/workflows/social-cloud-backup.yml' '/social-cloud-backup/*' '!/social-cloud-backup/queue/' '!/social-cloud-backup/editorial/sources/'
git checkout -q codex/social-cloud-backup
bash social-cloud-backup/editor-kit/bootstrap.sh fonts
python3 -m venv /tmp/v && /tmp/v/bin/pip install -q pillow numpy certifi       # draws the lists, and runs the tests as the publisher does
cd social-cloud-backup && P=/tmp/v/bin/python
```

This leaves the old slides on GitHub (the whole repository is over 4 GB); the tools fetch what they need. Never run `git ls-tree -l`
here: it downloads everything. The pictures of our gift, or the slides of a queued day, come with
`git -C .. sparse-checkout add /social-cloud-backup/editorial/sources/2026-12-gifts/` (or `/social-cloud-backup/queue/sp/2027-01-07/`).

## 1. What is missing, and the claim

```bash
$P editor-kit/photo_desk.py days                 # Reels of each day, from today, how many are missing and how many lists wait for one
tail -5 VIDEO_FILM_TASKS.md                      # who is working on what
```

Add one row at the end of `VIDEO_FILM_TASKS.md` (brand, date, slots, who, UTC time, "in progress") and push it before you draw
(section 6). First `photo_desk.py turns`: your own part needs no claim (section 3 of `AUTOMATION_RULES.md`). Outside it, never take a claimed slot; a claim holds at most 4 slots and is free after 3 hours without a commit. One date a run is enough.

## 2. A list that gives something

1. **Topic.** `performance/OPTIMISATION.md` says what worked; `VIRAL_FORMATS.md` has the formats (14 signs, 15 things, 16 steps, 17 mistakes).
   `$P editor-kit/photo_desk.py said sp 2026-12-25 2027-01-31` prints every title and point already used: do not repeat one.
   Test: what can the reader do after it? No answer, no post. SocialPerks: bars, food, friends, hair, gym, Barcelona, in Spanish (about one in
   three in English, for visitors). Sowld: robots, space, building hardware, always English. Look up every fact, and name the source in the caption.
2. **Photos, before the last word is written:** `editor-kit/PHOTOS.md` has about 600 already looked at, by subject. The photo shows what the words say.

   ```bash
   $P editor-kit/photo_desk.py used 9271980 4109907 PIA25217           # "free", or the posts that show it already
   $P editor-kit/photo_desk.py sheet /tmp/a.jpg 9271980 4109907 PIA25217   # look at it: a red mark each tenth of the width, for the crop
   $P editor-kit/photo_desk.py zoom /tmp/b.jpg 9271980:0,0,0.5,0.5     # brands, names, years and faces only show here
   ```

   More: `https://www.pexels.com/search/<word>/` with your page reader, or a web search limited to pexels.com; NASA: `photo_desk.py nasa "mars rover wheel"`,
   then `sizes` and `nasa <id>` for the official caption. No photo twice within 14 days on the same account (the tool refuses it).
3. **The spec.** Copy `editor-kit/days/day2027-01-04-06-replace.py` to `days/day<date>.py` and change `POSTS`; it writes one JSON a post. Rules the tool
   enforces: title at most 9 words, and its number is the number of points; thing at most 10 words, why at most 14; one photo for the cover, one a point, one for
   the last slide; caption at most 70 words before the hashtags, at most 5 hashtags, no dashes; `"gives"` and `"model"` filled in.
4. **Where the words sit** (slides are 1080x1350, `"text_y"` takes one number or one per slide). Never on a face, on hands at work or on the thing the slide is about.
   Part of the height the words cover, measured:

   | Lines of the thing + of the why | `"text_y": 0.03` | `"text_y": 0.8` |
   |---|---|---|
   | 1 + 1, or a cover of 2 lines | 0.04 to 0.24 | 0.73 to 0.92 |
   | 1 + 2 | 0.04 to 0.28 | 0.69 to 0.92 |
   | 2 + 1, or a cover of 3 lines | 0.04 to 0.33 | 0.63 to 0.92 |
   | 2 + 2 | 0.04 to 0.37 | 0.59 to 0.92 |

   - One line holds about 22 letters of the thing, number included (19 with `bare`), and 34 of the why. Choose the lines of the cover with `"cover": "5 rules for|driving on Mars"`.
   - `"box"`: `white`, `black` or `bare` (big white letters, dark edge). Never the same in two posts that leave one after the other.
   - `#crop=x0,y0,x1,y1` in fractions: a 3:2 photo keeps 0.533 of its width, 4:3 0.6, 16:9 0.45, a square 0.8; a tall 2:3 keeps 0.833 of its height.
5. **Draw, look, correct, draw, look again** (owner: "controlla almeno 2/3 volte ogni cosa"):

   ```bash
   $P editor-kit/europe_photo_item.py check  /tmp/specs/*.json
   $P editor-kit/europe_photo_item.py render /tmp/specs/*.json
   $P editor-kit/photo_desk.py look /tmp/look.jpg queue/sp/2027-01-08/carousel-2
   $P editor-kit/europe_photo_item.py queue "Every slide looked at twice on contact sheets, 26 December: words clear of faces" /tmp/specs/*.json
   ```

   For a slot that is already queued the last word is `replace` instead of `queue`. A changed caption needs a new `render` too.

## 3. The post for venues, one a day (SocialPerks)

One carousel speaks to whoever runs a bar, a restaurant, a salon or a gym: a list they can use today, and our gift on the cover or on the last slide
(`editorial/sources/2026-12-gifts/`, free ones in `PHOTOS.md`). It never teaches our own method. Words approved: "Tu cliente te paga en el momento y la otra
persona viene con todo pagado. Móntalo: trysocialperks.com". No price, percentage or free trial until section 6 of `AUTOMATION_RULES.md` says so: the tools refuse them.

It leaves before dinner: 19:47 until 6 January, **17:47 from 7 January**, when a day has six posts. A slot number is not an hour (Reels and carousels alternate, a
Reel first), so look, and if it is not the third carousel (until 6 January) or the second (from 7 January), give the carousels of that day a `"publish_order"` in `queue.json`:

```bash
$P editor-kit/photo_desk.py order sp 2027-01-08         # hour, kind, slot, box, title: also shows two equal boxes in a row
```

## 4. A Reel of real footage

`videokit3d/clipreel.py` cuts it; its first lines explain the spec. `editorial/real-footage/` holds the specs of every Reel so far, `FOOTAGE.md` the clips already
checked with their licence and their best seconds. `editor-kit/days/day2027-01-07.py` is a whole day, Reels and lists together.

```bash
python3 -m venv /tmp/vr && /tmp/vr/bin/pip install -q pillow numpy certifi edge-tts soundfile      # ffmpeg missing? bash install-media-tools.sh
export CLIPS=/tmp/clips && mkdir -p $CLIPS && curl -sfo $CLIPS/m42139.mp4 https://assets.mixkit.co/videos/42139/42139-1080.mp4
/tmp/vr/bin/python videokit3d/clipreel.py reel.json /tmp/reel --sheet          # three frames of every shot: look, fix
/tmp/vr/bin/python videokit3d/clipreel.py reel.json /tmp/reel --stills         # reel.mp4, cover.jpg, stills.jpg: look again
$P editor-kit/europe_photo_item.py render reel.post.json                       # its companion post, never published on its own
$P editor-kit/europe_photo_item.py reel "Stills and sound of the final cut checked, 26 December" reel.post.json /tmp/reel
```

Every shot shows what the voice says, the hook is readable in the first frame, no caption on a face. A synthetic voice is declared as AI by itself.
A queued Reel that needs a new cut goes back with the same two commands: it keeps its place, and one that is already out is refused.
**A Reel takes the slot of a queued list** (owner, 26 December) when its `.post.json` has the date and the slot of that list and `"instead_of": "<its exact title>"`:
the same two commands draw over the list and change the queue. The last list of a day leaves like the others.
**A strong Reel queued far away goes out earlier:** `$P editor-kit/move_reel.py sp-2027-01-07-5 sp-2026-12-30-4 "why, and what you looked at"`. The day it leaves keeps at
least one Reel; read its words first for a date or a day of the week that would be wrong on the new day.
Models: `salad.json` and `snake.json`. Their rhythm, and that of every other Reel with known views: `performance/VIEWS.md`.

## 5. When the tool says no

- "photo ... is already in ...": take another; `used` first saves the time.
- HTTP 403 or 404 from NASA: that size does not exist, `photo_desk.py sizes <id>` says which do. A photo of Pexels may exist only as `.png` (address `.png?auto=compress&fm=jpg&w=1600`).
- A photo cannot be used because an old post beside yours still shows it: draw that one first.
- `queue.json` in conflict after a merge: keep their file, then run `queue` or `replace` again for your posts only.
- A site that refuses you once: leave it, use another source.

## 6. Check and publish

```bash
cd .. && B=social-cloud-backup
$P -m unittest discover -s $B -p 'test_*.py'                                # one failing test stops every account
git add --sparse -A $B/queue/sp/2027-01-08 $B/queue/sin/2027-01-08 $B/queue.json
$P $B/editor-kit/photo_desk.py sums '(sp|sin)-2027-01-08-[1-8]'               # must end "0 wrong"; it replaces controller.py --validate in a small clone
COMMIT_TRAILERS="<the Co-Authored-By and Claude-Session lines of your session>" bash $B/editor-kit/publish.sh "Social queue 2027-01-08: ..." \
  $B/queue.json $B/queue/sp/2027-01-08 $B/queue/sin/2027-01-08 $B/VIDEO_FILM_TASKS.md $B/editor-kit/days/day2027-01-08.py $B/editor-kit/PHOTOS.md
git fetch -q origin codex/social-cloud-backup && $P $B/editor-kit/photo_desk.py sums '(sp|sin)-2027-01-08-[1-8]' FETCH_HEAD
```

`publish.sh` merges and never forces. If your session may push only `claude/` branches, open a pull request into `codex/social-cloud-backup` with `gh api` and merge it.
A Reel also needs its two specs (`$B/editorial/real-footage/<name>.json`, `<name>.post.json`) and its frames (`$B/editorial/sources/<date>/`) in the push.
Close your row of `VIDEO_FILM_TASKS.md` in the same push: what was made, what was looked at. New photos, good or bad, go into `PHOTOS.md`. Never commit
`publishers/*/fonts` or `publishers/*/assets`, never touch the receipts in `state.json`.

## 7. Good Message Studio

`editor-kit/gms_photo_item.py` (its first lines explain it): `cards <date>` lists the free photos, then `render`, look, `queue`. Lists of 3 to 5 points with `"layout": "list"`;
Reels with `clipreel.py` and `gms_photo_item.py reel`. Markets and excluded hoodies: `SOCIAL_MARKET_RULES.md`, FIVE MARKETS and EXCLUDED FROM POSTS AND ADS.

## 8. History, not to be used for new posts

`mkday.py`, `sheet.py`, `gms_media.py`, `viral_item.py`, `punch_reel.py`, `vk3/`, `days/day03.py` to `day13gms.py` and `bootstrap.sh /tmp/edk` made the typographic days of 4 to
19 December. Their guide is in git: `git log -- social-cloud-backup/editor-kit/README.md`.
