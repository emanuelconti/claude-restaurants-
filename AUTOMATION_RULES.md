# How every automation works together (all Claude and Codex sessions, read this first)

Owner, 22 December 2026: "deve sempre tutto automatico, non mi deve chiedere più niente", "smooth, silenzioso, impeccabile", "coordinati con altri Claude e Codex". This file wins over every older line about approvals, listening and alerts, in every file of this repository.

## 0. Videos only, made like the ones people watch (owner, 26 December 2026; wins over every older line on formats, also inside a routine's own prompt)

"Prendi i video che fanno più views, sempre, ogni giorno. Replica quelli, non quelli che fanno 0. E ottimizzali." He sent the three Instagram grids that morning. The numbers are in `social-cloud-backup/performance/VIEWS.md`: Reels 57 to 1,550 views, photo carousels 0 to 15.

- **No carousel is made, drawn or queued any more, on any account.** From 26 December the publisher sends only Reels to Instagram, Facebook and YouTube (`policy.VIDEO_FROM`). The carousels still in the queue stay there unpublished: each one is a slot for a new Reel. Threads and Pinterest go on with what is in the queue.
- **Every new Reel copies a video that has views.** `"model"` in its spec names it with its number ("snake, 1,550 views"). First the ones of the same account in `VIEWS.md`, then the best of `performance/OPTIMISATION.md`: the videos with most views are also the ones with most likes, so likes are enough to choose. Three new versions of a winner, never a third version of something that stayed under 100.
- **What to copy is the skeleton, not the footage:** other subject, other clips, same way of telling it. The skeleton of the two that took off, against the ones that stopped at 110 to 170:
  1. frame 1 is a tight, bright close-up of exactly the thing the title names, already moving;
  2. 9 to 11 different shots in 12 to 17 seconds, a cut every 1.3 to 1.9 seconds;
  3. one story that gets bigger at every line, in sentences of 2 to 5 words;
  4. a person everybody knows ("Every group has one.") or a stake bigger than life ("built to look for alien life");
  5. the last line turns to whoever watches: someone to send it to, or a side to take.
- **One "Explained" Reel a day for each account, beside the replicas** (owner, 26 December, evening: "video che hanno uno scopo, non a caso, per ogni profilo... che fanno stare attaccati allo schermo, non troppo brevi, eccezionali", after @curiosita.lab, 110K followers with 100 posts). A question everybody has wondered about, then the answer with a number and a strange part: 25 to 40 seconds, a new shot every 1.5 to 2.5 seconds, the word being said lights up. It is the one exception to the 12 to 17 seconds above. How it is told, purposes and questions: format 18 of `social-cloud-backup/editor-kit/VIRAL_FORMATS.md`; examples in `social-cloud-backup/editorial/real-footage/`: `joystick.json` (Sowld), `eatmore.json` (SocialPerks), `gms-oldfriend.json` (Good Message Studio). Whoever opens the queue first and finds today or tomorrow without one claims it in `VIDEO_FILM_TASKS.md` and makes it. One done well, or none that day.
- **Every Reel of every format has a purpose,** written in `"gives"` before it is made: what the viewer knows, feels or does after it. No sentence, no Reel.
- **The title stays inside the picture of the profile:** the grid shows the middle of the cover, from 240 to 1,680 pixels of 1,920. `clipreel.py` refuses a hook outside it.
- **How many:** good Reels first, then many. The goal is 6 a day for SocialPerks and Sowld and 10 for Good Message Studio, up to the hours of the day (8, 8 and 16); a day with fewer spreads them up to the evening by itself (`policy.paced`). Caps do not change. `editor-kit/photo_desk.py days` shows what is missing.
- **How:** `social-cloud-backup/editor-kit/film/README.md`: one kit for the whole way, from the idea to the queue (find the clips, cut them, plan, voice, preview, render, caption, slot of a queued list). Example plans of the three accounts are inside. A Reel takes the place of the list queued in its slot. A strong Reel queued far away goes out earlier with `editor-kit/move_reel.py`.
- **Every day:** whoever opens the queue first reads `VIEWS.md` and `OPTIMISATION.md`, writes in `editorial/optimisation-<date>.md` which video won and which three versions of it are being made, and makes them. When the owner sends new screenshots, whoever reads them adds the numbers to `VIEWS.md` the same minute.

### 0b. The picture does the work, and it sells (owner, 26 December 2026, night; wins over section 0 where they differ, above all on captions)

"Come il video di Sowld con quasi 30 like, quasi 30 mila views oggi: non generici, super moderni, strappano milioni di views. Anche su SocialPerks e Good Message Studio... clonare persone con le felpe... quelli dove apparivano e sparivano persone... non montati con scritte sopra sempre, ma cose che attirano attenzione e che portano a vendere." The shop has had 207 visits in 30 days, 48 of them from social, and not one order: a Reel that nobody can buy from is half a Reel.

1. **The model: "This hole was built to switch off gravity."** (Sowld, 26 December, slot 5; `editorial/real-footage/gravity.json`; 26 likes on the first day and almost 30,000 views as the owner read them), then "This plane was built to swallow rockets." and the snake (1,550). The shape, now for all three accounts: **"This <thing you can see> was built to <what nobody expects>."** The thing is already doing it in frame 1; six or seven short sentences, each fact bigger than the last; a number the body can feel ("132 metres down", "at 180 kilometres an hour"); one silly comparison from everyday life ("foam beads, like in a beanbag"); a last question everybody wants to answer ("Would you ride it?"). 14 to 20 seconds.
2. **No generic picture.** People smiling at a table stop nobody any more. Every shot is something rarely seen: speed, height, fire, water, machines, the inside of a thing, hands doing something difficult, a place that looks impossible, the same person six times. If a shot would fit another Reel just as well, look for another shot.
3. **Almost no words on the picture.** The hook, 7 words at most, gone within 2.5 seconds. Then at most three key words or numbers in the whole Reel. Then the last line. No caption under every sentence, "Explained" Reels included: the voice says it, the picture shows it, and whoever wants captions turns on the ones of the app. In a plan (`film/plan.py`) a sentence with `show=False` is said and not written.
4. **Every Reel ends in a place where one can buy or ask.**
   - *Good Message Studio:* the real hoodie is inside the story, not after it. The message printed on it is the last sentence of the story, readable for two seconds or more. Voice: "Link in bio." The caption names the product. On Facebook the link opens that very hoodie. At least two Reels a day out of ten have the hoodie as the hero from the first frame.
   - *SocialPerks:* three Reels a day out of six are about a place of the kinds we work for (hair and beauty, spa, tattoo studio, hotel, cocktail bar or rooftop, Pilates or private training, boutique, optician, perfumery) that people cannot stop talking about, so that whoever owns one watches to the end. Last line: "Turn your customers into your marketing team." and `trysocialperks.com` on the screen. Never a bill, a discount or a customer who is asked for something.
   - *Sowld:* the machine, and the question at the end. It is the account that brings strangers: keep it free of advertising.
5. **People who appear, disappear or multiply.** Without any AI service: `editor-kit/film/clones.py` puts the people of our own product photos, cut out, into a scene, as many times as wanted, each in another colour, in and out on the beat (`gms-strangers`, `gms-sixsigns`); `editor-kit/film/vanish.py` makes the people of a real shot disappear and come back one by one, for SocialPerks above all (`disappear`: a studio that empties on a Tuesday and fills up again). The film with real people who change while they move is made with Google Flow in the owner's Chrome (`flowkit/README.md`), by whoever has it.
6. **Did it sell?** For Good Message Studio the visits and carts of each Reel can be read in Shopify by campaign (the Facebook link carries the id of the item). Whoever can read the shop writes the numbers in `performance/VIEWS.md` next to the views: a Reel with 200 views and 5 visits beats one with 2,000 and none.

### 0c. Exceptional stories on Good Message Studio and SocialPerks (owner, 27 December 2026)

The owner repeated that both accounts must be as interesting and visually exceptional as the Sowld videos that are beginning to spread: no random, generic montage held together by writing. Analyse the results and correct the work every time. The picture must contain a surprising action and a specific story worth staying for; the actual product and a route to buying or asking belong inside that story. A static product picture with rain or another effect is not enough on its own. Reject a weak draft before it enters the queue, even after rendering it. Record actual measured views and campaign visits separately; never promise that a new Reel will go viral or claim sales from views. Section 0b's sparse words, factual sources, rights and product checks still apply.

### 0d. A true story first, the product last (owner, 27 December 2026, afternoon; wins over 0b and 0c where they differ)

"Stiamo competendo con gente che posta milioni di video al giorno. Quelli di Sowld stanno diventando interessanti; quelli di SocialPerks e Good Message Studio sono stupidissimi. Pensa sempre alla qualità: trova video e cose già esistenti, super interessanti, che poi portano ad acquistare, ma non parlare del prodotto subito, perché se no nessuno acquista. Con uno scopo, non a caso, con un hook finale." So, on these two accounts:

1. **The story is the video.** One true story, so good that somebody who will never buy anything sends it to a friend. Its strangest picture is the first frame, its strangest fact is the title. The product is not shown and not named in the first four fifths.
2. **The last turn sells.** One sentence brings the story to the person watching ("You don't need actors. You have customers."), then: SocialPerks "Turn your customers into your marketing team." with `trysocialperks.com`; Good Message Studio the real hoodie whose printed message is the last word of that very story, readable for two seconds, "Link in bio." If the message does not close the story, it is the wrong story for that hoodie.
3. **Films that already exist, not scenes made to look like something.** Old films, science, space, animals: the thing itself, filmed when it happened. `editor-kit/film/past.py find "words"` searches the public domain (US National Archives, Prelinger, films of the US government) and `past.py cut` makes those old seconds sharp and upright and `film.py nasa "words"` the NASA library; open journals (PLOS, licence CC BY: name the authors in the caption) film animals nobody else films. A stock shot only joins two real ones. Never YouTube, news agencies, licences NC, ND or SA, never a living private person who can be recognised.
4. **Two series, so that people know whose video it is.**
   - *SocialPerks, "how people really fill a place":* true stories about crowds, friends and word of mouth. The bowl that left every shop and was sold only in living rooms; the shopping cart nobody wanted until models pushed it around the store; fifteen people who stare at an empty window and make 86 % of New York look up; the tyre maker who gave away a restaurant guide so that people would drive.
   - *Good Message Studio, one true story for each printed message.* "Be kind.": the pilot who dropped chocolate on Berlin. "You are not alone.": the penguins who take turns in the cold, the rover NASA called a thousand times, the record that asks the stars in Hokkien if they have eaten. "Everything will be okay.": the cone that opens only in a fire. "Imperfection is natural.": the tower saved from earthquakes by the mistake that makes it lean. "Do what makes you happy.": the animals that slide in the snow for no reason.
5. **Not made any more on these two accounts:** a hoodie from the first frame, rain or fire behind a product photo, "Every group has one." and "red flag" lines over stock people, texts to send, any Reel whose pictures would fit another Reel just as well.
6. **How we compete with a million videos a day: fewer, and none of them ordinary.** Good Reels a day: SocialPerks 4, Good Message Studio 6, Sowld 6 (`GOAL` in `editor-kit/photo_desk.py`). An hour without a post costs nothing, an ordinary Reel costs the account. When `turns` shows no hole, the work of a run is to replace the weakest Reel still in the queue of these two accounts with a story ("instead_of" with its exact title). One finished story a run is a good run.
7. **When a story goes above the median of its account,** the next day has two more of the same series, never the same story again; two in a row below it, and the way of telling changes.
8. **Strangers first (SocialPerks, from 28 December, one story a day):** `"trial": true` in the post sends the Reel as a trial Reel: Instagram shows it only to people who do not follow us and gives it to the followers by itself if it does well (Meta, IG User Media reference, `trial_params`). Its first viewers decide how far a Reel goes, and the thousand followers of SocialPerks do not react. A trial Reel is not in the grid of the profile until then. If the account cannot do it, the publisher sends the same Reel as an ordinary one. After a week compare the views of the two kinds in VIEWS.md, then all of them or none.
9. **The films of the Prelinger Archives have their words already written** (`<id>.asr.srt` in the files of archive.org): read them before choosing a film, half of the stories are in there.

### 0e. SocialPerks: videos that bring clients, alternated with what is already there; nothing is thrown away (owner, 27 December 2026, 21:13 to 21:20; it wins over 0, 0b, 0c and 0d)

"Che cosa stai postando? Perche' posti cose con l'inchiostro o gente che arrampica che non c'entra? Ne va della mia carriera. Devi fare video che davvero attirino l'attenzione, che mi facciano guadagnare clienti." Then: "postali, pero' mettine altri e li alterni", "mai buttare niente!!!", and about the figures of light on black of 11 to 13 December: "non quegli omini di led".

1. **Nothing in the queue is thrown away, on any account.** A post that is ready goes out. When a better video needs its slot, the old one is moved to a free slot later (`editor-kit/move_reel.py`), never set aside for being ordinary and never overwritten.
2. **One and one:** on SocialPerks a new video about a venue, then one of those already in the queue, all day long. Never two of the old kind in a row when a new one exists.
3. **The test for every NEW video, before anything is made:** a person who owns a bar, a gym, a studio or a salon sees their own problem in the first three seconds (an empty room, a quiet hour, ads nobody looks at, a queue in front of the place next door). A joke between friends, a tattoo, a climber or a history lesson does not pass, however good it is.
4. **With characters**, as the other Claude was making them (`drawkit`, `flowkit`), not with the mannequins of light on black.
5. **The end is always for the owner of a place:** what their clients can do for them, "Turn your customers into your marketing team.", `trysocialperks.com`. Every fact with its source in the caption; what is only an example says so, never "our clients".

### 0f. SocialPerks: the product said right, a hook nobody can scroll past, real people, a reason to click (owner, 29 December 2026, 11:17; it wins over 0 to 0e where they differ)

With "A new member. First month paid by someone else." in the picture (a stock clip of a gym under three white boxes, 6 views): "sbaglia pure il concept e mette video del tutto a cazzo, bruttissimi, che non diventano virali: non hanno un hook eccezionale, persone, cose interessanti, e non portano a schiacciare sul sito e acquistare." Then: "per le vacanze un 30 al giorno a profilo?"

1. **The product is the one of section 6, rewritten today.** The videos sold "a month already paid by a friend" because section 6 still described the product of November. Whoever finds an old sentence in a queued item holds that item and replaces it.
2. **Never again on this account:** a stock clip with a sentence in white boxes over it, and nothing else; two friends and a joke as a NEW video; a first line that could belong to any page.
3. **What a new one is.** (a) First second: a true thing that sounds impossible AND is the problem of whoever owns a place: an empty seat, a dead hour, a room with nobody, a queue next door ("Two seats on this rocket flew empty."). (b) People and faces, in films where it really happened, or drawn. (c) Each sentence makes the next one necessary; numbers with their source in the caption. (d) One sentence brings it to the viewer's own Tuesday at four.
4. **The end is the site at work, not a slogan alone:** four to six seconds of our own page while somebody writes when their place is empty and the plan comes, the voice says what to do ("Write your empty hour. It gives you the plan."), `trysocialperks.com` stays on the screen. A thing to do now, that costs nothing, is why somebody clicks.
5. **The jokes that are already in the queue are not thrown away (0e):** they are on hold (0h).
6. **Up to 30 a day per account until 15 January** (section 0g), in steps (`policy.py`), as many as there are good ones: the number never justifies a weak video. The first refusal of a network stops that channel, as always. How it works, since 29 December, 17:00 UTC:
   - **The profile, one an hour from 30 December to 15 January:** SocialPerks at minute 47 from 9 to 23 in Madrid (slots 1 to 15), Sowld at minute 23 from 8 to 23 in Paris (slots 1 to 15), Good Message Studio as it was (16 hours, slots 1 to 20). A day with fewer posts spreads them over its hours by itself. From 16 January ten hours a day.
   - **The lane for strangers (trial Reels, slots 21 to 40) is closed since 30 December (0h).** `policy.STRANGERS_STEPS` says 0; the code and its tests stay.
   - `photo_desk.py turns` counts slots 1 to 15 for SocialPerks (Claude 879) and Sowld (Claude mim); `order` shows the hours.

### 0i. Real pictures, real sound, no synthetic voice: exceptional or nothing (owner, 30 December 2026, 13:47 UTC; wins over 0 to 0h)

With our Reel "300 people go to the Oscars just to sit down." in front of them: "che senso ha, devono essere eccezionali". On "This bedroom costs $50,000 a night.", drawn: "non è realistico, non è ultra lusso: un video reale, come in Sowld". And: "spunta pure AI content, trova il modo di farli eccezionali", "non sti cloni che fluttuano". The models they sent: **gatewaytomarz** (the real rocket, filmed from very close or from below, filling the picture; Reels of 14.2, 4.4 and 3.1 million views, no writing on the cover) and **curiosita.lab** (one question, drawings that fill the screen, a small line at the top).

1. **No synthetic voice in a new Reel, on any of the three accounts.** The "AI content" label comes from that voice, and it is right that it does: a Reel with a synthetic voice stays declared, always; nobody touches `voiced`, `voice_source` or `ai_generated` to make the label go away. Without a synthetic voice there is nothing to declare. A voice may be only a real one: the owner's own recording, or the people heard in a NASA film.
2. **What is heard is what is seen:** the real sound of the thing when the film has it (engines, water, a countdown), otherwise music. A realistic noise is never invented over real pictures.
3. **What is read is little:** the first line says what it is, then one short line at a time, always in the same place near the top, white letters without boxes, the words that count heavier. 25 to 45 words in the whole Reel.
4. **Real pictures of the very thing we speak of.** Luxury is filmed, never drawn. No stock clip of people who act a story, no two friends at a table, no scene that could belong to another Reel.
5. **Drawings only for a strong curiosity** ("what would happen if..."), told as curiosita.lab does; never its drawings, words, characters or music.
6. **No people cut out of their photo.** A Good Message Studio Reel ends on the whole real photo of the shop, with its own background.
7. **Sowld keeps its concept** ("This <machine> was built to <what nobody expects>."): only the voice goes, the machine is heard instead.
8. **SocialPerks still ends on the name, the bio and the empty hour**, written on the screen.
9. **A hole is better than a weak Reel.** The Reels of the old kind went back to the reserve (from 1 December 2027, on hold, none deleted) with `editor-kit/reserve.py`. No session fills a hole with a stock clip and a synthetic voice, not even a scheduled one: whoever has no exceptional film leaves the slot empty and says so.

### 0h. The concept that works, on SocialPerks too, and every Reel sends to the bio (owner, 30 December 2026, 08:46 to 08:50 UTC; wins over 0 to 0g where they differ; 0i wins over it)

"I video SocialPerks devono avere senso come quelli di Sowld andati virali [...] e portare comunque al sistema, trova il modo, citarlo [...] che vada in bio e inizino a usarlo." "Non scenette a cazzo, ma cose che davvero attirano attenzione." "Non cambiare il concept che sta funzionando di Sowld: l'ultimo video non c'entra, è differente." (The last one was “It worked yesterday.”, a joke on office clips.)

1. **Sowld has one concept and it is not touched: "This <machine> was built to <what nobody expects>."** The real machine, filmed while it does it, a number the body can feel, the question at the end. No jokes about engineers, no POV, no office clips, no line in quotation marks.
2. **SocialPerks has the same concept, with the things people built to move people:** a hole in a wall that sold wine, a button that does nothing, a hotel made to melt, a bar that takes your shoe. **First of all the places people dream of and the records** (owner, 09:01 UTC: "questo è il miglior hotel di tutto il paese, o la miglior palestra [...] contenuti luxury [...] cose che la gente like e segue la pagina"): "This bedroom costs fifty thousand dollars a night", "The best restaurant in the world is a barbecue"; each one belongs to a kind of venue we want: hotel, restaurant, bar, spa, salon, gym. It exists, it is seen in the first second while it does it, two sources say it. Filmed where it is; drawn full screen (`drawkit/`) only when no film of it exists. No scene with actors, no friends at a table, no joke, no line in quotation marks.
3. **Every SocialPerks Reel ends in the same three steps, seen and said:** the name SocialPerks spoken; the link in the bio touched by a finger; the empty hour written on our page and the plan that comes (in `film/plan.py`: `*END` closes the sentences, `*bio(n, kind)` the shots, n being the number of END's first sentence). The sentence before it is the hinge: the thing of the story against the viewer's own empty chair.
4. **The jokes still in the queue of SocialPerks and Sowld are on hold,** none is deleted. No session queues a new one. **A hold stops the whole day of its account, not only its Reel** (`controller.py`: an account with a post on hold in today's list publishes nothing). It happened on 30 December: a hold written on a joke already out closed Sowld from 08:51 to 09:22 UTC. So whoever writes a hold (a) never writes it on a post that is out, and (b) in the same commit moves that Reel away from the days that are coming: `move_reel.py` takes the hold along. The held jokes of Sowld and those of SocialPerks up to 3 January wait in the reserve, from 1 December 2027 on. **Still in their days, to be replaced or moved before that day begins: SocialPerks 4 to 9 January** (each of those days needs a good Reel first: the last Reel of a day cannot be moved).
5. **Everything is an ordinary Reel, on the profile; trial Reels are closed** (owner, 08:53 UTC, with Instagram's page of the trial Reels: "perché spuntano in trial reels? [...] pubblica sempre [...] e non si possono mettere in normali?"). No slot from 21 on, no `"trial": true`; this wins over every line below that sends something to strangers only.
6. **Always publishing: no hour of the profile stays empty.** First a new true story; where none is ready, a second opening of a film already told (`plan.again`: another first sentence, first shot and title), at least ten days after the first.

### 0g. As many as there are good ones until 15 January, then ten a day (owner, 30 December 2026; it wins over every older number)

"Per queste vacanze, almeno fino al 10/15, facciamone uscire tantissimi; poi sempre tanti al giorno ma pochi meno." The same morning: "15 normali per ogni profilo durante il giorno, sempre con le routine", "non far bloccare il profilo", "facciamo milioni di views, non far diminuire la performance per spam".

| Until 15 January | On the profile, a day |
|---|---|
| SocialPerks (Claude 879) | 15, one an hour, slots 1 to 15 |
| Sowld (Claude mim) | 15, one an hour, slots 1 to 15 |
| Good Message Studio (Claude 96 slots 1 to 8, Codex 9 to 16) | 15, one an hour |

From 16 January ten a day on each profile. The hours are in `policy.py` (`HOLIDAY_TO`, `AFTER_HOURS`), `photo_desk.py turns` counts what each one still owes: nobody asks, nobody waits.

1. **The number is reached by making more good ones, never by queuing a weak one.** An hour without a Reel is better than a Reel like the one with 6 views (0f).
2. **Every good SocialPerks film is made twice:** the second time with another first sentence, another first shot and another title (`plan.again`), at least ten days later, in an empty slot of the profile. It costs one sentence and one render, and it tells which opening works.
3. **What stands at the top is the answer to "why should I stay":** something true that sounds impossible, seen in the first second. Three kinds in turn, never two of the same kind one after the other: a true story filmed where it happened, a question answered with drawings that fill the screen (`drawkit/`, after @curiosita.lab), a thing built for a reason nobody expects.
4. **The profiles stay healthy:** nobody shortens the time between two Reels, nobody publishes by hand, a refusal of a network stops that channel and stays written in `state.json`. The burst of 30 December (`RUSH_DAYS`, one every 8 minutes until 11:00 UTC) was asked by the owner for that day only.
5. **Whoever has finished helps:** the nearest hole of another account, with a row in `VIDEO_FILM_TASKS.md` (at most 4 slots, free after 3 hours).

## 1. Nothing waits for the owner
- No Reel, carousel or post waits for the owner's OK or for his listening. Never write a hold whose reason is "waiting for the owner". The rule of 12-13 December (complete listening by the owner) is cancelled.
- Whoever makes an item checks it and decides: look at the finished frames, decode the audio, `controller.py --validate`. Good: it goes in the queue and is published. Not good: fix it or replace it, then publish. Record in `reel_qa` / `qa` what was really checked, never a listening that did not happen.
- A hold in `editorial_holds.json` is only for a real defect (wrong fact, rights, excluded product, ugly or empty look), says what to fix, and any session may fix the item and remove the hold in the same commit.
- Everything else still stands: true facts, photo rights, excluded products, AI label, daily caps, no spam.

## 2. Silence
- No push notification and no message to the owner for: usage limit reached, a run that did not start or stopped halfway, a missing tool, connector or repository, an empty day, a held item, a failed clone or push, a normal finished run. Write it in the repository if another session needs it, reply "—", stop. The next run continues.
- The only push allowed: a social network itself blocks or limits an account (a new `platform_block:` in `social-cloud-backup/state.json`), or a login token of a network has expired and only the owner can renew it. One push per event, sent by the daily check only, never repeated.
- After a usage limit nobody catches up in bulk: the next run does its normal work.

## 3. Who does what: everybody makes videos (owner, 26 December 2026, evening; wins over every older split, also inside a routine's own prompt)

"Perché stanno facendo tutto gli altri? Tutti dovete fare, tutto impeccabile, mettete regole." On 26 December two chats held whole days with two claims, so the others found nothing free and made nothing. From now on nobody waits for anybody: each of the four has its own slots.

| Who (the address your session shows for its user tells which one you are) | Its part, every day | Reels a day |
|---|---|---|
| **Claude 96** (scheduled task "A MANETTA", every 4 hours, and the chat with the outreach) | Good Message Studio, slots 1 to 8, **and every hole the other three leave** | 8 until 15 January, then 5, and what is missing |
| **Claude 879** | SocialPerks, slots 1 to 15 (the post for venues of section 6 included) | 15 until 15 January, then 10 |
| **Claude mim** | Sowld, slots 1 to 15 | 15 until 15 January, then 10 |
| **Codex** | Good Message Studio, slots 9 to 16 | 7 until 15 January, then 5 |

- **Owner, 26 December, night: "fai tutto tu".** Claude 96 does not wait for anybody: after its own part its scheduled task fills the nearest holes of all three accounts, four Reels a run, with a row for the slots that are not its own. Whoever of the other three is at work keeps its own part as it is written here: `turns` and the open rows show what is left, so nobody makes the same slot twice. Nobody asks the owner to start or paste anything.
- If the SocialPerks scheduled tasks ("Editor social: tre mercati", "Reel SocialPerks") live in the mim account, the first of the two sessions that reads this swaps the two names here and in `SHARE` of `editor-kit/photo_desk.py`, in one commit.
- **First command of every run: `python3 social-cloud-backup/editor-kit/photo_desk.py turns`.** It says what each one still owes for today and the next three days, and which slots. Your part comes first, nearest day first. Inside your own slots no claim is needed.
- **Your part is done when today and the next three days have all their Reels,** one of them "Explained" (section 0). Then go on up to seven days ahead, then help: take the nearest hole of somebody else.
- **"Nothing to do" is not an answer while `turns` shows a hole of yours.** A run that adds no Reel writes why in `VIDEO_FILM_TASKS.md`, in one line, and what it tried.
- **A claim is only for a slot of somebody else:** one row, at most 4 slots, the ones you make in this run, pushed before you start. Three hours without a commit and it is free. No claims of whole days or "from here on": what rows 114 and 115 had not delivered by 26 December, 20:00 UTC, goes back to the parts above.
- **Nobody leaves a hole:** at 18:00 Madrid, whoever is working takes the empty slots of tomorrow, whoever they belong to. The nightly "BACKUP EDITOR social" does the same.

**Impeccable: a Reel that misses one of these is corrected or left out, never queued.**
1. The first frame shows the very thing the title names, already moving.
2. The whole sheet read, three pictures of every shot, not twelve stills: no words on a face, on hands or on the thing shown; no empty or black shot.
3. Every fact read on its original source, the source in the caption; the number on screen is the number the voice says, at the same moment.
4. Nobody recognisable in NASA films, no brand, no private name on a phone or a sheet of paper.
5. A new title, clips that have rested (`film.py used`), a purpose in `"gives"`.
6. `photo_desk.py sums` says 0 wrong.
7. **Push with `editor-kit/publish.sh`:** it runs `editor-kit/check_clean.sh`, all the tests with only what the publisher has, and refuses to push if one fails. Whoever pushes in another way runs `check_clean.sh` first. After pushing code, look at the next publisher run (`gh run list --workflow social-cloud-backup.yml`): if it is red, correct or revert before anything else. On 26 December from 17:52 to 18:55 UTC a test that needed `soundfile` stopped every account: it had been run only where `soundfile` exists.

| Other jobs | Who |
|---|---|
| Publishing on the networks | Only GitHub Actions ("Social publisher by market"). No session publishes by hand |
| Script of the daily magic Reel | Scheduled task "Copione video Flow", once a day |
| The daily magic Reel, one a day in all, Good Message Studio and SocialPerks in turn | Scheduled task "Video magico del giorno" on the owner's Mac; if `flowkit/daily.json` has no entry for today, any Claude or Codex session that has his Chrome, following `social-cloud-backup/flowkit/PRODUCE.md` |
| Daily check, the only one that may send the push of section 2 | Scheduled task "RIPARTENZA AUTOMATICA" |

- Before working: `git fetch`, read the open rows of `social-cloud-backup/VIDEO_FILM_TASKS.md` and the newest `queue.json`. Outside your own part, claim brand, day and slots in one row, push the row, then work (at most 4 slots, free again after 3 hours without a commit). A claimed slot is never redone.
- One commit carries the item, its media and its queue entry together. An item whose files are missing or changed is set aside with a warning and not published (the rest still goes out), so check with `controller.py --validate` before pushing (in a small clone, which lacks the old slides: `editor-kit/photo_desk.py sums`).
- A failing test stops every post on every account. The publisher has only `pillow`, `numpy`, `certifi` and ffmpeg: a test that needs anything else (`soundfile`, `edge_tts`, playwright) is skipped when it is missing (22 December: one did not, and the 18:17 run published nothing). Before pushing, `editor-kit/check_clean.sh` runs them all in the same clean environment in about a minute; `editor-kit/publish.sh` does it by itself.
- Always merge, never force-push, never touch receipts in `state.json`.
- What has already gone out, on which network: `social-cloud-backup/state.json` (receipts). What is ready for the next seven days: `social-cloud-backup/health.json`. Read both before filling a slot.
- Every Claude account and Codex starts from this file: `CLAUDE.md` and `AGENTS.md` on the default branch of `claude-restaurants-`, and those of `socialperks` and `sowld`, point here.
- Until 1 January 2027 four workflows of `emanuelconti/socialperks` are paused (CI, IndexNow, Outreach leads, Outreach watchdog): the 2,000 free minutes of December are used up and the spending limit is 0, so each run only sent the owner a failure e-mail. Do not enable them earlier and do not enable payments. Meanwhile run `scripts/verify/ci-local.sh` before merging (everything `ci.yml` does, one verdict: merge only on "ALL GREEN") and use the last list on branch `outreach-leads`. The notice to search engines (IndexNow) leaves from Vercel since 22 December: its GitHub job no longer exists.
- `sincronia/landing/vercel.json` only switches off Vercel previews on this branch (each commit sent the owner a "deployment failed" e-mail). Keep it. The real landing page lives on `main`.
- Never clone the whole repository (over 4 GB): `git clone --depth 30 --filter=blob:none --sparse -b codex/social-cloud-backup`, then sparse-checkout what is needed (exact commands, half a minute: `editor-kit/README.md`, section 0). Never `git ls-tree -l` there: it downloads everything. Such a clone empties `queue/` after every merge or branch switch, and a check that looks for repeated photos there finds nothing and says yes. `europe_photo_item.py` reads the missing posts from git by itself (24 December); before `gms_photo_item.py` or `viral_item.py` bring back the days around yours: `git sparse-checkout add social-cloud-backup/queue/<brand>/<date>`.
- Scheduled tasks have their repositories attached since 22 December 2026. If one cannot push, write nothing to the owner: the daily check sees it.

- **SocialPerks address, 22 December 2026:** the site is `trysocialperks.com` (`https://www.trysocialperks.com` in a link, same paths and `?lang=`). Every new SocialPerks caption, end card and link uses it; posts already queued or published stay as they are, the old address opens the same page. The tools in `publishers/sp` now print `trysocialperks.com`. Before queueing any new SocialPerks item, look at the end card and caption: if they say `socialperkses.com`, fix them first. The contact e-mail is `info@trysocialperks.com` too; mail to the old `info@socialperkses.com` still arrives, so never remove it. First outreach e-mails follow the daily steps at the top of `docs/coordination/OUTREACH.md` in `emanuelconti/socialperks`.

## 4. Continuous optimisation
- **Owner, 26 December 2026, wins over the mix in every older line: every day replicate the videos with the most views, never what gets 0 (section 0).** Reels of real footage take the slots of the queued lists, nearest day first; no list goes out on Instagram, Facebook and YouTube any more. Numbers: `performance/VIEWS.md`. The two models, the series and the rhythm: top block of `SOCIAL_MARKET_RULES.md`.
- The rule of 24 December on lists that give something no longer has lists to apply to. Its lesson stays for the Reels: a post nobody would send to a friend is not worth making.
- Look at every shot before it enters the queue, twice (owner: "controlla almeno 2/3 volte ogni cosa"). The words never sit on a face, on hands at work or on the thing the shot is about: move them line by line with `"y"`, or change the crop.
- Every producer run reads `performance/OPTIMISATION.md` (all accounts, rewritten every 4 hours by the publisher) and `performance/<brand>.json`, repeats the hook and format of the best recent post twice, pauses a format below the median two runs in a row, and writes it in `editorial/optimisation-<date>.md`. All sessions read that file before choosing a topic, so they learn from each other.
- **No tool here can see how many people a post reaches; the owner's screenshots can** (`performance/VIEWS.md`, views before likes). The three Instagram logins lack the permission `instagram_manage_insights`; the other official way (Business Discovery, `view_count`) was refused too on 25 December ("Application does not have permission for this action"). Only the owner can renew the logins with it. Between two screenshots judge by likes, comments and shares, and do not look for other ways in.
- Owner on the Reels so far: "super AI e schifosi". No Reel on an empty paper background and, since the afternoon of 22 December, no Reel made of still photos: he rejected those and preferred the ones cut from real moving footage. Every beat shows real footage full screen, words as a person types them in the app (the `native` look of `editor-kit/photo_carousel.py`); a photo only for a beat that has no footage.
- Free sources already checked: Mixkit clips marked "Stock Video Free License" (commercial and social use, no credit needed; never the "Restricted" ones), NASA images (images-api.nasa.gov), Pexels.

## 5. One tool per job (improve these, do not write another one)
| Job | Tool |
|---|---|
| How a day of SocialPerks and Sowld is made, from an empty folder to the push | `social-cloud-backup/editor-kit/README.md` (rewritten and tried on 25 December) |
| What is missing, where a photo was already used, candidates on one sheet, brands and years up close, points already said, the hour of each post, the last check before a push | `social-cloud-backup/editor-kit/photo_desk.py` |
| About 600 photos already looked at, by subject, and those never to use | `social-cloud-backup/editor-kit/PHOTOS.md` |
| **Everything around a Reel of real footage**: NASA and Mixkit clips found, looked at and cut, clips that must rest, plans in 15 lines, voice, previews, caption, queue | `social-cloud-backup/editor-kit/film/film.py` (guide: `README.md` beside it; 26 December) |
| Reel from real clips and photos, full screen, words as typed in the app, real recordings or a Microsoft voice (the kit above calls it) | `social-cloud-backup/videokit3d/clipreel.py` |
| Fast Reel of 7 to 12 s from still photos: stopped, its Reels were rejected by the owner on 22 December | `social-cloud-backup/editor-kit/punch_reel.py` |
| A Reel of SocialPerks or Sowld into the queue, also in place of a carousel (`reel`; it draws the companion too) | `social-cloud-backup/editor-kit/europe_photo_item.py` |
| The same for Good Message Studio (`reel`) | `social-cloud-backup/editor-kit/gms_photo_item.py` |
| A Reel already queued goes out earlier | `social-cloud-backup/editor-kit/move_reel.py` |
| The views the owner sees, and which videos are the models | `social-cloud-backup/performance/VIEWS.md` |
| What worked, all accounts | `social-cloud-backup/optimise.py`, result in `performance/OPTIMISATION.md` |

- Holidays, 30 December to 15 January: a slot every hour on the three accounts (section 0g). From 16 January SocialPerks and Sowld have ten (`AFTER_HOURS` in `policy.py`), Good Message Studio keeps its 16 hours and makes ten.
- Voices of real people from a real recording (mission control, an archive): `"voiced": true, "voice_source": "recording"` in `reel.json`, so the post is not called AI. A synthetic voice never gets that line.

## 6. What SocialPerks says in its posts (29 December 2026; wins over every older price, plan, promise or description of the product)
- **The product, as on trysocialperks.com since 27 December.** A high-end place (hair and beauty, spa, tattoo studio, hotel, cocktail bar, private training or Pilates, boutique, restaurant) has empty hours. Its best clients give a **private invitation**, in the name of the place, with a welcome gift inside; it works only in the hours the place wants to fill. The friend comes, confirms the visit with a code at the counter, pays the place. The guest has the gift at that visit, whoever invited them has their own afterwards.
- **Not the product any more (never in a post, a caption or a voice):** a dinner, a lesson or a month sold as a gift and "already paid", "paid today", "ya pagado", "te paga en el momento", a payment link, a gift card, "the venue sells its own gifts", a discount, a trial.
- **What may be said of the terms:** only the sentence of the first screen, "You only pay after a new client has come and paid you.", or nothing. No percentage and no amount of ours, no result promised, no number of clients, never "our clients say".
- **Words:** "invite", "private invitation", "welcome gift", "empty hour", "new client". Never "bring a friend and get a gift", never begging, never a client who is asked for something.
- **What the video asks to do:** write the empty hour on the site and read the plan (the agent on the homepage, free, no sign-up), or type the name of the place and see the invitation with that name on it. "Write your empty hour: trysocialperks.com".
- **Owner, 23 and 29 December:** the posts must make people click and buy. Every NEW Reel of this account speaks to whoever runs a place (sections 0f and 0h).
- **Pictures and film of the gift, ours, free to use:** `social-cloud-backup/editorial/sources/2026-12-gifts/` (closed, rising, open; ribbon red, blue, green, plum): it is the welcome gift inside the invitation. The specs in `editorial/offer/` show an old product: do not copy their words.
- **This repository is public:** never write here, in a commit or in a pull request, terms that are not on the site yet.
- Instagram is @trysocialperks. Reels speak English (`clipreel.py` refuses any other voice); Spanish only in written posts.
