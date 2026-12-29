# One true story a run: from an empty folder to the queue

For the scheduled sessions that make the Reels of SocialPerks and Good Message Studio, and for whoever starts with nothing in memory.
Sections 1 and 2 were run from an empty folder on 29 December 2026; the others are how every film of that night was made. Where an older page says otherwise, this one wins; over this one win only
`AUTOMATION_RULES.md`, sections **0f** (SocialPerks), **0d** (Good Message Studio) and **6** (what may be said about the offer).

The owner, 29 December 2026: "devono portare vendite", "hook eccezionale, persone, cose interessanti", "schiacciare su sito e acquistare".
So: a stranger stops, watches to the end, goes to the profile, opens the site and writes when their place is empty. One story done well is a
good run. A video that would fit any other page is not made. Nobody watches you work: decide by yourself, never ask, push after each film.

## 0. Never

- Never publish by hand, never touch `state.json`, `tokens.enc.json`, a post already out, or a hold (`editorial_holds.json`). GitHub Actions sends what is in `queue.json`.
- Never open `performance/sp.md`, `performance/sin.md`, `performance/gms.md`, `performance/gms/PERFORMANCE.md` or `editor-kit/VIRAL_FORMATS.md`.
- Never an invented fact, number, quote, client or result. No price, percentage, trial or promise of ours, no "bring a friend", no "luxury", "premium", "high-end", no long dash.
- Never children, blood, cigarettes, brands, faces of NASA staff, a famous person played by somebody in a clip, or people made by an image generator.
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
F="\$P editor-kit/film/film.py"; T="\$P editor-kit/film/tools.py"; D="\$P editor-kit/photo_desk.py"; S="\$P editor-kit/film/props/stories.py"
cd $W/soc/social-cloud-backup
EOF
. $W/env.sh; $F setup
```

Begin every later command with `. /tmp/story/env.sh`: a new shell has forgotten everything. No `wait`, no command longer than a minute in the foreground.

## 2. Which slot

```bash
. /tmp/story/env.sh; $D turns 4                 # the free slots of the next days: "Claude 879 sp" is SocialPerks, "Claude 96 gms" and "Codex gms" are Good Message Studio
$D order sp 2027-01-02                          # at what hour each post of that day leaves
tail -5 VIDEO_FILM_TASKS.md | cut -c1-600       # what somebody else is making right now
```

The first free slot of the nearest day that is still at least three hours away; SocialPerks before Good Message Studio. Write one row at the end of
`VIDEO_FILM_TASKS.md` (brand, day, slot, subject, who, UTC time, "in progress") and push it (section 8) before you draw, so that nobody makes the same one.

## 3. The story

**What it must be** (SocialPerks): a true thing that sounds impossible and is the problem of whoever runs a place: an empty chair, a dead hour, people who want in, a client who brings another one.
Somebody who will never buy from us would still send it to a friend. **Good Message Studio:** a true story whose last word is the sentence printed on the hoodie (section 0d, point 4).

1. `$D said sp 2026-12-20 2027-02-28 | grep -v '^     '` prints every title of the account: nothing told before, nothing that sounds like the last two days.
2. Take one from the list at the end of this page, or find one: search the web for hotels, restaurants, bars, spas, tattooists, theatres, clubs, shops and what they once did to fill a room.
3. **Two sources that do not copy each other say it.** The excerpts of a web search are enough when a page does not open. A number only one of them has stays out, or gets "about".
   What nobody confirms is not written, not even as a joke. Keep the links for the caption and the notes.
4. Write the first line. Nine words at most, one thing in it that one can see, no word of marketing: "Five ducks fill this hotel lobby twice a day.", "This hotel has a phone just for popsicles.", "Two chocolates raised the tips by 21%."

## 4. Seven sentences

Write `$FILM/today.py`. This is a whole film; change the story, keep the shape:

```python
from plan import ANDREW, ASK, L, S, V, gift, reel, site

if __name__ == '__main__':
    reel('sp-lift', 'sp', 'Five ducks fill this hotel lobby twice a day.', 'Five ducks fill this|hotel lobby twice a day.', [      # name, brand, title, the words on the first picture
        L('Five ducks fill this hotel lobby twice a day.', at=.12, pause=.25, show=False),                        # 1 the title, said
        L('At eleven, the lift opens, and they walk down a red carpet to the fountain.', pause=.3, show=False),   # 2 what one sees
        L('At five they walk back, and go up to their house on the roof.', pause=.35, show=False),                # 3 it gets stranger
        L('Hundreds of people come to watch, every single day. They get there early, just to sit in a lobby.', pause=.35),      # 4 what it did
        L("How busy is yours at five? You don't need ducks. You need a reason to come at that hour.", pause=.35),               # 5 it is about you
        L("So your best guest sends one friend a private invitation. It only works when you're quiet.", pause=.45),             # 6 what we do
        L(ASK, pause=1.0)], [                                                                                     # 7 always this one
        V(0, 'liftA', 0, z0=1, z1=1.05),                             # a drawn card: V, no zoom
        V('say:2+2.0', 'liftB', 0, z0=1, z1=1.05),                   # 'say:2+2.0' = two seconds after sentence 2 begins
        V('say:3-0.05', 'liftC', 0, z0=1, z1=1.05),
        S('say:4-0.05', 51064, 4.4, .52, .5, 1.0, 1.05, dur=2.9, grade='clean'),      # a clip: number, from which second, x, y of the crop, zoom from, to
        S('say:4+2.8', 51119, 6.0, .56, .5, 1.0, 1.05, dur=3.0, grade='clean'),
        V('say:5-0.05', 'liftD', 0, z0=1, z1=1.05),
        gift('say:6-0.05', 'ho', 1.4, 1.6), V('say:6+3.5', 'bookS', .2, z0=1, z1=1.05),      # our invitation opens (at this speed its card can be read for a second and a half); then the friend is on the page of the reservations
        *site(7, 'ho')],                                                                     # our page at work while the owner writes
        voice=ANDREW, rate='+7%', hook_y=.13, size=100, seed=149, cover=1.4)                 # seed: the highest used + 1 (list below)
```

- 25 to 35 seconds, 85 to 105 words, short words. Each sentence makes the next one necessary; sentence 5 or 6 lands on "your quiet hours". A sentence of ours is never longer than the one of the story.
- `ho` hotel with `bookS` (Sunday), `cb` bar with `bookB` (Tuesday), `re` restaurant with `bookN` (Monday); also `gy sa sh ta we` for the invitation (`gift`) and `gy hs sp` for the page (`site`). The day said by the voice is the one of the card.
- The voice says every sentence; on the picture only the first line, then at most three words or numbers (`L('…', ['Britain, 1992.'])`). `show=False` when a card already has the words: a caption sits at .7 of the height and would cover them.
- Good Message Studio: brand `'gms'`, `from plan import AVA`, `voice=AVA, rate='+8%'`, no `gift`, no `site`. The last two sentences are the message (`rate='-3%'`) and "Link in bio."; the last shot is the person with the hoodie,
  made with `clones.py` (README, "The people of our hoodies"). `gms-mistaken.json` in `editorial/real-footage/` is the model, `gms-mistaken.scenes.json` its scene.

## 5. The pictures: this decides the views

**The first picture is the title made visible, bright, already moving.** Either a clip from very close (gravy poured on a roast, a hand that dials) or a card on which something moves. Never two films in a row that start with written words only.

*Clips* (Mixkit, only the numbers with a free 1080p file):
```bash
$T free sp 51215-51232 50309-50335             # which ones this account may show today
$T served 51218 51222 50312                    # which have the free file; brings light copies
$T sheet w/a.jpg 150 6 51218 51222 50312       # OPEN IT: six moments of each, with their second
```
`editorial/real-footage/FOOTAGE.md` says what is in hundreds of them ("The second find of the night" has the newest, most of them never used). People and faces, the same light, the action the voice is saying. A clip rests 20 days on an account.

*Cards* (`props/`): a paper on a bar counter with a drawing that moves, for what no clip shows.
```bash
$S look $FILM/w/c.jpg liftA:0,1.4 roastB:0.1   # papers at some seconds, on one picture, nothing filmed: OPEN IT
$S liftA liftB                                 # films them: 25 seconds each, in the background when they are more than two
```
`props/stories.py` has some forty, to open and copy: a list that is written, a number that climbs, a calendar that fills, a building, a map. `props/things.py` has the drawings (ducks, lift, alarm clock, telephone, vacuum cleaner, cartons, shed, giraffe, popsicle, wooden cat, plates, eight little paintings, owl, banknote). Add
yours there, never in a file of your own (`guest()` is somebody in a seat, six people, four moods; `clap()` their hands; `mask()`, `granny()`). A title in `ITAL` fits when size times letters is under 165, handwriting of 18 letters at 6.3. Nothing touches an edge, no word is covered, no invented figure, no brand.

## 6. Voice, preview, film

```bash
$F plans $FILM/today.py; $F used sp-lift       # writes the plan; says which clips must change
(nohup $T ask sp-lift > $FILM/w/ask.log 2>&1 &)     # the voice drops half of the requests: this asks again until it is there ("ready 7 sentences")
$T light liftA liftB liftC liftD               # light copies of the cards, for the preview
$F preview sp-lift                             # 10 seconds. OPEN r/sp-lift/s.jpg: three pictures of every shot
(nohup $F render sp-lift > $FILM/w/render.log 2>&1 &)      # 2 to 4 minutes; meanwhile the caption. Two at most at the same time
$T levels sp-lift                              # about -15 LUFS, peak under -3
$T peek r/sp-lift/reel.mp4 w/p.jpg 8 170 0.05 1.6 3.2 5 7 9 11 13 15 17 19 21 23 25 27 29      # OPEN IT: sixteen moments of the finished film
```

Look with the eyes of somebody who scrolls: does the first picture stop a thumb? Does each picture show what the voice says at that moment? Is a face cut, a word covered, a shot dark, or empty, or twice the same? Change it and look again. A film that is only "correct" is not queued.

## 7. The caption and the queue

`$FILM/posts.py`:

```python
from captions import GO, story
POSTS = {'sp-lift': story(
    'Five ducks fill this hotel lobby twice a day.',                                       # the title, nine words at most
    ['Every day at eleven,|the lift opens.', 'People get there early,|to sit in a lobby.', 'A reason to come|at your quiet hour.'],      # three points, ten words each at most
    'how a hotel fills its lobby at two fixed hours, every day, with something people want to see',       # what whoever watches takes away
    [0, 2, 3, 5, 8],                                                                       # five shots, counted from 0: cover, three points, last
    'It began in the thirties, with three ducks.\n\n' + GO + '\n\nSources: Atlas Obscura, Audubon.',      # two sentences, then GO, then who says so; 70 words at most
    '#hotel #hotelmanager #hospitality #memphis', ['Atlas Obscura', 'Audubon'],            # three or four tags
    ['atlasobscura.com: every day at 11 and at 17 …', 'audubon.org: …'])}                  # every fact, and where it was read
```

```bash
git -C .. sparse-checkout add "/social-cloud-backup/queue/sp/2027-01-02/"        # the folder of the day, once
$F post sp-lift 2027-01-02 2 check             # reads the caption; nothing is written in the queue
$F post sp-lift 2027-01-02 2 "Finished film looked at on sixteen moments: …"     # what you looked at, 40 letters or more
```

Good Message Studio: `from captions import gms`, brand folder `gms`; `editorial/real-footage/gms-mistaken.post.json` shows a finished one. The free hoodie photos: `$P editor-kit/gms_photo_item.py cards 2027-01-04`.

## 8. Notes, checks, push

1. `editorial/real-footage/FOOTAGE.md`: one paragraph at the end: the film, the clips with their seconds, "not before <day + 20>", what to avoid.
2. Your row of `VIDEO_FILM_TASKS.md`: "done", with the title. This page: take the story off the list below, write the seed, add the ideas you found and did not use, with their sources; correct any line that failed you.
3. ```bash
   cd $W/soc && git add --sparse social-cloud-backup/editorial/sources/2027-01-02-lift; git add -A && cd social-cloud-backup
   $D sums "sp-2027-01-02-\d+"                   # must end with "0 wrong"
   export COMMIT_TRAILERS="<the trailer lines your session was given, nothing else; no name of an AI model in the text>"
   (nohup bash editor-kit/publish.sh "SocialPerks, 2 January slot 2: the ducks of a hotel's lobby" social-cloud-backup/queue.json > $FILM/w/push.log 2>&1 &)      # one or two minutes: merges, runs every test, pushes
   ```
   The log must say ALL GREEN and then a commit; `git status -sb | head -1` must not say "ahead". Two people wrote on the same table: keep both rows.
4. The next run of the publisher (about every 55 minutes) must be green: `gh api "repos/emanuelconti/claude-restaurants-/actions/workflows/social-cloud-backup.yml/runs?per_page=2" --jq '.workflow_runs[]|[.status,.conclusion,.created_at]|@tsv'`. If it is red because of you, correct it at once.

## 9. The report

In Italian, five lines at most, plain words: which stories were made and when they go out, what won since yesterday, what is still open. No promise of views, followers or sales.

## Seeds, and stories ready to be told

Highest seed used: 154.

The facts below were read in at least two places on 29 December 2026. Take one, look at its links again, tell it, delete it from here. One told already is never told again: `$D said` knows.

**SocialPerks**

- **"To enter this club, you talk to an owl."** The Magic Castle, Los Angeles: no door to be seen in the hall, one speaks to an owl on a shelf and the bookcase opens. Only members and those they invite come in. The words said to the owl are not agreed upon: do not say them. Draw it: `owl()` in `things.py`. Same street as the telephone for popsicles (told for 31 December): not before 8 January. [National Geographic](https://www.nationalgeographic.com/travel/article/inside-hollywoods-magic-castle-exclusive), [The Week](https://theweek.com/articles/445411/conjurers-club), [Time](https://time.com/archive/6628216/nightclubs-some-enchanting-evening)
- **"In Kyoto, this door opens only if a friend brings you."** Old teahouses refuse who comes for the first time; one needs a regular who answers for them; it is a matter of trust, not of money. Not confirmed, so leave it out: that the bill goes to who introduced you. Some now take everybody: say "many", not "all". [Japan Royal Service](https://japanroyalservice.com/blog/ichigensan-okotowari-explained-how-introduction-only-dining-works-in-japan-and-how-to-approach-it-with-respect), [Japan Handbook](https://japanhandbook.com/how-to-book-a-private-geisha-dinner-in-gion-etiquette-costs-and-connections/), [Atlas Obscura](https://atlasobscura.com/places/ichiriki)
- **"This café gives free coffee to people it likes."** Pret A Manger, 2015: in place of a loyalty card the staff could give away a number of drinks and food every week to whom they chose; 28% of customers had got something free. For us: a gift works because a person chose who gets it. [Time](https://time.com/3829722/free-coffee-pret-a-manger/), [The Drum](https://www.thedrum.com/news/2015/04/21/pret-manger-ceo-s-clubcard-alternative-staff-can-give-away-free-food-customers-they), [The Week](https://theweek.com/63442/pret-a-manger-reveals-secret-behind-its-free-coffee)
- **"The dish they never forgot was a two-dollar hot dog."** Eleven Madison Park, New York: guests on their last day say they never had a street hot dog; Will Guidara runs out to buy one, the kitchen plates it. "No one had ever reacted to anything I served them better." Not said by two sources: the airport, four pieces. [CNBC](https://www.cnbc.com/2022/11/22/will-guidara-ted-talk-how-unreasonable-hospitality-can-help-career.html), [Total Food](https://totalfood.com/will-guidara-qa/), [Commoncog](https://commoncog.com/c/cases/eleven-madison-park-creating-legends/)
- **"These meatballs sell sofas."** The head of food of IKEA in the United States, 2017: meatballs called "the best sofa-seller", because it is hard to do business with hungry customers. Say "a furniture shop", show no logo. [Fast Company](https://www.fastcompany.com/40400784/ikeas-big-bet-on-meatballs), [Fortune](https://fortune.com/2017/04/18/ikea-standalone-restaurant-meatballs/)
- **"People queued at five in the morning for a pastry."** New York, 2013: the cronut, 5 dollars, two a person, sold again for up to 100. Fifty on the first day. For us: a queue is made by a limit, and yours is one hour a week. [NPR](https://www.npr.org/2013/07/13/201807306/crazy-for-cronuts-picking-apart-the-tasty-trend), [NBC](https://www.nbcnews.com/business/100-cronut-chef-crack-down-delivery-service-scalpers-6C10331959)
- **"This red light fills a shop."** Krispy Kreme: when the "Hot Now" light is on, the doughnuts are just out. No figure on sales exists, the year it began is not agreed. [the maker's history](https://www.krispykreme.co.uk/our-history), [Tasting Table](https://www.tastingtable.com/1005777/the-meaning-behind-krispy-kremes-iconic-neon-sign)
- **"Every cleaner here can spend $2,000 on you."** Ritz-Carlton: anyone on the staff may spend up to that to put a guest's problem right; its founder says nobody ever spent it all, they bought breakfast or sent cookies. Same hotels as the toy giraffe (28 December): not before 20 January. [Wharton](https://knowledge.wharton.upenn.edu/?p=18376), [Hospitality Net](https://www.hospitalitynet.org/opinion/4102475/an-empowerment-lesson-from-the-ritz-carlton)
- **"This salon owns no scissors."** Drybar, 2010: no cut, no colour, only blow-drying; expected 30 or 40 a day and did 70 to 80. Salon clips rest until 20 January. [Entrepreneur](https://entrepreneur.com/business-news/how-drybar-went-from-side-hustle-to-255-million-business/479745), [Wikipedia](https://en.wikipedia.org/wiki/Drybar)
- **"You enter this bar through a phone booth."** PDT, New York, since 2007, inside a hot dog shop. From the middle of January. [Time Out](https://timeout.com/newyork/bars/pdt), [Resy](https://blog.resy.com/2022/06/the-speakeasy-is-dead-long-live-the-speakeasy/)
- **"The first thing baked in space was a hotel's cookie."** DoubleTree gives a warm one at the desk; in 2019 its dough was baked on the space station. [Hilton](https://stories.hilton.com/releases/doubletree-by-hilton-chocolate-chip-cookie-first-food-baked-in-space), [Smithsonian](https://www.smithsonianmag.com/smart-news/sweet-first-astronauts-bake-cookies-space-180974065/)
- **"This chair loses €12,480 a year."** A sum anybody can do: four empty hours a week at 60 euros, 52 weeks. Written on a card as a sum, called an example. At most one of these a week.
- To be checked before use: the sushi restaurant taken out of the guide because nobody can book it; the hotel cat of the Algonquin; the dinner in the dark served by blind waiters. Not to be used: the goldfish lent by a hotel (over since 2018), a bar that throws out bankers, prices that change on Tuesday.

**Good Message Studio** (the last words are the hoodie's)

- **"We asked aliens if they had eaten yet."** The golden record on the Voyager probes, 1977: the greeting in Amoy asks "have you eaten yet?". Voyager 1 is one light-day away since November 2026. Never show the greeting written, never a face of the record. → *You are not alone.* [NASA](https://science.nasa.gov/mission/voyager/golden-record-contents/greetings/), [JPL](https://www.jpl.nasa.gov/news/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/)
- **"Bees play football. For no reason."** London, 2022: bumblebees rolled little balls again and again with nothing to win. → *Do what makes you happy.* [Queen Mary University](https://www.qmul.ac.uk/news/latest-news/2022/se/first-ever-study-shows-bumble-bees-play.html), [National Geographic](https://www.nationalgeographic.com/animals/article/bees-can-play-study-shows-bumblebees-insect-intelligence)
- **"Its mistake saved it four times."** The tower of Pisa leans because the ground is soft, and the same soft ground kept it standing through at least four strong earthquakes. → *Imperfection is natural.* [Bristol University](https://www.bristol.ac.uk/news/2018/may/tower-of-pisa.html), [ScienceDaily](https://sciencedaily.com/releases/2018/05/180509105004.htm)
- **"The loneliest whale sings a note nobody else sings."** 52 hertz, heard since 1989; others can hear it, and since 2010 there are signs of a second one, not certain. → *You are not alone.* [WHOI](https://www.whoi.edu/oceanus/feature/a-lone-voice-crying-in-the-watery-wilderness/?id=4721), [Smithsonian](https://www.smithsonianmag.com/smart-news/maybe-worlds-loneliest-whale-isnt-so-isolated-after-all-180955005/)
- **"These trees survived the bomb."** Hiroshima: ginkgos a little over a kilometre from the centre budded again and are alive; about 170 surviving trees within two kilometres. Quiet and respectful, no joke. → *Everything will be okay.* [City of Hiroshima](https://www.city.hiroshima.lg.jp/site/english/138806.html), [UNITAR](https://unitar.org/hiroshimas-green-timeless-legacy-article-nassrine-azimi)
- **"They repair broken cups with gold."** Kintsugi, Japan: the break stays in sight. The shogun's bowl is a legend: leave it out. → *Imperfection is natural.* [World Economic Forum](https://www.weforum.org/stories/2019/11/japanese-art-principle-failure-success-kintsugi/), [Japan Up Close](https://japanupclose.web-japan.org/techculture/c20240326_1.html)
- **"This rat had chocolate. It opened the cage first."** Chicago, 2011: rats learned to free a trapped companion, and shared the chocolate. No picture of a laboratory: draw it. → *Be kind.* [University of Chicago](https://news.uchicago.edu/story/helping-your-fellow-rat-rodents-show-empathy-driven-behavior), [NPR](https://www.npr.org/2011/12/09/143304206/cagebreak-rats-will-work-to-free-a-trapped-pal)
- **"Cows have best friends."** Northampton, 2011: next to the companion they prefer their heart beats slower. → *You are not alone.* [VegNews](https://vegnews.com/2011/7/cows-stress-when-separated), [Interesting Engineering](https://interestingengineering.com/culture/cows-need-a-best-friend-too)
- **"A crow goes snowboarding. Twice."** Ravens and crows slide down snowy roofs and climb up to do it again. → *Do what makes you happy.* [Audubon](https://audubon.org/news/crow-snowboards-rooftop-proving-yet-again-corvids-are-smarty-pants), [Scientific American](https://www.scientificamerican.com/blog/thoughtful-animal/snowboarding-crows-the-plot-thickens/)
