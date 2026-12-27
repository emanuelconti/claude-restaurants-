# Viral formats to copy (owner, 21 December 2026)

"Facili e comprensibili da chiunque, poche parole, provocativi, che acchiappino like. Ispirati ai popolari nel web e replica."

Every new Reel and carousel of every brand (GMS, SocialPerks, Sowld) uses ONE of the formats below,
written in the brand's language. These are formats that already travel on Reels/TikTok/Shorts; we copy the
structure, never someone else's words, video or photos.

## Carousels give something (owner, 24 December 2026; top block of `SOCIAL_MARKET_RULES.md`)
- Carousels use formats 2, 3, 8, 12, 13, 14, 15, 16 or 17, with 3 to 8 points (GMS 3 to 5) that a stranger would save. The joke formats (1, 4, 5, 6, 7, 9, 10, 11) are for Reels, or need real points under them.
- A point is the thing, then why or what to do: `["The menu has 12 dishes, not 80.", "A short menu means the food moves."]`.
- `"gives"`: what the reader can do after it. `"model"`: the post with real numbers whose structure it follows.
- Wrong: "Tell me you overate without telling me." with one line and a stock photo. Right: `sp-2026-12-25-6` "5 señales de que has elegido buen sitio" and `gms-2026-12-25-10` "5 texts to send after months of silence", made on 24 December as models.

## Hard limits (checked by `content_review.wordy_issues` in `controller.py --validate`, from 22 December)
- Title / hook: at most 9 words. Readable in 1 second. Ideally 4-7.
- Each slide or on-screen line: at most 10 words, plus at most 14 for the why under it. One idea per slide.
- Caption: at most 70 words before the hashtags. First line = the hook again or a question.
- Reel: the hook is on screen in the first second, big; 7-15 s total is best; a twist or payoff at the end.
- Words a 12-year-old understands. No jargon, no "leverage", no long explanations.

## The formats (pick by rotation, then by what wins in PERFORMANCE)
| # | Format | Hook template | Why it works |
|---|---|---|---|
| 1 | Unpopular opinion | "Unpopular opinion: {bold claim}" | disagreement = comments |
| 2 | Stop doing this | "Stop saying '{common phrase}'. Say this instead." | correction, save |
| 3 | Red flag / green flag | "Green flags in a friend:" / "Red flag if...:" | instant judgement, tags |
| 4 | POV | "POV: {relatable moment}" | identification, shares |
| 5 | Which one are you? | "Pick one: 1, 2 or 3. It says a lot." | comments with a number |
| 6 | Tag someone | "Send this to the friend who {trait}" | sends = reach |
| 7 | Nobody talks about | "Nobody tells you this about {topic}" | curiosity gap |
| 8 | You're doing it wrong | "You've been {doing X} wrong" | mild provocation |
| 9 | This or that | "{A} or {B}? No middle." | easy comment |
| 10 | Rate it | "Rate this from 1 to 10" | easy comment |
| 11 | Tell me without telling me | "Tell me you're {X} without telling me" | community replies |
| 12 | Story with a twist | "{Surprising fact in 6 words}" then the twist | watch to the end |
| 13 | Before / after | "{Thing} before vs after {change}" | visual payoff |
| 14 | Signs | "8 signs {surprising conclusion}" (5 to 8, the best one last) | save, completion |
| 15 | Things that | "5 things {people do / to say / to check} {when}" | save, send |
| 16 | How to, in steps | "How to {result} in {n} steps" | save |
| 17 | Mistakes | "6 mistakes {people} make {when}" and the fix on each slide | save, comments |
| 18 | Explained (Reels only, 25 to 40 s) | "{a question everybody has wondered about}?" then the answer, with a number and a strange part | watched to the end, sent, followed |

Brand examples (models, write new ones every day):
- GMS: "Unpopular opinion: 'no gifts' doesn't mean no gift." · "Send this to the friend who always checks on you." · "Green flags in a best friend:" · "Pick one hoodie. It says a lot." (photo grid 1-2-3)
- SocialPerks (ES): "Opinión impopular: la mesa vacía cuesta más que la llena." · "Nadie te cuenta por qué eliges el sitio con cola." · "¿Cola o mesa libre? Sin término medio."
- Sowld (EN): "Nobody tells you why robots can't fold laundry." · "This robot learned chess in 4 hours. Then it got weird." · "Rate this robot from 1 to 10."

## Format 18, "Explained": a Reel with a purpose (owner, 26 December 2026, after @curiosita.lab)
One question, answered. Models: `editorial/real-footage/joystick.json` (Sowld), `eatmore.json` (SocialPerks), `gms-oldfriend.json` (GMS).
1. **0 to 2 s, the question**, at most 9 words, said and written on the first frame, over something that already moves. It must make a stranger think "good question, I never knew": *Can you drive a Mars rover with a joystick?*
2. **2 to 8 s, the viewer inside it**: "You push forward." The obvious thing happens, then "But".
3. **8 to 20 s, the proof**: one test or number from a real source, checked on the original page and named in the caption. Three quick wrong answers ("Was it the wine? No.") keep people guessing.
4. **At two thirds, the strange part** nobody expects: "You don't eat faster. You just don't want to leave."
5. **One sentence to remember**, then a last line that sends it to one precise person: "Send this to someone who can't wait 5 minutes for a reply."
- 25 to 40 s, 75 to 110 words, 14 to 17 shots, a new one every 1.5 to 2.5 s, real footage that shows what the voice says. Word-by-word captions: `"caps_style": "karaoke"` in clipreel.py. The last shot goes back to the first, so it loops.
- A drawn scene only for what no camera can film, one per Reel: `videokit3d/signal_scene.py` (a message that crosses space while a clock runs). Its sound helps: ticks, a ping on arrival.
- The question is the hardest part: write ten, keep the one you would ask at dinner. If the answer is not surprising, change question.

| Account | What its Explained Reels are for | Questions to check and make |
|---|---|---|
| Sowld | how machines and space really work, told so that a child gets it | Why can't robots tie shoelaces? · Can a robot get stuck on Mars forever? · Why did a helicopter fly where there is almost no air? · What happens when a robot's battery dies on Mars? · Can you hear anything on Mars? |
| SocialPerks | why we behave the way we do at a table, in a bar, with friends | Why do you order something you didn't want? · Why do you laugh more in a group? · Why does food taste of nothing on a plane? · Why does the loud bar feel more fun? · Why do you remember the last ten minutes of a dinner? |
| Good Message Studio | what is known about friendship and kind words, so that she does something kind now | Why does one mean comment beat ten nice ones? · How many hours does it take to make a friend? · Why do you cry when someone is kind to you? · Why does "I'm proud of you" feel so big? |

## Format 19, "Built for": the thing that was made for what nobody expects (owner, 26 December 2026, night)
Model: "This hole was built to switch off gravity." (Sowld, almost 30,000 views in a day). Examples: `editorial/real-footage/gravity.json` (Sowld), `paperwork.json` (SocialPerks, a tattoo machine that was born to copy letters), `gms-strangers.json` (Good Message Studio, a hoodie that talks).
1. **First line, at most 7 words: "This <thing on the screen> was built to <what nobody expects>."** True, checked on the original source. The thing is already doing it in frame 1, close and bright.
2. Then six or seven short sentences, each fact bigger than the last. One number the body can feel, one comparison from everyday life.
3. **The old original beats any stock clip:** a patent drawing, a letter, a first photo (public domain) on paper, with a camera that travels to the point. `paperwork.json` shows how to turn a patent PDF into paper (`P` with a `path`).
4. Near the end the fact becomes a reason to act: the sentence printed on the hoodie, "“Who did that one?”" for a studio, "Would you ride it?" for a machine.
5. 14 to 20 seconds, 9 to 14 shots, no caption under the sentences (section 0b of `AUTOMATION_RULES.md`): the hook, at most three words or numbers, the last line.
- Subjects to check and make. *SocialPerks* (places people cannot stop talking about): This hotel was built to melt. (the ice hotel in Jukkasjärvi, rebuilt every winter) · This bar was built to be hard to find. (the doors hidden behind phone booths) · This drink was built to be thrown while it burns. (the blue blazer) · This pool was built to switch off your body. (the floating tank). *Good Message Studio:* This hoodie was sent by you, from a parallel universe. ("You Are Not Alone") · (made: You asked for a sign. Here are six., 28 December) · This sweatshirt was built for the person behind you in the queue. *Sowld:* every machine with a job that sounds impossible.

## Format 20, "Clones": the same person six times (owner, 26 December 2026, night: "clonare persone con le felpe", "quelli dove apparivano e sparivano persone")
Good Message Studio's own photos, cut out, put into real film: `editor-kit/film/clones.py`, people in `videokit3d/people/`. No AI service, nothing generated. What it can do, and when it is worth it:
- **Somebody still in a crowd that runs** (a film at double speed behind her): the first frame of a story about a message.
- **She splits into five, each in another colour** (`"in": "split"`, one every 0.35 s, on the beat): "the stranger in front of you", "you, from a parallel universe".
- **The print stands still and the world changes:** the same `x`, `y` and `print` from one scene to the next, cut every 0.22 s; the words stay in place while colours and cities change around them. The strongest of all, once in a Reel, for two seconds.
- **The colour changes on her while she walks** (`"in": "glitch"`): only for "which colour would you wear?", at the end, and it is the comment we want.
- **The voice reads the print** (`"read"`): the line that is being read stays in the light.
- **They all vanish but one** (`"out": "pop"`, one every 0.2 s) and the last frame is the first again: the Reel loops by itself (`gms-sixsigns.scenes.json`).
- **Real people of a real shot** who go and come back one by one: `editor-kit/film/vanish.py`, for SocialPerks above all (an hour that empties and fills up again).
- Only colours that are on sale (they are the ones in `people.json`), never a mirrored print, never a car. The sheet of `clones.py` says when the edge of a photo shows.

## Format 21, "True story": the product is the last turn (owner, 27 December 2026: "contenuti super interessanti che poi portano ad acquistare, ma non parlare del prodotto subito")
For SocialPerks and Good Message Studio, every day; section 0d of `AUTOMATION_RULES.md` says why. Models: `editorial/real-footage/gms-chocolate.json` (the pilot who dropped chocolate on Berlin) and `sp-bowl.json` (the bowl that left every shop).
1. **0 to 3 s: the strangest true sentence, at most 7 words,** over the strangest picture of the story: "This plane bombed Berlin. With chocolate." "This bowl disappeared from every shop. On purpose." No date, no name, no "did you know".
2. **3 to 8 s: where we are, in one breath,** then the problem of one person. A date only here.
3. **The small human detail nobody knows** (the children tore two sticks of gum so small that everyone got a piece). It is what people remember and repeat; it is only in the long articles, so read one to the end.
4. **The turn:** what that person did, against the rule or against common sense, and one number that shows how big it became.
5. **Back to the beginning in one short line** ("All because of two sticks of gum."), then the product: the hoodie whose print says it, or "People don't trust a shelf. They trust a friend. Turn your customers into your marketing team."
6. 24 to 33 seconds, 85 to 95 words, a new shot every 1 to 2 seconds, nearly all of them from films of that very story (`editor-kit/film/past.py`). Words on the picture: the hook, one or two numbers, the last line.
- Every fact on two pages, one of them a museum, an archive, a university, a space agency or a public broadcaster; both named in the caption ("Source: ...; film: US National Archives, public domain"). A brand named in a story is history, not a partner: say nothing that sounds like an agreement.
- Stories checked or to check, first the ones with a film in the public domain:
  - *SocialPerks:* made on 27 December: the bowl, the shopping cart, the haircuts of the 1950s (`hair.json`), the devil and the angel of a staff training film (`devil.json`). To make: fifteen people staring at a window, 86 % of the passers-by look up (Milgram, Bickman and Berkowitz, 1969: 1,424 people in New York) · the tyre maker and his restaurant guide · the doctors who invented bacon and eggs · the fish that runs a spa and treats new clients first.
  - *Good Message Studio:* "Be kind.": the chocolate pilot (made). "You are not alone.": emperor penguins at minus 40 (made, `gms-penguins.json`) · Opportunity, the rover NASA called more than a thousand times (made, `gms-robot.json`) · the greeting in Hokkien on the Voyager record, one light-day away since 18 November 2026. "Everything will be okay.": the cone that opens in a fire. "Imperfection is natural.": the leaning tower and its four earthquakes. "Do what makes you happy.": animals that slide in the snow. "Enjoy the little things.": on Mars the sunset is blue and the Sun is small; a robot sent there for the rocks stopped one evening and took the picture (Spirit, 19 May 2005, PIA07997; already shown at the end of `gms-robot.json`, so not before the middle of January).

## Provocative, not offensive
Bold claims and mild teasing are fine. Never insult groups, never health or money promises, never fake
numbers, never clickbait that the post does not pay off. GMS: never the excluded hoodies.

## Replicate what wins (every optimisation run)
1. From `performance/<brand>.json` take the best post of the last 7 days (views first where present, then likes+comments+shares+saves).
2. The next day carries TWO variations of it: same format number and hook structure, new topic or photo. Write "REPLICA: <winning title> -> <new titles>" in the brand's PERFORMANCE.md.
3. A format with 5+ posts and the lowest median goes on pause for 7 days.
4. Every item records its format: `"format": <number>` in carousel.json / reel.json, so the next run can rank formats.
5. Trend check (2 minutes): what is trending this week in the brand's markets (holiday, event, sound, meme format). Use at most one, on-brand.
