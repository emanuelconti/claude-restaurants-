# Film kit: a Reel like the ones people watch, from nothing to the queue

Owner, 26 December 2026: "Prendi i video che fanno più views, sempre, ogni giorno. Replica quelli, non quelli che fanno 0. E
ottimizzali." The rule is section 0 of `AUTOMATION_RULES.md`; the numbers and the models are in `performance/VIEWS.md`. This is the
workshop: 33 Reels were made with its first version on 26 December, and every command below was run from an empty folder that day.

One Reel takes one look for clips, one plan of 15 lines, two looks at the result. Make them in batches of 5 to 10.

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
