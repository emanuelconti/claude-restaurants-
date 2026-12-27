# drawkit: Reels drawn and animated from the first to the last frame

Owner, 26 December 2026, with @curiosita.lab in the picture (110K followers with 100 posts): "prendi anche spunto da questa pagina... video che portano a uno
scopo, non a caso, per ogni profilo... che fanno stare attaccati allo schermo, non troppo brevi, eccezionali". That page draws everything. The "Explained" Reels
made with real footage stay as they are (format 18); these are the drawn ones, for what no camera can film: the inside of a body, a feeling, an accident of 1966.

The first three, 27 December 2026: `scenes/mars` (Sowld, 28 December slot 8), `scenes/hairwash` (SocialPerks, 29 December slot 6), `scenes/lump` (Good Message
Studio, 29 December slot 15). In the statistics they are `drawn`, apart from `footage`: read them 48 hours after they are out, against the Explained of the same day.

```bash
P=<python with numpy pillow edge-tts certifi soundfile>          # python3 -m venv v && v/bin/pip install numpy pillow edge-tts certifi soundfile
$P drawkit.py time scenes/mars.json                              # the voice, and the second of every line
$P drawkit.py look scenes/mars.json out.jpg 18                   # eighteen even moments, in ten seconds
$P drawkit.py look scenes/mars.json out.jpg boil:0.5 brain/brain+0.1 14.3     # the moments you want
$P drawkit.py film scenes/mars.json <folder>                     # reel.mp4, cover.jpg, stills.jpg (10 minutes: run it in the background)
```

Then the post, from `editorial/drawn/<name>.post.json`: `europe_photo_item.py render`, look, `europe_photo_item.py reel "what was looked at" <post> <folder>`;
for Good Message Studio `gms_photo_item.py reel <post> <folder> "what was looked at"`. The post says `"scene": "drawn"`, `"engine"` and `"music"`.

## How a scene is made

- `scenes/<name>.json`: the sentences with an id, the noises, the music. `scenes/<name>.js`: `window.SCENE(t, times)` returns the SVG of second `t`. Nothing is
  remembered between two frames, so any frame can be drawn alone. `"parts"` loads the drawings shared with other Reels.
- **The voice comes first.** Every cut, every hit and every noise hangs on a word: `w('leak', 7)` in the drawing, `"leak/leaked+0.1"` in the sounds. Change a
  sentence and everything moves with it.
- `kit.js`: time (`tw`, `kf`, `spring`, `pulse`), shapes (`S` a smooth line through points, `sym` half a shape mirrored, `limb`, `tube`, `blob`), and `solid`, which gives a
  body its volume: a shade from one side and a light from the other, inside its edge. Without it everything looks like flat clip art.
- `cast.js`: a head with a face (eyes, brows, mouth, tears, ice, a balloon), a space suit and its helmet, Mars by day and at its blue sunset, dust, the clock, puffs of air.
  `scenes/mars-body.js`: lungs, heart, brain with twelve parts that light up, the glass body, blood. `scenes/mars-chamber.js`: a man from head to foot, a steel room, a dial, old film.
  `scenes/lump-room.js`: the small ones who fight (`bean`). `scenes/lump-girl.js`: hoodies from the front and from behind, the eye as big as the screen, hands. `scenes/wash-salon.js`:
  foam, a salon, skin with hair and the sleepy nerve, whole arms, faces of friends.
- `soundtrack.py`: every noise and the music, in code. Nobody hears it here, so it is measured: the voice stays 9 dB or more above the rest in the band of speech.

## What makes one worth watching

1. **A question about the viewer's own body or life** that everybody has felt and nobody has explained. On that page the questions about you get a million views, the
   curiosities about things a few thousand. Write ten, keep the one you would ask at dinner. Facts read on the original source, before drawing.
2. **One big subject that fills the screen**, one strong colour for each scene, a new distance or a new place every 1 to 2.5 seconds.
3. **What cannot be seen becomes somebody**: two muscles are two small wrestlers with one lever, a nerve sleeps with a night cap. These are the pictures people remember.
4. **Something happens to the viewer**, once: a face for two frames on a black screen, eyelids that close, a clock that runs.
5. **Almost no words** (section 0b of `AUTOMATION_RULES.md`): the question, at most three words or numbers, the last line. Never on a face, on hands or on the thing shown.
6. **The end has a purpose**: Sowld a question to answer; SocialPerks "Turn your customers into your marketing team." and the site; Good Message Studio a drawn back that becomes
   the shop's own photo, the voice reads the print word for word, a marker follows it.

Borrow the way of telling, never their drawings, words, characters, logo or music.

## Look at it with a bad eye (what went wrong the first time)

- Two heads behind a round window looked like a smiling face. Look at every small shape as if you did not know what it is.
- Somebody lying down seen from above looks like somebody standing: turn the body by 60 degrees and give it a shadow.
- Inside a body stay away from flesh coloured holes and folds: a pipe with two doors says the same and nobody blushes. Never a rope or a knot around a neck.
- Arms start from shoulders. An arm that comes from nowhere is the first thing people see.
- A robot with two round lenses is a famous one: ours has a dark visor with two lights.
- The mirrored end of a photo must stop before the print. Never a print that does not exist.
- Look at 30 moments close together where things run fast, not only at the nice ones.
