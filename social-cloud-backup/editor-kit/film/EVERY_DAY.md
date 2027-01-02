# Films of the day: from an empty folder to the queue

For the scheduled sessions that make the Reels of SocialPerks (`sp`), Sowld (`sin`) and Good Message Studio (`gms`), and for whoever starts with nothing in memory.
Rewritten on 31 December 2026 for rules **0j** and **0i** of `AUTOMATION_RULES.md`: a curiosity for millions, great real pictures, a piece of music, a few white words, no synthetic voice at all, and last seconds that lead to the product.
Where an older page says otherwise this one wins; over this one wins only `AUTOMATION_RULES.md` (0j, 0i, 0h, 0g, and 6 for what may be said about the offer).

The owner: "devono essere eccezionali", "luxury vero", "poche parole", "niente AI content", "devono portare in bio e a usare il sistema", "milioni, cose che non si sanno, ma che ognuno porti poi a quello". So: a stranger stops at the first
picture, reads five short lines, learns something true that sounds impossible, and on SocialPerks sees our page at work. **A hole in the day is better than a weak film.**
Nobody watches you work: decide by yourself, never ask, push after every group of films.

## 0. Never

- Never publish by hand; never touch `state.json`, `tokens.enc.json` or a post already out; never clear a hold (`editorial_holds.json`) unless a new film has just taken the place of the held one. GitHub Actions sends what is in `queue.json`.
- Never open `performance/sp.md`, `performance/sin.md`, `performance/gms.md`, `performance/gms/PERFORMANCE.md` or `editor-kit/VIRAL_FORMATS.md`.
- Never an invented fact, number, quote, client or result. Never a price, a percentage, a trial, a promise or "no card" of ours; no "bring a friend", "tag a friend", "luxury", "premium", "high-end"; no long dash.
- Never a film under 13 seconds (`film.py` refuses it), never a film that begins with what we sell: first a thing worth telling, then the sentence that ties it to the place or to the hoodie (owner, 31 December 2026).
- Never a synthetic voice, a picture made by an image generator, a drawn person (only the drawn curiosities of section 4e have them), somebody cut out of their photo, a face that can be recognised, a shop sign or a brand in the middle of the frame, children, blood, gambling, cigarettes.
- Never the owner's name, never `git push --force`, never a failing test pushed: one red test stops every post on every account.

## 1. The workspace (one minute)

```bash
export W=/tmp/story && mkdir -p $W && cd $W     # better a folder inside the scratchpad your session was given: then write that path wherever this page says /tmp/story
git clone -q --depth 30 --filter=blob:none --no-checkout -b codex/social-cloud-backup https://github.com/emanuelconti/claude-restaurants- soc && cd soc
git sparse-checkout set --no-cone '/*.md' '/.github/workflows/social-cloud-backup.yml' '/social-cloud-backup/*' '!/social-cloud-backup/queue/' '!/social-cloud-backup/editorial/sources/' '!/social-cloud-backup/performance/sp.md' '!/social-cloud-backup/performance/sin.md' '!/social-cloud-backup/performance/gms.md' '!/social-cloud-backup/editor-kit/VIRAL_FORMATS.md'
git checkout -q codex/social-cloud-backup
bash social-cloud-backup/editor-kit/bootstrap.sh fonts
python3 -m venv $W/v && $W/v/bin/pip install -q pillow numpy certifi
cat > $W/env.sh <<EOF
export W=$W FILM=$W/film P=$W/v/bin/python
F="\$P editor-kit/film/film.py"; T="\$P editor-kit/film/tools.py"; PH="\$P editor-kit/film/photos.py"; D="\$P editor-kit/photo_desk.py"
cd $W/soc/social-cloud-backup
EOF
. $W/env.sh; $F setup; mkdir -p $FILM/w
```

Begin every later command with `. /tmp/story/env.sh`: a new shell has forgotten everything. No command longer than a minute in the foreground: previews, renders and the push go in the background, and you look at their log.
Never run `git log -- path`, `git log -S` or `git grep` over the queue: in this small clone they fetch gigabytes.

## 2. Which day, which places

```bash
. /tmp/story/env.sh; $D turns 5                 # who makes what, and the free places of the next days
$D order sp 2027-01-05                          # at what hour each post of that day leaves
tail -5 VIDEO_FILM_TASKS.md | cut -c1-600       # what somebody else is making right now
```

- The nearest days first, never a day already begun. Until 15 January 2027 up to 30 a day on EACH account, afterwards ten; fewer are spread over the day by themselves.
- A day with a Reel needs at least two posts. Any place from 1 to 30 is good; a queued list in that place is replaced by itself, a queued Reel must be moved first (`editor-kit/move_reel.py`).
- If the place holds a list that is on hold, the hold stops the WHOLE account that day: put a film there and take its entry out of `editorial_holds.json` in the same push.
- Write one row at the end of `VIDEO_FILM_TASKS.md` (account, days, places, who, UTC time, "in progress") and push it before the long work, so that nobody makes the same ones.

## 3. The story

One true thing about something that can be photographed: a famous place, a building, a car, a machine, an animal. It must make somebody say "really?" and want to tell it.
**And it must lead by itself to the product.** Write the link first, in one sentence ("somebody let people in only through a friend → your clients can do that"; "strangers left kind words for strangers → this hoodie is one"): if that sentence is forced, the story is for another account (AUTOMATION_RULES.md, 0j, 4). Never begin with the product.

| Account | The first line | How it ends |
|---|---|---|
| SocialPerks | an impossible but true fact about a famous or very beautiful place, a hotel, a restaurant, a car, a palace: "An empty Acropolis costs €5,000.", "You can't buy a ticket to this pool." | the last line names the kind of place and says what follows from the story ("Own a hotel? One guest can tell the others."), never "yours" alone; then, added by the kit, "With SocialPerks, your best clients invite a friend", the gift that opens on the friend's phone and "You only pay after a new client has come and paid you." with the link |
| Sowld | "This X was built to ..." with an end nobody expects: "This dam was built with ice water inside.", "This statue was built to walk." | a question everybody can answer ("Would you stand next to it?"). No advertising at all |
| Good Message Studio | a small true story of people and strangers, words, kindness: "900 cars. Each paid for the one behind.", "This checkout is slow on purpose."; animals when they say what the hoodie says (section 4c) | over the real hoodie one more sentence of the same story (`link=`: "This one has a word for the stranger behind you."); then, added by the kit, the hoodie's own page in the shop, with price and cart |

1. **Ask first if it was told: `$T told sin tower bridge`** (or `sp`, `gms`) prints every post of the account whose title, caption or notes hold all those words. One second, before any search: on 1 January two films were ready when they turned out to be old stories, one of them hidden inside a film with another title. Try two or three words that the story cannot do without (the place, the animal, the person). Then `$D said sp 2026-12-20 2027-02-28 | grep -v '^     '` prints every title: nothing that sounds like the last two days.
2. Take a story from the end of this page, or find one: search the web for a place whose pictures are free that day (`$PH free sp 2027-01-05`) together with "secret", "rule", "built", "hidden", "after hours", "record", "why".
3. **Two sources that do not copy each other say it**, the official site first. The excerpts of a web search are enough when a page does not open. A number only one of them has stays out, or gets "about".
   What is told but not proved is told as such ("They say ..."). Keep the links for the caption and the notes.
4. Five lines, 4 to 9 words each, 30 to 42 in all, each one stranger than the last. Short words. For films that go out in 2027 write "in 2025", not "last year".

## 4. The photographs: this decides the views

**Fact, words and picture are the same place.** A hotel in the Maldives is not "a hotel" of Dubai. The first picture is the thing itself, big, bright, tight, in good light.

```bash
$PH free sp 2027-01-05 | cut -c1-200                 # places of editorial/real-footage/GREAT_PHOTOS.md this account has not shown for a week, with their numbers
$PH ids $FILM/w/a.jpg 1555993539-1732b0258235 1503152394-c571994fd383       # small copies on one sheet: OPEN IT
(nohup $PH places $FILM/w/b.jpg "chrysler building" "alhambra" > $FILM/w/b.log 2>&1 &)      # a place BY ITS NAME, ten seconds a name, one search at a time; ready when the log has a line, numbers in w/b.txt. Many are wrong: take only what you recognise by eye
$PH find $FILM/w/c.jpg "wind tunnel" "saturn rings"  # NASA's photographs, for Sowld and Good Message Studio
$PH get acro=1555993539-1732b0258235 acro2=1503152394-c571994fd383          # whole size, as clips/acro.jpg. Its number is written down by itself
$PH nasa dish=PIA23214                               # the same for a photograph of NASA
$PH look $FILM/w/d.jpg 500 4 acro acro2              # what you have, with sizes: OPEN IT and note x and y of what matters
```

The words stand in the upper part, from .12 to .23 of the height, over nothing: sky, water, a dark wall. If a dome, a spire or a roof is there, give the photograph more sky above:

```bash
$PH sky acro=acroT:.35:.06             # smooth sky, haze, a wall: how much more (part of the height), the strip that is mirrored (.03 if something nearly touches the edge)
$PH clouds acro=acroT:.25:.40-.60@.12  # a sky with clouds: not more than the free sky there is; .40-.60@.12 = in those columns something stands against the sky from height .12 down
```

- Where a roof, a mast or a branch crosses the upper edge the added sky shows streaks above it: keep the frame off those columns. The same command works on a blurred room, a door, a table, paper.
- Three photographs are enough for five lines (the same one can come back closer or from another side); never the same frame twice.
- Unsplash by number, NASA, and the animals of `$PH wild` (section 4c). Never the "Lite dataset" of Unsplash, never a photograph of a newspaper or of a hotel's own site. Not to be shown: the Eiffel Tower lit at night, Christ the Redeemer of Rio, a famous painting altered.
- For the fifth line of SocialPerks: a place like the one of the page (a restaurant for `re`, a hotel for `ho` ...), empty and beautiful: rows "Restaurants", "Hotels", "Bars", "Gyms, salons, baths" of the same list.

### 4b. Films of NASA that nobody has seen (Sowld first; 29 films of 1 to 5 January 2027 were made this way)

A machine that moves stops more thumbs than its photograph. Two libraries, both free to use:

```bash
$F tv "crash test" "rover" "parachute"          # NASA TV on archive.org: 5,400 films, most in 720 lines, almost never used by anybody. Ids start with nasa_tv-
$F nasa "hypervelocity" "vacuum chamber"        # NASA's own library: fewer, often in 4K
curl -sL "https://archive.org/download/ITEM/FILE" -o $FILM/w/x.mov      # one film whole, to look at it; then:
$F look $FILM/w/x.mov $FILM/w/x.jpg 4 10        # one picture every 4 seconds: OPEN IT. Then again, step .5, only on the seconds that look good
$T hear $FILM/w/x.mov 60 90                     # says whether a narrator speaks there: his voice is never used, and what he says corrects the story
(nohup $F cut "cdA=nasa_tv-Real_Martians_Moment_-_Modular_Robotic_Vehicle@24.4-28" "rvA=archive:MercuryGeminiApolloHdResourceReel/Mercury-Gemini-Apollo_HD-ResourceReel_11of12.mov@759.6-768.4" > $FILM/w/cut.log 2>&1 &)
```

- `cut` takes away the black bars of an old 4:3 film, enlarges 720 lines with care, drops the time code. `@.2-.7` after the seconds keeps only that part of the width. Three to six seconds a piece, starting half a second after a cut of the original.
- In a plan: `V(None, 'cdA', .6, .50, .5, 1, 1.0, dur=2.1, x1=.84)` = from second .6 of the piece, centre of the frame at .50, zoom 1 to 1, for 2.1 seconds, while the frame follows the car to .84. `speed=.8` slows it down. Several clips for one line are allowed.
- The subject touches the upper edge? `$F taller "heA=FILE@21.4-24.6@.44"` puts a quarter more plain sky above it. In a photograph: `$PH sky`. The subject stands exactly where the words are? The words go low: `('words|*words*', 'deep', .74)`.
- `$PH turn NEW=photo:left:.47:.59` turns a photograph slowly until who lies on his side stands up: a picture that makes people turn their phone.
- Nine words in a line, or a number that must be understood: the slower beat, `edges=SLOW` (14.1 seconds).
- The caption: `captions.nasa_post(title, points, gives, ask, body, tags, sources, facts, films, photos)`; it names NASA and the film by itself.
- What made the good ones good: the machine alone fills the frame and is already moving; it does something silly or impossible (steps off its own lander, drives sideways, drills a tyre); no meeting rooms, no people talking to a camera, no logo in the middle.
- **Read the facts again before the render.** Of 29 films five had a wrong number in the first draft (the order of two crash tests, "behind the shield" for "at the instruments", a weight). The film's own narrator, the NASA fact sheet and one source that is not NASA settle it.

What each of those 29 films used, with seconds: `editorial/real-footage/FOOTAGE.md`, last lines.

### 4c. Animals and plants: photographs given to everybody (Good Message Studio and Sowld; since 31 December 2026)

A face that looks into the camera stops more thumbs than any building, and an animal has no face to protect. On iNaturalist thousands of people give their photographs to everybody (licence CC0: a shop may use them too, no name to be written). They are found by the **Latin name** of the animal:

```bash
$PH wild $FILM/w/q.jpg "Setonix brachyurus" "Nestor notabilis"      # quokka, kea: sixteen of the most liked each, with number and size: OPEN IT. Two or three names at a time
$PH get qk1=inat:607889910 ke2=inat:250808549                       # whole, 2048 pixels; only numbers `wild` has shown, because the licence is read there
```

- Look for eyes, light and one animal alone; the place of each photograph is printed: take the one of the country of the story. Some carry a small name in a corner: keep the frame off it.
- The face reaches the upper edge? The words go low: `('They called this animal|*a giant rat.*', 'deep', .74)` (a first line not lower than .745).
- **Good Message Studio, one animal for each country we ship to** (6 and 7 January): the quokka called a giant rat and the wombat's open door (Australia), the kea whose laugh is contagious (New Zealand), the otters the police stopped the traffic for (Singapore), the parrots that live in the city (Hong Kong), the hornbill that brings every meal (Malaysia). The hashtag of that country is put by itself.
- **Sowld, animals that build** (5 January): the apartment block of the weavers, the house glued with babies, the tower of blind workers, the oven of a bird, the avenue built to impress a date.
- **Good Message Studio, 3 to 10 January**, each with a sentence that leads to its hoodie: the colugo with a wrong name ("Labels belong on clothes."), the impossible black swan, the sheep that hid six years ("Some of us never take the hoodie off."), the bear "in a suit", Hong Kong's buffaloes on the beach, Ah Meng, the pink dolphins, the big nose, the flower that stinks, the dolphin that met the ships, the platypus "fake", the emu war ("Next time, try this first." over *Peace starts with us*), the penguins' underpass, the bird that steals blue, the bird that cries like a baby.
- **Sowld, what engineers copied from animals and plants** (5 to 7 January; go on with it). Told: the kingfisher and the train, the plant that counts, the slime and Tokyo's railway, the jumping spider's eye, the shrimp's punch, the whale's bumps, the silent owl, the dragonfly that never misses, the octopus, the fish and the car, the slippery plant, the clean leaf, the bear that is not white, the butterfly without blue, the gecko's foot, the cat and the glass eyes of the roads, the dog and Velcro, the two jets that flew like geese, the mosquito and the needle, the shark skin on planes, the bees and the web servers, the woodpecker copied by mistake. Not told yet, facts read on 1 January: the cockroach and the robot that looks for people under the rubble (Berkeley, 2016, 900 times its weight), the sunflower and the mirrors of a solar plant (MIT, 2012, 20 per cent less land). To be read in two places: the firefly and the brighter LED, the electric ray and the first battery, the archerfish, the namib beetle that drinks fog, the sandgrouse that carries water, the tardigrade in open space, the penguin's bubbles and the ships, the dolphin and the tsunami alarm, the bat and the cane for blind people, the spider's web and the glass that birds can see.
- Not used yet, facts to be read in two places: the emu father who does not eat for eight weeks (Australian Museum, Oakland Zoo: read on 1 January; one photograph, `inat:123679809`), the orangutan that makes a new bed every evening, the spider that eats its net and makes a new one, the beaver's dam that can be seen from space, the termite walls that point north (Amitermes meridionalis), the swiftlet's house of spit that people eat, the pufferfish that draws circles.

**Mixkit by theme:** `mixkit.co/free-stock-video/hong-kong/` (any word) lists its clips, but about half of them, nearly all of Hong Kong, Singapore, Malaysia and Australia, are for **personal use only**. They open in a preview like the others. `$T served 20133 4709` says which are free for a shop; never plan a film before asking it.

### 4d. Any subject at all: Pexels by its number (since 1 January 2027; all three accounts)

Millions of photographs, free for a shop too, no name to be written, and the thing itself instead of something near it: the Japanese train, a dragonfly's eyes, Tokyo's tracks at night. Their pages cannot be opened from here, but **a web search limited to pexels.com gives the addresses, and the number at the end of the address is enough**:

```bash
# WebSearch, allowed_domains ["pexels.com"]: "pexels shinkansen bullet train platform free stock photo"  ->  .../shinkansen-train-arriving-at-a-station-20627936/
$D sheet $FILM/w/px.jpg 20627936 5194487 29058311       # only the numbers, side by side, with a mark every tenth of the width: OPEN IT
$PH get tr1=pexels:20627936 tr2=pexels:5194487          # whole, 3000 pixels; the credit "Pexels License" and the seven days of rest come by themselves
```

- One search gives five to ten numbers; ask for the thing and how it must look ("macro", "close up", "at night", "from above", "underwater"). Two searches are enough for a film.
- Look for people who can be recognised, names of firms and plates of cars: an edge of the frame is enough to leave them out. Small sheets hide them: `$T brands` (section 6).
- Lightning on a famous tower, a moon as big as a bridge, a rainbow on a castle: often two photographs put together. If the story is about that very thing, do not use them.
- Order of the sources for a new film: the very thing on NASA (machines), iNaturalist (animals of that country), Pexels, Unsplash by number.
- A day of films at once: write all the searches of ten stories in one message (one for the fact, one or two for the photographs), then one `$D sheet` for every ten numbers, then three or four `$PH get` and `$PH wild` side by side in the background: they wait for each other on the register by themselves.

### 4e. Drawn curiosities about you, silent (SocialPerks and Good Message Studio; since 1 January 2027)

The owner, 1 January 2027, on the films queued for SocialPerks: they are fine, but they must be exceptional and curious, things people do not know, for millions and not only for who owns a place; never just advice to buy, and each one leads to the product in the end; the same for Good Message Studio. The characters drawn by another session on 27 December are what they liked best ("cose fiche").

**What it is:** a question everybody has felt in their own body or life, which no photograph can answer, told by full screen drawings with a face. "Why does your throat hurt before you cry?" "Why do you steal their hoodie?" "Why do hair washes feel so good?" "Why does an empty restaurant stay empty?" It stands beside the films made of photographs, one in six or so; it never replaces them.

1. **Start from the moral, as always.** SocialPerks: the answer is that people follow people, or that one minute of a visit is what friends are told about. Good Message Studio: the answer is that somebody near you does you good, and the hoodie says it (`link=`).
2. **The answer comes from a study**, read at least as an abstract on PubMed or on the page of its university. What is written is what was measured: "lowers your stress" when they measured stress, "155 people" when they were 155. In the caption: what was studied when it is not exactly what we show (a T-shirt, not a hoodie).
3. **Drawing:** one file in `drawkit/scenes/` a film, one function a shot, t = seconds since the shot began. Ready to be borrowed (first line `// parts: ...`): `throat.js` (face, throat, lump with a face), `steal.js` (somebody inside a hoodie, a brain with arms and two moods, a bed at night), `wash.js` with `wash-shots.js` (foam, hands, a nerve that sleeps and wakes, a salon, friends joined by lines), `empty.js` with `venue-street.js` (cook, two restaurants, a queue, people looking up), `mars-body.js`, `lump-room.js`, `share.js` (two friends down to the chest with `pal()`, a square of chocolate with a face, a dial with numbers, a volume knob, a table for two), `clockgift.js` (a clock with moods, scissors, pears, lanterns, a gift box that opens), `flipface.js` (a girl whose two sides differ, a phone with a selfie, a mirror with bulbs, ten friends who vote between two photographs).
   ```bash
   $P drawkit/clips.py look scenes/wash.js $FILM/w/l.jpg bathNot:0.6,1.1,1.6 bathTwo:0.1,1.8      # a sheet: OPEN IT. One at a time: two together write over each other
   $P drawkit/clips.py film scenes/wash.js bathNot=2.5 bathTwo=2.3 > $FILM/w/draw.log 2>&1 &       # 20 to 30 seconds a clip, in the background
   ```
4. **Look at every drawing as somebody who does not know the story.** Mistakes found on the first four: a smell that looked like a scratch on a face (it now ends under the nose), strangers that looked like chairs, two clock hands that looked like angry eyebrows (now both at twelve: they are its nose), a sad face that looked angry (`tilt` above 0 is anger, below 0 is sadness), a girl and her own photo drawn on two different sides, half a second with nothing between two objects (the second one enters while the first leaves), a hand like a mitten.
5. **Words never on a face, drawn ones too.** At the top when the face is below; at `y=.74` only over clothes or a plain colour, and then the camera goes down by 200 (`cam(540, 960 + 200, ...)`) so that the chin is above them. White words need a cloth with a colour, never a white one.
6. **Plan:** one `V(None, 'name', x, .5, .5, 1, 1, dur=seconds)` a drawing, `T(...)` with `style='deep'`, 38 to 48 words, 20 to 30 seconds, a playful piece of music (`$T opens 10 506 595 613`), then the usual ending of the account. No voice, so no label.
7. **Claim the question before you draw it**, in `VIDEO_FILM_TASKS.md`, and push the claim: on 1 January two sessions drew the throat and the hair wash in the same hour. Two ways to draw are in the kit: shots for a plan (`clips.py`, this section) and a whole scene with its own script (`hairwash.json`, `lump.json`, `soundtrack.py`, by Claude mim); the same question is told once, whichever way.
8. **They go out at the best hour of the day** (`publish_order` in `queue.json`): SocialPerks about 20:00 in Madrid, Good Message Studio 20:17 in Singapore.

| Film | Account, day | Idea that leads to the product |
|---|---|---|
| "Why does an empty restaurant stay empty?" | SocialPerks, 2 January | people follow people: 15 looking up made 86% look up |
| "Why does your throat hurt before you cry?" | Good Message Studio, 3 January | the body asks for air and for somebody: "Everything Will Be Okay" |
| "Why do hair washes feel so good?" | SocialPerks, 4 January | it takes someone else's hands, and friends hear about them |
| "Why do you steal their hoodie?" | Good Message Studio, 6 January | the smell of a partner lowers stress: "You Are Not Alone" |
| "Never give this gift for Chinese New Year." | Good Message Studio, 5 January | a clock sounds like a funeral; what is safe is new and red: the red sweatshirt, to be ordered by 15 January |
| "Why does food taste better with a friend?" | SocialPerks, 6 January | Yale: the same chocolate 5.5 alone, 7.0 together; a restaurant fills the second chair |
| "Why do you look weird in photos?" | Good Message Studio, 8 January | you know your mirror face, your friends love the other one: "Imperfection Is Natural" |

Not told yet, to be checked at their source first: why a song gets stuck; why you cannot tickle yourself; why strangers' faces look familiar; why the last hour of a bar feels longer.

## 5. The plan

Write `$FILM/today.py`. These are three whole films; change the story, keep the shape. x and y are the centre of the frame on the photograph (0 to 1), then the zoom:

```python
from plan import gms_film, sin_film, sp_film

if __name__ == '__main__':
    sp_film('sp-emptytemple', 'An empty Acropolis costs €5,000.', [
        'An empty Acropolis|*costs €5,000.*',                      # | starts a new line, *heavy letters*. At most two lines
        'Two hours, five people,|*before it opens.*',
        'By day it’s €30,|*with up to 20,000 others.*',
        'The stones are the same.|*You pay for the quiet.*',
        'Own a restaurant? Your|*quiet Monday is worth it too.*'], [      # who it speaks to + what follows from the story; the kind of place of the page 're'
        ('acroT', (.50, .50, 1.0), (.46, .52, 1.2)),                # the frame goes from the first place to the last, slowly
        ('acro2', (.60, .5, 1.0), (.45, .5, 1.05)),
        ('acro4T', (.50, .5, 1.1), (.55, .5, 1.0)),
        ('acroT', (.62, .5, 1.5), (.55, .5, 1.3)),
        ('table', (.40, .5, 1.0), (.55, .5, 1.05))],
        page='re', track=683, opens=82.5)                           # the music opens on the first cut

    sin_film('sin-goldball', 'This tower was built around a 660-ton ball.', [
        'This tower was built|around *a 660-ton ball.*', 'It hangs near the top,|*from steel cables.*', 'Wind pushes the tower.|*The ball pulls back.*',
        'In one typhoon|*it swung a whole metre.*', 'Would you|*stand next to it?*'], [
        ('taiT', (.305, .5, 1.0), (.305, .46, 1.3)), ('taiT', (.305, .42, 1.9), (.305, .394, 2.3)), ('tai2', (.69, .34, 1.5), (.77, .34, 1.5)),
        ('taiT', (.25, .5, 1.0), (.44, .5, 1.0)), ('tai2', (.73, .315, 1.9), (.73, .345, 1.5))], track=196, opens=79.5)

    gms_film('gms-beeball', 'Give a bee a ball. It plays.', [
        'Give this bee a ball.|*It will play.*', 'No food. No prize.|*Just for fun.*', 'One bee did it|*117 times.*'], [
        ('bee', (.62, .575, 1.75), (.61, .53, 1.15)), ('bee', (.64, .555, 2.2), (.62, .55, 1.9)), ('bee', (.50, .5, 1.0), (.62, .5, 1.05))],
        hoodie='dwmyh-blue', track=722, opens=16.5,                 # the hoodie whose message the story is about; the music opens on it
        link='Wear what the bee|*already knows.*')                  # over the hoodie: the next sentence of the same story
```

- `$T tracks sp 2027-01-05` gives music that rests, with the second where it opens; take an opening of +4 dB or more, later than 3 seconds (SocialPerks, Sowld) or 8 seconds (Good Message Studio).
- Crop: at zoom 1 the frame takes the whole height and .375 of the width of a 3:2 photograph (.42 of a 4:3, .84 of an upright 2:3). y cannot go under 1/(2 x zoom). To bring the top of a thing that is at t of the photograph down to w of the frame: y = t - w/zoom + 1/(2 x zoom); with two lines of words w is .28 or more.
- Letters: the ordinary ones are white on a darker shade (`style='deep'`). Pale sky, white clouds, snow, marble, sand want `'ink'` (nearly black): for one line `('words|*words*', 'ink')`, for all `style='ink'`.
- **About 8 words a line** (2.4 to 2.6 seconds); from 9 on `$F plans` says "too fast to read". The last line of SocialPerks 7 or 8: "Own a bar? Start|*the next conversation.*"
- Names on the screen: a head of state of the past in a plain fact of history ("Churchill made Roosevelt stay|for one sunset."). Living people, private people and artists only in the caption.
- **First the room of the last line, then the plan:** `$PH rooms sp 2027-01-05 7` says on which days each picture of `clips/` may be shown again. Bars are the scarce ones.
- A hoodie photographed on something pale has `"words": "ink"` in `hoodies.json`: the sentence over it is nearly black.
- Every next picture is another place or another distance. Each frame moves, in or sideways, never still.
- Pages of SocialPerks and what their fifth line may say: `cb` a cocktail bar, Tuesday; `re` a restaurant, Monday; `ho` a hotel, Sunday; `hs` a hair salon, Tuesday morning; `sp` a spa, Wednesday; `gy` a studio, 3 in the afternoon; `sh` a shop; `ta` a tattoo studio. The page chooses the gift of the ending. Never two films in a row with the same page.
- Hoodies: `editor-kit/film/ours/hoodies/hoodies.json` (their message and colour; those with `off` are no longer on sale and are refused). The same photograph only after two days: not the day before, not the day after. Two hoodies that are the same photograph with another letter or colour (`"same"`) count as one: `$PH rest` says it.
- **Seven more since 1 January** (27 on sale): the sweatshirt in blue, red, navy and grey (`everything-will-be-okay-1`, `-2`, `-5`, `reviewed-dec05-15`), *Imperfection is natural* in purple, pink and white (`imperfection-is-natural-4`, `-5`, `reviewed-dec05-10`). Take the ones shown least. **Never** *You Matter*, *You Are Enough*, *It's Okay To Have Low Moments* (owner, 4 December 2026: risk of a report), nor a photograph with a car.
- A new one: its picture in `ours/hoodies/`, its lines in `hoodies.json`, then `node editor-kit/film/ours/tools/filmshop.mjs $FILM/w/shop KEY HANDLE COLOUR` (the page of the shop as on a phone; it opens the browser by itself) and `$P editor-kit/film/ours/tools/shop.py $FILM/w/shop KEY` (the ending).
- A real film instead of a photograph: `V(None, 'name', 1.5, .5, .5, 1, 1.05)` for a piece cut with `$F cut` from NASA, `S(None, 4193, 2.0, ...)` for a free Mixkit clip (README.md in this folder; `$T served 4193` first, it says whether the clip may be used and brings the light copy that `$T sheet` shows). With the machine's own sound: `film()` and `H()`.

```bash
$F plans $FILM/today.py                        # after EVERY change; it says which line is too long to be read
$PH rest sp-emptytemple 2027-01-05             # photographs and hoodies shown too recently
$F post sp-emptytemple 2027-01-05 4 check      # the caption (section 7) BEFORE the render: a title already told, a caption too long
(nohup $T previews sp-emptytemple sin-goldball gms-beeball > $FILM/w/prev.log 2>&1 &)       # half a minute each
```

**A film already queued with an older ending, or without the thread** (SocialPerks without `offer-`, a hoodie without its shop page or without a sentence over it): `editor-kit/film/resell.py`, its first lines say how; the new words go in `$FILM/w/thread.json`. SocialPerks: `look ID`, then `do "what you looked at" ID`, five seconds a film, nothing is rendered again. Hoodies: `plan ID[=OTHER-HOODIE]`, render, `do`.

## 6. Look, render, look again

`$T drafts $FILM/w/d.jpg NAME NAME ...` puts the previews of up to six films on one sheet, one row each (or open `r/NAME/s.jpg`, three pictures of every shot). Ask, like somebody who scrolls: does the first picture stop a thumb? Do the words cover a dome, a face, the thing itself? Can they be read? Is the picture the place the words speak of? Correct the plan, `plans`, preview again.

Then `$T brands $FILM/w/b.jpg NAME NAME` (two films, three at most): every photograph in its frame, big enough to read. **Open it before the render**: names hide on cassettes, tins, trolleys, helmets, bottles, shoes, signs of shops. A name in the middle of the picture means another photograph; at an edge, another framing.

```bash
echo sp-emptytemple >> $FILM/w/rq.txt; (nohup $T lane > $FILM/w/lane1.log 2>&1 &)      # renders what is written there, one after the other, about a minute each; two lanes at most
$T rows $FILM/w/r.jpg sp-emptytemple sin-goldball gms-beeball      # thirteen moments of each finished film: OPEN IT
$T levels sp-emptytemple sin-goldball gms-beeball                  # -16.5 to -13 LUFS, peak under -1.3; otherwise: $T softer NAME 1.2 (or -0.5: louder)
$T softer sp-emptytemple 0 0.64                                     # only the peaks are too high: the sudden strokes are held, the rest stays as it is (0.6 holds more; "-2 0.6" for a piece that is too quiet)
```

A film that is only "correct" is not queued.

## 7. The caption and the queue

`$FILM/posts.py` (the numbers of the photographs are looked up by themselves):

```python
from captions import gms_post, sin_post, sp_post
POSTS = {
 'sp-emptytemple': sp_post('An empty Acropolis costs €5,000.',                                       # the title: nine words at most, never told before
    ['Two hours, five people,|before it opens.', 'By day it’s €30|with 20,000 others.', 'Same stones.|You pay for the quiet.'],      # three points, ten words at most
    'what a quiet hour is worth to the right people',                                                  # why somebody watches it: a note of ours
    'Before the gates open, five people can have the Acropolis for two hours: €5,000 in all.\n\nQuiet is something to offer to the right people.',      # 35 words at most
    '#acropolis #athens #restaurantowner #hospitality', ['Smithsonian Magazine', 'Greek Reporter'],    # four tags; the first source is named in the caption
    ['smithsonianmag.com, 2024: private visits before opening, five people at most, 5,000 euros for the group', 'greekreporter.com, June 2026: the same'],      # every fact and where it was read
    {'acro': 'the Parthenon; more sky above it', 'acro2': 'the Acropolis from the hill', 'acro4T': 'the Parthenon by day', 'table': 'a restaurant'}),
 'sin-goldball': sin_post('This tower was built around a 660-ton ball.', ['…', '…', '…'], 'why the tallest things have to move', ('Would you stand next to it?', 'Tell us from which floor.'),
    'Two or three short sentences.', '#taipei101 #engineering #skyscraper #architecture #taiwan', ['Guinness World Records'], ['…'], {'taiT': 'Taipei 101 by day', 'tai2': 'Taipei 101 at sunset'}),
 'gms-beeball': gms_post('Give a bee a ball. It plays.', 'No food. No prize. Just for fun.', 'London, 2022: bumblebees rolled small balls again and again, with nothing to win.',      # 15 to 18 words
    'What do you do just for fun?', 'Do it today.', '#DoWhatMakesYouHappy #Bees #Play', 'dwmyh-blue', ['Queen Mary University of London'], ['qmul.ac.uk, 2022: …'], {'bee': 'a bumblebee'})}
```

```bash
(cd .. && git sparse-checkout add "/social-cloud-backup/queue/sp/2027-01-05/")      # the folder of the day, once for each account and day
$F post sp-emptytemple 2027-01-05 4 check
$F post sp-emptytemple 2027-01-05 4 "Finished film looked at on 13 moments: words readable and off the subject, photographs of the very place, no faces or brands"      # what you looked at, 40 letters or more
```

**The queue refuses a story the same account has already told** (since 1 January 2027: nine of them were found in it, each told a second time under another title by whoever did not know). `post` compares the first line and the rare words of the caption and of its facts with everything that account has told or has in the queue, and names the other one: take another story. If it is really another one, `NOT_THE_SAME=1` before the command, and say why in the report. Another account may tell it.

One `post` after the other, never two at once (the queue is one file); a list of them: a loop in the background. At most 70 words before the tags: the kit adds by itself the sentence that sells ("Own a restaurant? Your best clients invite a friend ...", or the hoodie's name with the shop's address, "Any two: 10% off." and the shipping), so the story has about 29 words for SocialPerks (the sentence after the empty line included), 48 for Sowld. Four tags for SocialPerks: two of the subject, two of who runs such a place (#hotelowner #hospitality). If the place was a held list: `$P -c "import json;p='editorial_holds.json';h=json.load(open(p));h['holds'].pop('sp-2027-01-05-4');open(p,'w').write(json.dumps(h,ensure_ascii=False,indent=2)+'\n')"`.

## 8. Notes, checks, push

1. `editorial/real-footage/GREAT_PHOTOS.md`: `$PH write` adds the photographs of the queued films by itself; `$PH found "Hallstatt, two sides" ID ID` each good one you found and did not use. They are what the next sessions start from.
2. Your row of `VIDEO_FILM_TASKS.md`: "done", with days and places. This page: take the stories told off the list below, add the ones you found and did not use, with their sources; correct any line that failed you.
3. ```bash
   cd $W/soc && git add --sparse -A && git status --short | cut -c1-110 | head -30 && cd social-cloud-backup      # only what you made
   export COMMIT_TRAILERS="<the trailer lines your session was given, nothing else; no name of an AI model in the text>"
   (nohup bash editor-kit/publish.sh "SocialPerks, 5 January: an empty Acropolis and four more" social-cloud-backup > $FILM/w/push.log 2>&1 &)      # one or two minutes: merges, runs every test, pushes
   ```
   The log must say ALL GREEN and then a commit; `git status -sb | head -1` must not say "ahead". RED: read the name of the test, correct, publish again. Somebody queued films in the same minutes: `publish.sh` merges the queue item by item by itself (`merge_queue.py`) and the tables keep the rows of both. It stops only if the same item was changed on both sides, and names it.
4. The next run of the publisher must be green: `gh api "repos/emanuelconti/claude-restaurants-/actions/workflows/social-cloud-backup.yml/runs?per_page=3" --jq '.workflow_runs[]|[.status,.conclusion,.created_at]|@tsv'`. If it is red because of you, correct it at once.

## 9. The report

In Italian, five lines at most, plain words: which stories were made and when they go out, what won since yesterday (`performance/OPTIMISATION.md`: likes, every hour), what is still open. No promise of views, followers or sales.

## 10. Stories ready to be told

Read in at least two places. Take one, look at its links again, tell it, delete it from here. One told already is never told again: `$D said` knows.

**Three series opened on 1 January, go on with them:** *SocialPerks, where a famous dish, bar or machine comes from* (told: brunch, nachos, Naples' suspended coffee, Harry's Bar, Buffalo wings, happy hour, Caesar salad, the Las Vegas sign, Bruges' beer pipe, the cookie sold for a dollar, eggs Benedict, the sandwich at the desk (never the card table: no gambling), the doggy bag, the croissant of Vienna, the brownie of a hotel, the ice cream cone, the waffles that measure storms, the stars invented to sell tyres, Edison's pen and the tattoo, the treadmill of the prisoners, the film star and the nail salons, one sauna for every two Finns, the forgotten tape and Zumba, Alfredo's pasta for his wife, the escalator with brandy, the coffee made for a plane that turned back, the first free glass, the fortune cookie that is not Chinese, the fake customers of the first trolley, the box that only friends could sell, the guarded potatoes; 6 and 7 January: the word gym, the Moscow Mule, the chocolate on the pillow, Peach Melba, the barber's pole, the Blue Lagoon, perfume by the door, the tea bag, the ciabatta, the burpee, nail polish and cars, the soup called restaurant, the oldest tattoos, the bag with handles, Pilates behind barbed wire; 5 to 8 January: the first card payment online, between two friends, the swallow of the sailors, Martha Harper's 500 salons, the gold keys of the concierges, the Singapore Sling, fondue and its campaign, sushi and the brewery, the ducks of the Peabody, the pub quiz, the barbers who helped the doctors, New York's tattoo ban, the sticky notes given away, the dinner in the dark, the 13 friends of the first parkrun, the Mai Tai, the curses of Bath, the hotel of 705, the Stock Exchange in a café; 9 and 10 January: Oktoberfest the wedding, the giraffes at breakfast, the fork that was a scandal, the pig on a sailor's foot, the first perm, carbonara, karaoke, the bar code in the sand, the town called Spa, the sharks at their spa (8 January) and the bonobos that open the door to a stranger (9 January), the 10,000 steps, cat cafés, tomato soup, the chair for husbands, the clock of the hotel that runs fast, Beethoven's 60 beans, the prince with the dragon, the Cobb salad at midnight, the queue at the barber's, the cash register against one's own barmen, the friends who got a list, the weak coffee of the soldiers; 3 January, slot 16: the train car that was a thank-you note, 1949): almost every one was born from a friend who came late, a small gift or an empty hour, which is exactly what we sell. Photographs: Pexels (section 4d). To be read: tarte Tatin, the Margherita and the queen, fondue as an advertisement, the first menu. *Sowld, animals that build* and *Good Message Studio, one animal for each country*: section 4c.

### SocialPerks
**Facts read in two places on 1 January, photographs still to find:** the hotel that melts every spring and began when visitors without a room slept in an igloo made for an exhibition (Icehotel, Sweden: Smithsonian, NPR; `ho`). **Ready, for 15 January or later** (the Roman baths rest until then): the bath that cost the smallest coin of Rome, and the year Agrippa paid for everybody (33 BC; penelope.uchicago.edu, Wikipedia "Baths of Agrippa"; `sp`, film `smallestcoin` of Claude mim). **Read and thrown away:** loyalty tokens of 1793 in Sudbury, the capsule hotel and the missed trains (one source each), "the customer is always right" (two fathers). **Ideas, nothing read yet, each with its moral:** the celery a guest took as a spoon (Bloody Mary), the first jukebox and its four listening tubes, the coffee break invented by an advert, bubble tea poured as a joke in a meeting, her menu without prices, poutine ("what a mess"), the friend who named pasta alla Norma, the haircut everybody copied in 1924, the vacuum cleaner that dried hair, the bell that cannot ring (dumbbell), police stopping the first joggers, the party in the rain that gave us badminton, champagne corks and table tennis, stamps given with the shopping, the balloons of the first department store, chess in the hot water of Budapest. Do not go near the same form twice in a day ("X isn't Y"). Told on 10 January, slot 4: the fake doctors of Coney Island. Slots 5 and 6: the raven that led 30 others to the food, the friendship bread. **Facts read on 2 January, a free film still to find:** the ant that walks slowly so that a friend can learn the way to food (Nature 2006, Bristol; a friend who is led arrives in 201 s, one alone in 310). **Old stories have their own photographs at the Library of Congress** (how: last lines of `editorial/real-footage/FOOTAGE.md`). **Facts read on 2 January, film still to find:** the drive-in, invented for a mother who did not fit in the cinema seats (1933; history.com, Smithsonian Magazine). Told on 9 and 10 January (another session): the bee that taught her group to pull strings, the honeyguide that invites people. **Facts read on 2 January, film still to find:** the wave in a stadium, started by a few dozen people, about 20 seats a second (Nature 2002, arXiv cond-mat/0210073; `re`).

| Story | What is sure, and where | Photographs, page |
|---|---|---|
| "The Las Vegas Strip is not in Las Vegas." | it is in Paradise, a town of its own since 8 December 1950 (Clark County; History) | the sign (row "Las Vegas"): it does not fit an upright frame, look for another picture of the Strip; `cb` |
| "Every gate here was a thank-you." Fushimi Inari, Kyoto | the gates are given by people and firms whose wish came true; the name of who gave is written behind ([Japan Guide](https://www.japan-guide.com/e//e3915.html), [National Diet Library](https://ndl.go.jp/scenery/e/column/kansai/fushimi_inari.html)) | row "Kyoto, Fushimi Inari"; `re` |
| "This city sells the dark." Petra by candle light | 8:30 pm, more than 1,500 candles, 30 dinars ([Visit Petra](https://visitpetra.jo/en/Thingstodo/75), [Jordan Times](https://jordantimes.com/node/314745)); do not say on which nights, the sources differ | row "Petra"; `sp` |
| "One family has kept this castle for 850 years." Eltz, Germany | 33 or 34 generations, never destroyed, open to visitors, the family still has rooms in it ([Atlas Obscura](https://www.atlasobscura.com/places/burg-eltz)) | row "Eltz"; `ho` |
| "You may walk among the stones. If you come at dawn." Stonehenge | outside opening hours only, one hour, 52 people at most ([English Heritage](https://www.english-heritage.org.uk/visit/places/stonehenge/things-to-do/stone-circle-access-visits/)) | row "Stonehenge", from 13 January; `sp` |
| "Whisper here. Someone hears it 30 metres away." St Paul's, London | the Whispering Gallery, 257 steps, open again since August 2023; a whisper runs along the wall = word of mouth ([St Paul's](https://www.stpauls.co.uk/whats-on/dome-sundays-open-1), [Guide London](https://www.guidelondon.org.uk/blog/cathedrals-churches/whispering-gallery-at-saint-pauls-cathedral/)); check the 30 metres | row "St Paul's"; `cb` |
| "Order this today. Wait until 2028." Ferrari | orders cover all of 2027 ([Motor1](https://www.motor1.com/news/803305/ferrari-sold-out-through-2027/)) | row "Ferrari"; `gy` |
| "These seats are owned for 999 years." Royal Albert Hall | about 1,270 seats belong to private owners since 1871; a box of twelve was offered for £3 million in 2023 (Parliament papers, Business Insider) | no photograph yet; `cb` |
| "Every night for 700 years, someone locks this." Tower of London | 40 to 50 people may watch, tickets go very fast ([Historic Royal Palaces](https://www.hrp.org.uk/tower-of-london/whats-on/ceremony-of-the-keys/)) | no photograph yet; `ho` |
| "To enter this club, you talk to an owl." Magic Castle, Los Angeles | a door that opens when one says the words; only members and their guests | no photograph yet; `cb` |
| "Experts said nobody would come here." The Maldives | a United Nations mission of the 1960s advised against tourism; Kurumba opened on 3 October 1972 with 30 rooms, full the first year; 1,097 visitors in 1972, 2,246,516 in 2025 ([Skift](https://skift.com/?p=37638), [Wikipedia](https://en.wikipedia.org/wiki/Tourism_in_the_Maldives), [MMTV](https://en.mmtv.mv/2295), [Hotelier Maldives](https://hoteliermaldives.com/?p=79517)) | rows "Maldives", from 8 January; `ho` |
| "He wanted to keep this village a secret." Positano | 1953, John Steinbeck in Harper's Bazaar: "your impulse is to conceal it"; today about 4,000 people live there and up to 12,000 come in a day ([The Spectator](https://spectator.co.uk/article/steinbeck-s-eden), [Positanonews](https://positanonews.it/2022/07/superficial-tourism/3575570)) | rows "Positano", "Amalfi", from 9 January; `ho` |
| "Italy was ashamed of this town." Matera | about 15,000 people were moved out of its caves in the 1950s; today the caves are hotels, 350 to 500 euros a night ([Smithsonian](https://www.smithsonianmag.com/travel/mater-went-from-ancient-civilization-slum-hidden-gem-180949445/), [Christian Science Monitor](https://www.csmonitor.com/Arts-Culture/2025/0410/sassi-di-matera-italy-caves)) | row "Matera", from 10 January; `ho` |
| "This village is smaller than the hotel that copied it." Bellagio | about 3,600 people; the hotel in Las Vegas has 3,933 rooms ([City Population](https://citypopulation.de/en/italy/lombardia/como/013250__bellagio/), [Fodor's](https://cdn.fodors.com/world/north-america/usa/nevada/las-vegas/hotels/reviews/bellagio-las-vegas-121342)) | rows "Lake Como", "Las Vegas", from 7 January; `ho` |
| "This tower was empty, and made $23 million a year." One Times Square | its billboards, 2012; almost no tenants for decades; say it in the past ([Skift](https://skift.com/2012/12/31/times-squares-nye-ball-drop-building-makes-23-million-a-year-from-ads/amp/), [The Real Deal](https://therealdeal.com/new-york/2012/12/26/signage-beats-out-tenants-for-revenue-in-times-square/)) | row "Times Square", from 7 January; `cb` |
| "A film crew mistook this family's hut for a restaurant." Club 55, near Saint-Tropez | 1955: they asked for lunch for about 80 people, the family cooked; it never closed again ([Maxim](https://maxim.com/travel/inside-club-55-st-tropezs-sexiest-and-most-historic-beach-club), [Ramatuelle](https://www.ramatuelle-tourisme.com/en/discover-the-peninsula/seaside/beaches-and-secret-coves/the-myth-pampelonne/), [Prior](https://priorworld.com/editorial/lifes-a-beach-club)) | row "Saint-Tropez" (the town: say so); `re` |
| "This chair loses €12,480 a year." | a sum, called an example: four empty hours a week at 60 euros, 52 weeks | an empty salon; `hs` |

### Sowld
**Towers, bridges, houses and cities** told from 31 December to 10 January, each in the form that wins (section 11): the Eiffel Tower, the Golden Gate, Tower Bridge, Burj Khalifa, Taipei 101, the Petronas bridge, the Statue of Liberty, Neuschwanstein, the Louvre pyramid, the CN Tower, Kailasa, Mount Rushmore, Giza, the hands of Vietnam, Florence's dome, the rice in the wall of Nanjing, the moai, the pool of Marina Bay, Chichén Itzá, the gondola, the Parthenon, the Colosseum, Venice, Machu Picchu, the Sagrada Família, the waterfall of Changi, the leaning houses of Amsterdam, Petra, the Hoover Dam, Singapore's Supertrees, Stonehenge, the Hawa Mahal; the concert hall on springs, the wheel built lying on a river (London Eye), the spire hidden inside its tower (Chrysler), lightning on the Empire State, the bridge that closed after two days (Millennium Bridge), the 96 engines on a bridge (Sydney), the island sprayed into the sea (Dubai), the tower that sweats, the hole that drinks a lake (Lake Berryessa), the bridge that grows (Meghalaya), the tower upside down (Sintra), the building that melted a car (London), the stairs under water (Chand Baori), the island of grass (Titicaca), the elephant and the train in the air (Wuppertal), the tower the sea punches (Porto), the church on a million trees (Venice). 4, 8 and 9 January: the 21 elephants of the Brooklyn Bridge, the hole of the Pantheon, the lighthouse that ran away from the sea (Cape Hatteras), the windmills without flour (Kinderdijk), the bridge pushed across the sky (Millau), the cube houses, the pagodas that wobble, the Sydney Opera House and the orange, Lombard Street, the bridge that ends in the sea (Øresund), the Dancing House, the dam that slowed the Earth down, the tetrapods, the arch finished with fire hoses, the Gherkin and its one curved window, the student's homework (Habitat 67), the bridge that winks (Gateshead), the Turning Torso, the train through a house (Liziba). 10 January: the tower of Tokyo and the old tanks, the stairs of the Vatican where nobody meets, the corners of Barcelona cut for trains, Abu Simbel in a thousand pieces, the clock of Big Ben and the pennies, the river of Chicago turned round, Pisa bent like a banana, the roof that rains light (Abu Dhabi), the roads of ice of the Forbidden City, the pilot through the arch (Paris), the restaurant that spun on 1.5 horsepower (Seattle), Mont Saint-Michel, the Pompidou inside out, Charles Bridge at 5:31, the columns of St Peter's.
**Facts read in two places on 1 January, photographs still to find** (none on Pexels that shows the very thing): the Falkirk Wheel (24 m, half a turn with about the power of eight kettles, five and a half minutes), Akashi Kaikyo (a metre longer after the earthquake of 1995), the Verrazzano (towers 41 mm farther apart at the top than at the foot), the Lærdal tunnel (24.5 km, three blue caves against sleep), the Buddha of Leshan (713 to 803, to calm the rivers), the escalators of Hong Kong (800 m, they change direction at ten), Jantar Mantar (27 m high, it tells the time to two seconds).
**Ideas, nothing read yet:** the glass bridge hit with hammers (Zhangjiajie), the museum drawn with software for fighter jets (Bilbao), the pool made of bubbles (Beijing), the temple that hangs on a cliff (Datong), the building with a door for the dragon (Hong Kong), the iron that does not rust (Delhi), the machine left under the sea (Channel Tunnel), the power station with a ski slope (Copenhagen: one photograph, Pexels 18947202), the barrier that lies on the river bed (Thames: Pexels 12635016), the lift for ships, the river on a bridge, the town under its own ground.

Told on 11 January, slots 1 to 3: the water cannon that throws 54 tons to test a tyre, the wing that began as a kitchen curtain, the grooves of runways and roads.
Slots 4 to 6: the plate that throws off Moon dust, the plane made by a 3D printer (LA-8), the sail pushed by sunlight (Solar Cruiser).
Slots 7 to 9: the cup for drinking without gravity, the centrifuge of Goddard, the crash test dummies.
Slots 10 to 12: the ekranoplan on its beach, the bucket wheel and Bagger 288 on the motorway, the mirrors of Ivanpah. All three are 4K drone videos of Pexels (`FOOTAGE.md`, last lines): a web search limited to pexels.com with "video" and the name of the machine finds them.

**After `past.py cut`, open the very first frame of each clip** (`$T peek r/NAME/reel.mp4 w/p.jpg 4 400 0 .05 .1 .2`): a cut that starts a tenth of a second too early leaves three frames of the shot before, and the sheets of the preview do not show them. On 2 January a man at a desk was the first frame of a film about a water cannon.

Told on 6 January, slot 16: the wing of Skylab opened with a rope (1973). 7, 8 and 9 January, slot 16: the spin tunnel, the icing tunnel, the Cessna dropped to test its rescue beacon.

Machines of NASA, found on 31 December and not told yet (the facts are to be read again in two places): the plane with its wings on backwards (X-29); the space water system that gives back 98% of what the crew sweats and breathes out; the tile one can hold
by its corners while its heart glows (shuttle tile); the solid that is almost only air (aerogel); the robot that jumps because it has no wheels (Hedgehog, PIA18536, one photograph); the robot that folds like paper (A-PUFFER, PIA23793, PIA23794); 
the rocket that saves the crew from the rocket (Orion pad abort). To avoid: the space treadmill (the face of a living person is on it).

### Good Message Studio

**Told on 10 January, slot 9.** Apollo 12, struck twice by lightning, and the switch one young engineer remembered.

**Queued for 7 January, slot 9.** The synchronised courtship display of crested grebes, opening with a pair of pūteketeke in New Zealand.

**Queued for 6 January, slot 11 and 8 January, slot 9.** The Australian fiddler crab’s courtship wave and the grass tree that flowers after fire.

**Told on 6 January, slot 10.** A Linckia arm regenerates a new sea star, the comet stage.

**Two dates that sell, and until when they may be named** (the shop says 5 to 11 days to Singapore, up to 21 in busy weeks; its parcels leave from China, where the same holiday is coming): **Chinese New Year, 6 February 2027**, for who orders by 15 January; **Valentine’s Day, 14 February**, for who orders by about 22 January. After those days no film and no caption ties a hoodie to that day, and nobody ever promises an arrival date. For Chinese New Year only red, pink and bright colours, never black, white or navy. The article of 1 January on the shop’s blog has the customs and their sources.

**Told from 6 to 12 January** (stories of the five countries first): his favourite smell is you, the bird that is terrible at walking, the cockatoo that opens bins, the animal that hardly walks backwards, the otters that stopped the traffic, the penguin and his pebble, the proboscis monkey's nose, yawning, the flamingos' friends, cats that meow only to us, the quokka, the wombat's house after a fire, the cockatoos of Hong Kong, the flower that stinks, the good message left on the Moon, the cat forbidden for 35 years in Singapore's flats, the kookaburra's laugh, the hornbill behind her wall, the dolphin that met the ships, the platypus, the tawny frogmouth, how many hours make a friend, the tuatara that became a father at 111, the orangutan's new bed, the emu war, the penguins' underpass, tears in space, the drunk kererū, the 288 spoonbills, left-handed kangaroos, the fairy-wren's password, the sheep that remembers 50 faces, the bowerbird and its blue things, the lyrebird that cries like a baby, Hawaiian pizza, the glow-worms, the emu father, laughing with someone, the flatfish, the secret forest of the Wollemi pines; 4 January (another session): every human is in this photo, except one; 4 January slot 14, the V3cam that filmed its own burial at Kīlauea and the blurry shot you keep; 11 and 12 January: why a koala hugs trees, the heartbeat on the Voyager, the bench where somebody will come, the rain tree that goes to bed at five, the rover that sang Happy Birthday to itself, the roads closed for the crabs, the albatrosses that spend a year apart, the trees that refuse to touch, how long one can look at a stranger, the magpie that remembers your face, how many best friends fit in a head, the initials on the Moon, the dog's heart that follows yours, the dance of the seahorses, Malaysia's postbox under the sea, the song that wakes the astronauts; 5 January, slot 10: the gophers left for one day on Mount St. Helens; 5 January, slot 11: the belly of the Earth. 9 January, slot 9: the spider that learned to spin in space (Skylab, 1973). **Facts read on 1 January, photographs still to find or few:** the kookaburra that never laughs alone; Charles Duke's family photograph left on the Moon; the kākāpō, finally too many to have a name each (325 birds; do not write "every one has a name", it stopped being true in 2026); the fireflies of Kuala Selangor. **Ideas, nothing read yet:** Bob the railway dog (Australia), Tama the cat who was a stationmaster, the hill with 85 letters (New Zealand), the tree of Singapore's five dollar note, the packet of tissues that keeps a seat (Singapore), the trees in the walls of Kennedy Town (Hong Kong).

| Story | What is sure, and where | Photographs, hoodie |
|---|---|---|
| "This tree will be a house." Rockefeller Center, New York | after the holidays its wood goes to Habitat for Humanity ([Rockefeller Center](https://www.rockefellercenter.com/magazine/arts-culture/rockefeller-center-christmas-tree/)); on show until 9 January 2027 | to find; "Be kind." |
| "Crows go sledging." | a crow filmed sliding down a snowy roof on a lid, again and again ([Audubon](https://audubon.org/news/crow-snowboards-rooftop-proving-yet-again-corvids-are-smarty-pants)) | to find; "Do what makes you happy." |
| "These trees came back." Hiroshima | about 170 trees within two kilometres budded again; told quietly ([City of Hiroshima](https://www.city.hiroshima.lg.jp/site/english/138806.html)) | to find; "Everything will be okay." |

### Not to be told: not true, not provable, or not ours to use
**Photographs of Pexels with the wrong name on them, do not use:** 9989683 ("Guggenheim Bilbao": it is another building of the same architect), 14021069 ("Zhangjiajie glass bridge": another bridge), 26571161. Look at the thing, never at the title.
Burj Al Arab's shadow; jets that fly empty "without telling anybody"; the Colosseum emptied in 15 minutes; Pisa "could have been straightened"; the Eiffel Tower that grows 15 centimetres; Porsche's key on the left for
Le Mans; Machu Picchu's stones that "dance"; gondolas black "by law"; Neuschwanstein's 172 days; tulip mania; a Great Wall of rice; Casanova at the Florian; Rao's; any gambling; the Hollywood sign and Disney's castle in films that sell.

## 11. What won

The two stories with most likes of each account and why, nothing older than ten days; the evening session keeps it (likes: `performance/history.json`; views cannot be read with our keys, the owner tells them).

| Account | Likes on 31 December 2026 | What it says to the next film |
|---|---|---|
| Good Message Studio | "How long should a hug last?" 11, "Text me when you're home. It means love." 5, "You asked for a sign. Here are six." 4 | friends, hugs, something to send to one person; a question whose answer is a number |
| Sowld | "This parachute was built for a cannon." 12, "This wind was built to torture spaceships." 8, "This boat was built to deliver one parcel." 5 | the plain form "This X was built to ..." with an end that sounds absurd, the machine filling the picture |
| SocialPerks | nothing above 2 in the last ten days; before: "I only had a salad." 12 | the new films (famous places, a fact nobody knows) are being tried now: look here again after 3 January |

**How the pages that sell do it (read on 31 December 2026; the owner asked for it):**

- Message clothes (Comfrt, Lonely Ghost, The Mayfair Group): the sentence comes first, the garment is where the story ends. The sentences that sold out are the ones friends already say to each other ("Text me when you get home"). One product, one message, one film.
- Rosa's Fresh Pizza, Too Good To Go: people film the place by themselves because it gives them something to tell. Films that show a habit nobody expects travel further than films that explain an app.
- Restaurants (Owner.com, Resy): short films every week, one real thing in each, the same way of telling every time.
- What we take from them: the first second is a fact, never the product; one idea; the product is the last word of the story, and it is shown at work with one thing to touch.

**Good Message Studio, told on 10 January, slot 10.** The Australian shingleback lizard whose tail resembles a second head. The wrybill idea is still open, but the sixteen CC0 photographs checked on 2 January did not show the bend of the beak clearly enough.
