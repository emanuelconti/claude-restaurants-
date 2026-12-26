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
| **Claude 96** (scheduled task "A MANETTA", every 4 hours, and the chat with the outreach) | Good Message Studio, slots 1 to 8, **and every hole the other three leave** | 5, and what is missing |
| **Claude 879** | SocialPerks, slots 1 to 8 (the post for venues of section 6 included) | 6 |
| **Claude mim** | Sowld, slots 1 to 8 | 6 |
| **Codex** | Good Message Studio, slots 9 to 16 | 5 |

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

- Holidays, 22 December to 6 January: SocialPerks and Sowld have 8 slots a day (`HOLIDAY_HOURS` in `policy.py`), Good Message Studio 16. From 7 January SocialPerks and Sowld go back to 6 by themselves.
- Voices of real people from a real recording (mission control, an archive): `"voiced": true, "voice_source": "recording"` in `reel.json`, so the post is not called AI. A synthetic voice never gets that line.

## 6. What SocialPerks says in its posts (25 December 2026; wins over every older price, plan or promise)
- **The terms are being rewritten (owner, 25 December).** Until the new site is live, no SocialPerks post or Reel states any of them, old or new: no price, no percentage of ours, no "try it free", no payment in advance, no promise of a result. The idea and `trysocialperks.com`, nothing else: it stays true before and after the change. `europe_photo_item.py` and `clipreel.py` refuse the old ones (`content_review.OFFER`). The 14 queued posts that stated them were rewritten in place on 25 December (row 105 of `VIDEO_FILM_TASKS.md`).
- **This repository is public:** never write here, in a commit or in a pull request, terms that are not on the site yet. Whoever publishes the new site rewrites this section and `content_review.OFFER` in the same pull request.
- **The idea:** the venue sells its own gifts: dinner for two, ten lessons, a month at the gym, from a link or a QR. The customer pays the venue, at once. The friend gets a message, pulls the ribbon of a 3D box that carries the venue's name in gold, and comes with everything already paid.
- **Say it right:** "they pay you today" (the venue), "tu cliente te paga en el momento y la otra persona viene con todo pagado", "Set it up: trysocialperks.com", "Móntalo: trysocialperks.com". Never "in ten minutes", "the first", "you pay only for new customers", "we check that whoever gets a paid gift is new", nor sales figures of ours. Figures allowed: Toast, survey of 850 US adults, 2026 (77% found a new restaurant because somebody gave them a gift card, 9 in 10 at least sometimes spend more than its value, 84% use it within three months), always with the source.
- **Owner, 23 December:** the posts must make people click and buy. So one SocialPerks post a day speaks to whoever runs a bar, a restaurant, a gym or a padel club, in the easy style of 21 December. The other posts stay for people who go out. (Since 26 December it is a Reel like the others, section 0.) This one post is the exception to "no B2B posts for venue owners in the main feed" (6 November). It goes out before the dinner service, about 19:47 Madrid: in the holidays that is the sixth post of the day. A slot number is not an hour: the publisher alternates Reels and carousels, a Reel first (`policy.next_item`), so with four and four slot 6 leaves at 19:47 and slot 7 last, at 22:47. On a day built differently, give its carousels a `"publish_order"` in `queue.json`. **From 7 January, six posts a day, it takes 17:47:** the second carousel of the day; at 22:47 nobody who runs a kitchen reads it. `editor-kit/photo_desk.py order sp <day>` shows the hours.
- **Pictures and film of the gift, ours, free to use:** `social-cloud-backup/editorial/sources/2026-12-gifts/` (closed, rising, open; ribbon red, blue, green, plum; Spanish and English names). The gift is the product's real screen: cover or last slide, real photos in between. Spec examples: `editorial/offer/` (copy the form, not the words: their terms are the old ones).
- Spain gives presents on 6 January: until then the posts say Reyes; after it, birthdays and "gracias".
- Instagram is @trysocialperks. Reels speak English (`clipreel.py` refuses any other voice); Spanish only in written posts.
