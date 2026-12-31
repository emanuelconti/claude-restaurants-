# Film kit: a Reel like the ones people watch, from nothing to the queue

Owner, 26 December 2026: "Prendi i video che fanno più views, sempre, ogni giorno. Replica quelli, non quelli che fanno 0. E
ottimizzali." The rule is section 0 of `AUTOMATION_RULES.md`; the numbers and the models are in `performance/VIEWS.md`. This is the
workshop: 33 Reels were made with its first version on 26 December, and every command below was run from an empty folder that day.

One Reel takes one look for clips, one plan of 15 lines, two looks at the result. Make them in batches of 5 to 10.

**Every day, all three accounts: follow [EVERY_DAY.md](EVERY_DAY.md), one page from an empty folder to the queue, rewritten on 31 December 2026 (great real photographs, music, five short lines, no synthetic voice), with stories ready to be told. Its helpers: `sp_film`, `sin_film`, `gms_film` in plan.py, `sp_post`, `sin_post`, `gms_post` in captions.py, `photos.py`, `tools.py`. What follows here is the workshop behind it: films with real footage, voices, older formats.**

## A film without a voice (rule 0i, since 30 December 2026: this is the ordinary one)

Real pictures, their own sound or a piece of music, 25 to 45 words in all. No synthetic voice, so nothing to declare and no "AI content" label.

```python
from plan import film, H, P, T, V, W
film('sin-stayhome', 'sin', 'This rocket was built to stay home.', [
    T(0, 'This rocket was built|to *stay home.*', 2.5),      # the first line is there from the first frame; | starts a new line, *heavy*
    T(2.6, 'It burns lying down.', 4.7)],                    # one line at a time, always in the same place; at most about 3 words a second
    [V(0, 'dmA', 1.0, .62, .5, 1.0, 1.05), V(2.5, 'dmB', .4, .56, .5)],
    17.4, voice='recording',                                 # only when real people are heard; otherwise leave it out
    sound=[H('dmA', .6, 6.5, 0)])                            # the real sound of the clip, from second to second, and when it comes in
# or, with music instead of the real sound:  track=281, start=17.8, gain=.8   (a number of mixkit.co/free-stock-music; downloaded by itself)
```

- `cut` keeps the sound of a NASA film; `TALL=1920 ... cut` takes the 4K file (slower: in the background). Start a shot half a second after a cut of the original.
- The piece of music must open exactly on the best picture: read where it opens, then `start = opening - second of the picture`.
- White sky behind the words: `grade='sky'`, or `style='ink'` (nearly black letters); crowds, palms, machines behind them: `style='deep'`.
- No footage of the place or of the thing? Great real photographs, each with a slow moving frame: `P(2.4, 'name', [[0, .5, .5, 1.0], [2.5, .5, .5, 1.12]])`,
  one every 2.3 to 2.6 seconds, tight on the subject in the first frame. `photos.py` finds them, fetches them by id and adds empty sky above so that
  the words cover nothing; which ones are free: `editorial/real-footage/GREAT_PHOTOS.md`. Fact, picture and place must be the same place.
- `post` writes by itself what reel.json says of the voice: "none", "recording", or the synthetic one, declared. Nobody writes it by hand.
- What makes it exceptional: the thing itself, very close, already moving in the first frame; one true fact that sounds impossible; a last line that surprises.

## Every day, in this order

1. `git fetch`, then `performance/VIEWS.md` (views, from the owner's screenshots), `performance/OPTIMISATION.md` (likes, every hour) and the
   last `editorial/optimisation-<date>.md`. **Which video won? Make three new versions of it: same skeleton, other subject, other clips.**
   Never a third version of something that stayed under 100 views.
2. `photo_desk.py days` shows the days with few Reels; claim brand, day and slots in one row of `VIDEO_FILM_TASKS.md`, push, then work.
3. Make the Reels (below), queue them, note the clips in `editorial/real-footage/FOOTAGE.md`, push.
4. Write in `editorial/optimisation-<date>.md` which winner was copied and in which Reels.

## Setup, half a minute

After sections 0 and 1 of `editor-kit/README.md`:

```bash
export FILM=/tmp/film                          # the workspace: clips, plans, results. Nothing of it goes in the repository
F="$P editor-kit/film/film.py"                 # from social-cloud-backup; $P is the python of section 0
$F setup                                       # adds what is missing (edge-tts, soundfile, fonts)
$F                                             # every command in one page
```

## 1. The idea

| Account | The first line | What happens |
|---|---|---|
| Sowld (snake, 1,550 views) | "This X was built to ..." with an end nobody expects: to be broken, to escape a rocket, to leave work fast | A real strange machine, one true fact a line, each bigger than the last; the last line names somebody ("Send this to whoever sits on their suitcase.") |
| SocialPerks (salad, 977) | A sentence everybody has heard: “I only had a salad.”, “Just a trim.”, “Last one!” | What really happened, in lines of two to five words; the end sends it to the person it is about |
| Good Message Studio (225, 117 and 197) | "How to spot a friend for life", "If your friend ...", or a sentence of hers: “I won't text him tonight.” | Three small true scenes, close faces, one thing to do for her; "Send this to her." |

Search the titles of `queue.json` first: the same joke twice in a month is a wasted day. Facts: read them on the source (a web search limited to
nasa.gov works), write numbers a child understands ("400 metres of wire"), and name the source in the caption. Never a price, a percentage or a trial of
ours; never "bring a friend"; Sowld never says it has customers or working robots.

**Since the night of 26 December the first model for all three accounts is another one** (section 0b of `AUTOMATION_RULES.md`, formats 19 and 20 of
`../VIRAL_FORMATS.md`): "This <thing on the screen> was built to <what nobody expects>.", after the hole that switches off gravity (almost 30,000 views in a day).
Pictures nobody has seen, almost no words on them, and an end where one can buy or ask. Models to open before planning:
`gravity.json` (Sowld), `paperwork.json` (SocialPerks: a real patent of 1876 on paper, then a needle), `gms-strangers.json` with `gms-strangers.scenes.json` (Good Message Studio: the hoodie is the story).

## 2. The clips: this decides the views

```bash
$F nasa "escape basket pad 39B" "rocket tank test failure"          # NASA library, for Sowld. Says when a film is already in FOOTAGE.md
$F fetch small a="<complete id>"  &&  $F look nasa/a-small.mp4 w/a.jpg 4    # the whole film on one picture
$F cut egC="<complete id>@8-60"                                     # those seconds in 1080p, ready
$F scan w/s 20 52000-53000  &&  $F series w/x 52083-52118           # Mixkit, for the other two: find a series, see the free ones
$F strip w/a.jpg 52083 52087 egC  &&  $F marks w/b.jpg 4 52083:1.2,3.0     # what happens in them; where the face is, for the crop
```

- **Frame 1 is a tight, bright close-up of the very thing the title names, already moving.** Not a landscape, not a wide shot, not a sky before the thing comes
  in. Look for this shot first: without it there is no Reel.
- 8 to 13 different shots; one series of Mixkit (same people, same light) for the whole story looks like a real film. The picture shows what the words say at that moment.
- `series` shows only clips with a 1080p file: that is the free licence. 403 is the Restricted licence, never to be used. Look for brands on cups, shirts, machines and
  screens; no face of a NASA employee close enough to be recognised, no printed text of theirs.
- A clip rests 20 days on the same account: `$F used <name>` tells, after the plan is written.

### Our own product at the end of every SocialPerks Reel (29 December 2026)

A true story, then the friend's phone while our invitation opens, then our page at work while the owner writes the empty hour. Both are ready in `ours/` (1080 x 1920, no sound) and the kit finds them by itself:

```python
from plan import ANDREW, ASK, L, S, V, gift, reel, site
say=[..., L('Your best client can let a friend in. On the evening you have empty.', pause=.5), L(ASK, pause=1.0)]
shots=[..., gift('say:7+1.8', 'cb'), *site(8, 'cb')]            # sentence 7: the invitation; sentence 8, the last: the page
```

- `gift(at, kind)`: `cb` cocktail bar, `gy` gym, `ho` hotel, `re` restaurant, `sa` salon, `sh` shop, `ta` tattoo studio, `we` spa. Seconds of the film: the finger taps at 1.43, the ribbon falls from 1.6, the gift comes out from 3.3, the card with the day and the hours is up at 5. Give it at least 2.4 seconds at speed 1.5.
- `site(n, kind)`: `cb`, `gy`, `ho`, `hs` hair salon, `re`, `sp` spa. 4 to 6 seconds, the address is always in sight.
- The place in the films is called "Your place": a test, never the name of a client. `ours/tools/` has the scripts that filmed them (they need the site running with a local database).

### Paper props on a real clip: `props/`

The first frame that stops people shows the thing the sentence says. When no clip shows it, put a small paper thing in a real one: `props/tags.py` (price tags on two glasses, one falls and a red discount takes its place) and
`props/card.py` (a card on a bar counter: a phone number struck out and written again, frame by frame). Real light, soft shadow, a slight blur; never a brand, never a real phone number (only 555 01xx).

**`props/paper.py` draws any paper by itself** (29 December, night): print, handwriting that appears letter by letter, a line that strikes it out, dots and lines of a drawing, a stamp that lands, a number that climbs. `Paper(width, ratio)`, then `.text() .write() .strike() .line() .link() .dot() .circle() .stamp() .change()`, then `.stand(x, base)` on a counter or `.lie(corners)` on a table, then `scene(NAME, seconds, clip, start, left, papers, speed=.5)`. The papers made so far are in `props/papers.py` (an invitation whose price climbs, a dinner card of 1950, two loyalty cards, a drawing of friends, a sum by hand, three stars struck out): `python3 editor-kit/film/props/papers.py inviteA`. Rules: the paper says the hook in one look, at most four lines, the figure in red; `hook_y=.13` above it; no logo, no real name of a shop on it.

**Drawings that move on the paper** (30 December): when no clip shows the thing, draw it. A row of films that all begin with written words looks like one film: at least every second one starts with a drawing that moves or with people in colour.

- `props/toon.py`: a card on which something happens (`Toon(width, ratio, show)`, then `put()` and `pop()` at every frame) and `Plate`, a card that fills up until there is no room (the shrimps that cost a restaurant 11 million).
- `props/things.py`: what is already drawn, ready to place: a red telephone that rings, popsicles, a vacuum cleaner with wings, cartons, chocolates, a garden shed, a giraffe, a car of 1900. Add yours there.
- `props/worldmap.py`: a true map of any part of the world and something small that travels on it with its way behind it.
- `props/stories.py`: the papers of the stories told so far, to open and change. `print(paper.face(3))` as a picture before the whole scene: a word that touches the edge, or that something covers, is drawn again.
- A drawing lands on its word: `tools.py when NAME` says at which second every word is said.

**Small tools:** `python3 editor-kit/film/tools.py` prints them all: which clips an account may show today, which have the free file, contact sheets, voices asked again until they come, light copies, a lane of renders, the finished film at any second, loudness.

### The people of our hoodies, cut out, one or six times: `clones.py`

Free, nothing generated: the photos of our own shop, without their background, inside a real film. 25 people are ready (`videokit3d/people/`), only in colours on sale.

```bash
C="$P editor-kit/film/clones.py"; export CLIPS=$FILM/clips
$C people $FILM/w/people.jpg                                        # who there is, the size of each print, the sides where the photo ends
cp editorial/real-footage/gms-strangers.scenes.json $FILM/gms-<name>.scenes.json      # start from it: every trick is inside
$C all $FILM/gms-<name>.scenes.json $FILM/w/scenes.jpg 3            # three moments of every scene; it says when the end of a photo shows
$C all $FILM/gms-<name>.scenes.json                                 # the clips: clips/gms-<name>-A.mp4, -B.mp4 ... ten seconds each
```

- In the plan a scene is a clip like the others, without zoom: `V('say:3-0.05', 'gms-<name>-C', 0, z0=1, z1=1)`; its sounds (rain, thunder, pops): `sound=[dict(clip='gms-<name>-C.mp4', at='say:3-0.05', gain=.5, **{'from': 0, 'to': 2})]`.
- The print is the measure of everything: `x`, `y` where its middle goes, `print` how wide it is in the frame. The same three numbers in all the scenes of a quick
  sequence and the words stand still while the hoodies change.
- She stands still, the crowd behind runs (`"speed": 2`), out of focus (`"blur": 5` or 6): that is what makes it a film. Good crowds, free: 4332 (Times Square in the rain, by night), 4454 (long hall in Tokyo),
  4180 (Grand Central), 4401 (the big crossing from above), 4390 (station, trails of people), 2386 (yellow leaves).
- A photo ends at the thighs: put the print low (`y` .64 with `print` .43) or big, or somebody in front.
- A new hoodie photo: `cut_people.py` (the shop's own photos only).
- **The whole message must be on the back.** `stranger-rose` has its lines running off the side: never close, never alone. `stranger-lilac`, `stranger-black`, `stranger-light-blue`, `companion-mint` have the head cut by the photo: never as the only person. `stranger-navy` and the sweatshirts end at the hip: `y` .735 with `print` .5.

### People who disappear and come back, in a real shot: `vanish.py`

For SocialPerks above all: an hour that empties and fills up again is what we sell. The film must be shot with a camera that does not move at all, with people who stand apart.
`disappear.json` with `disappear.scenes.json` and `pilates.shot.json` is the example (a Pilates studio, three women; one goes, then the other two, then the place is empty, and it is the real place).

```bash
$P editor-kit/film/cut_people.py models                             # once, 1.2 GB
(nohup $P editor-kit/film/vanish.py prepare SHOT.json > $FILM/vanish.txt 2>&1 &)     # once for each clip, 15 minutes for 4 seconds of film: do the rest meanwhile
$P editor-kit/film/vanish.py play SCENE.json $FILM/w/v.jpg 12       # look, then the same with OUT.mp4
```

- Everybody has their own seconds: `"people": [[[0, 1.35]], [[0, 1.62]], [[0, 1.9]]]` empties the room in three beats, `[[[0, 9]], [[1.1, 9]], [[1.4, 9]]]` fills it. Each one makes its pop.
- Empty places of other kinds to look for: a salon, a bar counter, a row of treatment beds, tables on a terrace seen from above.

### Films of the past, sharp on a whole phone: `past.py`

For the true stories of SocialPerks and Good Message Studio (section 0d of `AUTOMATION_RULES.md`, format 21). An old film has 480 lines: blown up it is mud, so a small model draws it again at 1080x1920. It needs `pip install onnxruntime`; the model is in the repository (`videokit3d/models/enlarge.onnx`).

```bash
P="python3 social-cloud-backup/editor-kit/film/past.py"
$P find "airlift candy" "supermarket 1950"            # public domain on archive.org: id, year, rights, what they show
$P fetch airlift=ID                                   # the light copy, then film.py look / strip to read it
$P try w/t.jpg "a=ID@61.2@.6" "b=ID@4.5@.66"          # single frames, enlarged: the second and the x
$P cut "choc01=ID@59.5-61.2@.66>.68" "choc02=ID@4.3-5.6@.66" &   # 1080x1920, clips/choc01.mp4; one second of work a frame
```

- In the plan they are clips like the others (`V(at, 'choc01', 0, z1=1.04)`), already upright: `x` .5.
- Faces smaller than a thumb come out like masks: take a closer cut (`.6,.4,.6`) or another second. Read the enlarged frames, not the originals.
- An MPEG-2 copy (`.mpeg`) is better than the `.mp4` made from it, and `past.py` takes it by itself.
- What a Prelinger film says is already written: `https://archive.org/download/<id>/<id>.asr.srt`. Films of JPL that are not in the NASA library: open their page on `jpl.nasa.gov/videos/`, the file is in it (`cloudfront.net/media/...m4v`).
- On a title card or a face with little light raise nothing: a colour cast is corrected once on the cut clip (`ffmpeg -vf colorbalance`), as for the green shop of `bowl.json`.
- Films of science come as files in few lines too (PLOS: `journals.plos.org/plosone/article/file?type=supplementary&id=...`): download, then `cut name=/path/file.mov@...`; licence CC BY, authors in the caption.
- Tried and closed from here: pexels, pixabay, peerj, voyager.jpl.nasa.gov, Commons after a few requests. Coverr is full of generated clips.

### Our own site as a clip

The gift that opens on trysocialperks.com is a scene too: a phone-sized page in Chromium, time slowed down fifty times (`performance.now`, `requestAnimationFrame` and `Animation.setPlaybackRate`), one
screenshot after the other, then the frames at normal speed. The clip is `editorial/sources/2026-12-gifts/invitation-gym.mp4`.

### Old documents

A patent, a letter, a first photo in the public domain is worth ten stock clips: `$F paper edison1 patent.pdf 1 .02 .06 .885 .94` makes paper of a scan (Google Patents has the PDF of
every US patent), then `P('say:2-0.05', 'edison1', [[0, .52, .12, 1.4], [2.3, .29, .40, 2.5]])` travels on it. Read the document before saying what it is.

## 3. The plan

Copy the nearest one of `examples.py` into `$FILM/today.py` (what each helper does is at the top of `plan.py`), then:

```bash
$F plans today.py  &&  $F used sin-basket sp-lastone                # the specs, and the clips to change
$F voices sin-basket sp-lastone                                     # asked again by itself when the service drops
$F preview sin-basket sp-lastone                                    # up to five at once: read r/<name>/s.jpg, three pictures of every shot
```

- 12 to 17 seconds, about 3 words a second, a cut every 1.3 to 1.9 seconds: a sentence longer than 2 seconds gets two shots.
- One thing a sentence. Numbers are said in words and written in digits. The hook is written big, so its sentence has `show=False`.
- The profile shows only the middle of the cover: `hook_y` at most .61 with three lines, .68 with two, .70 with one, or .13 at the top. Choose the place that leaves the thing free.
- **Almost no captions** (26 December, night): in a plan a sentence without captions is said and not written. The hook, at most three words or numbers, the last line.
- Captions never on eyes, mouth or hands at work: `y=` moves the ones of a sentence.
- Dark clips: `grade='night'` or `'bright'`; faces in warm light: `'clean'`. An empty or dark shot is changed, not corrected.
- The voice is English, always; `"voiced": false` never on a Reel with a synthetic voice.

Look at every sheet with a stranger's eyes: does the first picture stop a thumb? Is each line true for the picture behind it? Correct, preview again.

### The "Explained" one, one a day for each account

Same kit, another way of telling (format 18 of `../VIRAL_FORMATS.md`): one question, 75 to 110 words, 14 to 17 shots, 25 to 40 seconds.

```python
reel('sin-joystick', 'sin', title='Can you drive a Mars rover with a joystick?', hook='Can you drive|a Mars rover|with a joystick?',
     caps_style='karaoke', caps_y=.66, hold=.5, say=[...], shots=[...])      # the whole line pale, the word being said in white
```

- From the night of 26 December without the pale line under every sentence: the question, up to three numbers or words, the last line.
- The first frame shows both halves of the question (`two()`: the rover above, the thumbs on the sticks below), and the first line does it: "You push forward."
- What no camera can film is drawn: `videokit3d/signal_scene.py` (a message that travels while a clock runs), with its sound. Scene of 27 December: `videokit3d/examples/signal-mars.json`.
- Every number read on the original source, the source in the caption. A study you could not open stays out.
- The end gives a line to send to one precise person.

## 4. The real thing and the queue

```bash
(nohup $F render sin-basket sp-lastone > $FILM/render.txt 2>&1 &)   # two at once, one to two minutes each; go on with the captions meanwhile
$F finals w/f.jpg sin-basket sp-lastone  &&  $F big w/big.jpg sin-basket 1     # cover and stills; one picture a second
$F post sin-basket 2027-01-02 6 check                               # the caption, in $FILM/posts.py: captions.py shows how
$F post sin-basket 2027-01-02 6 "Looked at the cover, the stills and every shot: no faces, no brands, facts read on nasa.gov"
```

`post` takes the place of a queued list by itself, never of a post already out, and refuses a name another Reel has. Then `FOOTAGE.md` (clips, dates, what to avoid), the row
of `VIDEO_FILM_TASKS.md`, the tests, `photo_desk.py sums`, `publish.sh` (section 6 of `editor-kit/README.md`; a failing test stops every post on every account).

## What went wrong, so that it does not happen twice

- An asteroid, a tank, a crane: the first cut always opened too far away. Zoom until the thing fills the picture.
- The same boom, the same doughnut joke, the same dog in two Reels made by two sessions on the same day: the claim and `used` exist for this.
- A plain copy of a stretch of film starts at another second than the one asked for: `cut` encodes it again on purpose.
- Twelve stills are not the Reel: on 26 December two faces of NASA employees and a caption on a mouth were not among them. Read the whole sheet, three
  pictures of every shot, before `post`. NASA people: from behind, their hands, their screens.
- She "sleeps" with her eyes open; the clock says 6:40 and the voice says seven: only the big pictures show it.
- One picture made of two (`two()`) cannot be one of the `frames` of the companion.
- A list with seven slides, replaced by a companion with five, leaves its last two behind: `photo_desk.py sums` calls them "not in queue.json" (28 and 29 December). Take them away with
  `git rm --sparse --cached queue/<brand>/<date>/carousel-<slot>/slide-0{6,7}.jpg` before `publish.sh`.
- The labels of `film.py look` can be 0.4 s early: a cover showed the shot before the right one. Look at `cover.jpg` of the finished Reel, and start 0.1 s after the cut.
