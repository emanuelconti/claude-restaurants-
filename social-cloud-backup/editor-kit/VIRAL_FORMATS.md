# Viral formats to copy (owner, 21 December 2026)

"Facili e comprensibili da chiunque, poche parole, provocativi, che acchiappino like. Ispirati ai popolari nel web e replica."

Every new Reel and carousel of every brand (GMS, SocialPerks, Sowld) uses ONE of the formats below,
written in the brand's language. These are formats that already travel on Reels/TikTok/Shorts; we copy the
structure, never someone else's words, video or photos.

## Hard limits (checked by `content_review.wordy_issues` in `controller.py --validate`, from 22 December)
- Title / hook: at most 9 words. Readable in 1 second. Ideally 4-7.
- Each slide or on-screen line: at most 10 words. One idea per slide.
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
| 14 | Countdown | "3 signs {surprising conclusion}" (3 max) | completion |

Brand examples (models, write new ones every day):
- GMS: "Unpopular opinion: 'no gifts' doesn't mean no gift." · "Send this to the friend who always checks on you." · "Green flags in a best friend:" · "Pick one hoodie. It says a lot." (photo grid 1-2-3)
- SocialPerks (ES): "Opinión impopular: la mesa vacía cuesta más que la llena." · "Nadie te cuenta por qué eliges el sitio con cola." · "¿Cola o mesa libre? Sin término medio."
- Sowld (EN): "Nobody tells you why robots can't fold laundry." · "This robot learned chess in 4 hours. Then it got weird." · "Rate this robot from 1 to 10."

## Provocative, not offensive
Bold claims and mild teasing are fine. Never insult groups, never health or money promises, never fake
numbers, never clickbait that the post does not pay off. GMS: never the excluded hoodies.

## Replicate what wins (every optimisation run)
1. From `performance/<brand>.json` take the best post of the last 7 days (views first where present, then likes+comments+shares+saves).
2. The next day carries TWO variations of it: same format number and hook structure, new topic or photo. Write "REPLICA: <winning title> -> <new titles>" in the brand's PERFORMANCE.md.
3. A format with 5+ posts and the lowest median goes on pause for 7 days.
4. Every item records its format: `"format": <number>` in carousel.json / reel.json, so the next run can rank formats.
5. Trend check (2 minutes): what is trending this week in the brand's markets (holiday, event, sound, meme format). Use at most one, on-brand.
