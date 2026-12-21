# Viral formats: what we copy and how (owner, 21 December 2026)

Owner, 21 December 2026, translated from his Italian: "Reels and carousels must be easy, understandable by anyone,
not too many words, provocative, things that grab attention and catch likes. So far it has been a flop. Find the way:
from today we go viral every day and you optimise every day. We need millions of views. They must be interesting,
inspired by what is popular on the web, and replicate it."

## Where we start (numbers of 21 December 2026, `performance/*.json`)

- Instagram, last 50 posts per account: GMS 2 likes, SocialPerks 6, Sowld 4.
- GMS YouTube, last 30 Shorts: 298 views in all. The best was "Thoughtful gifts to say thank you to a friend" (91 views,
  5 December); next came "Sunday texts that make a friend's week" (55) and "A cosy hoodie for cool evenings by the sea" (41).
- The weekly run of 21 December counted 6 voiced paper Reels in the week at about 1 view each on YouTube. The 3D
  product films of 4 to 8 December (`story3d-4`) averaged 27.6.
- What did not travel: advice titles that read like a magazine ("How to check on a quiet friend", "Five texts for the
  friend who's quiet this December"), long slides, soft lines.

## What the platforms reward (sources at the end)

- Instagram's head, Adam Mosseri, names three signals: watch time, likes per reach and sends per reach. Sends (someone
  sends the post to a friend in a DM) are what take a post to people who do not follow us.
- Carousels and sends are "what's working" on Instagram, in Mosseri's words. Relatable and funny posts are the ones
  people send most often. That claim comes from tool vendors, so it is indicative only.
- The hook must hold attention in the first seconds: the payoff or the tension goes first, never saved for the end.

So every post is built to be sent to one person: "your friend", "her", "your table", "your team".

## The rules every post keeps (all three brands)

1. **One idea.** Everyday words. Anyone gets it in 2 seconds, with no jargon and no context needed.
2. **Few words.** A cover or first frame has at most 7 words. A carousel slide has at most 12 words (heading, line and
   closing line together). A Reel runs 8 to 15 seconds, with at most 40 spoken words and at most 6 words on screen at
   once. The caption's first line has at most 12 words. `editor-kit/gms_photo_item.py` refuses GMS carousels that break
   these limits from 22 December.
3. **Provocative, but true.** The first frame is a bold opinion, a tension or a surprise, and the post delivers what it
   promises. Never false, never an invented number, never mocking a person or a group. No politics, religion,
   tragedy, health scares or "the first".
4. **Made to be sent.** It names who it is for ("the friend who always hosts", "your regular", "anyone who thinks AI can
   fold laundry"), and the last slide or last line asks for the send ("Send this to her.").
5. **Its own photos and words.** We copy the structure of popular posts (hook type, number of beats, slide count, kind
   of ending), never anyone's words, video, music or photos.
6. **Every item names its format** (`format` in carousel.json or reel.json) so the numbers can be read per format.

## The formats (ids used in `format`)

| id | Structure | GMS (message hoodies, women 18-38, SG/AU/NZ/HK/MY) | SocialPerks (venues, word of mouth) | Sowld (robotics) |
|---|---|---|---|---|
| `send-this` | "Send this to the friend who..." / "If she sent you this..." The post is the message. | "If she sent you this, she misses you." | "Send this to the friend who always picks the place." | "Send this to anyone who says robots will take every job by 2030." |
| `pov` | "POV:" plus a situation everyone has lived. 3 beats, then a twist. | "POV: she says 'I'm fine'." | "POV: you're the friend who found this place." | "POV: you asked a robot to fold one towel." |
| `unpopular-opinion` | "Unpopular opinion:" plus a short opinion people can argue with in the comments. | "Unpopular opinion: you don't owe anyone a reply tonight." | "Unpopular opinion: an empty restaurant is the worst ad." | "Unpopular opinion: walking is harder than chess for a robot." |
| `nobody-tells-you` | "Nobody tells you this about..." plus 3 honest truths. | "Nobody tells you friendships need maintenance too." | "Nobody tells you why you trust the queue." | "Nobody tells you how much data a robot needs to grip a cup." |
| `stop-saying` | "Stop saying X. Say Y." Side by side. | "Stop saying 'let me know if you need anything'." | "Stop asking for reviews. Ask for a name." (never a how-to of our method) | "Stop calling it AI. It's statistics with a body." (only if true to the story) |
| `red-green-flag` | Red flag / green flag, 3 pairs. | "Green flag: she texts 'home safe?'." | "Red flag: no one at the bar on a Friday." | "Red flag: a robot demo with no uncut video." |
| `this-or-that` | Two choices. "Comment A or B." | "Be kind or Peace starts with us: which one are you?" (two hoodies) | "Full table or quiet corner?" | "Robot hand or robot legs: which is harder?" |
| `which-one-are-you` | 3 or 4 options, numbered, "Comment your number". | 3 hoodie messages as 3 moods: "Which one are you today: 1, 2 or 3?" | "Which guest are you: the planner, the late one, the one who pays?" | "Which robot would you trust in your kitchen: 1, 2 or 3?" |
| `free-but-priceless` | "Free, but priceless": 3 to 5 small things. | "'Home safe?' costs nothing." | "A regular's name costs nothing." | (rarely fits) |
| `text-her-this` | A ready text to copy, in a chat bubble. | "Text her this tonight: 'no reason, just thinking of you'." | "Text your group this: 'Friday, my place, I found the spot'." | (rarely fits) |
| `myth-truth` | Myth / truth, 2 or 3 pairs, sourced facts only. | "Myth: gifts need to be big." | "Myth: people choose by price. Truth: they follow friends." (only if sourced) | "Myth: robots learn like we do. Truth: ..." |
| `rate-it` | "Rate X from 1 to 10" (comments). | "Rate your December, 1 to 10." | "Rate this table, 1 to 10." | "Rate this 1973 robot, 1 to 10." |
| `tiny-story` | A true 3-beat story with a twist at the end (sourced). | A small everyday story with no invented customer. | A sourced story of a place that grew by word of mouth. | "Guess the year" reveals: "This car steered itself across America. Guess the year." |

## Copying a popular post the right way

1. Find 3 posts that are popular in the niche this week, by searching the web (trend reports, "trending formats this
   week", the top posts of comparable accounts), and write their URLs in the item's brief.
2. Write down only their structure: the hook type, the beats or slide count, where the twist sits and what the ending
   asks for.
3. Rebuild it with our own words, our own photos (each brand's photo rules) and our own voice and music.
4. Name the `format`. If none fits, add a row to this table first, with its source.

## Optimising every day (GMS every 4 hours, SocialPerks and Sowld every morning)

- Read the numbers: YouTube views, Instagram likes, comments and views where granted, Threads interactions.
- Name the best and the worst post of the last 48 hours and their formats.
- Next day, the winning format gets 2 more posts, each with a new photo and a new line. The worst format rests 3 days.
- Write it as an "OTTIMIZZAZIONE" line in the brand's PERFORMANCE.md, with sample sizes. Under 20 posts a group is
  indicative, never a cause.

## Sources (checked 21 December 2026)

- Buffer, How the Instagram algorithm works (2026 guide): https://buffer.com/resources/instagram-algorithms/
- Search Engine Journal, Instagram algorithm shift: why sends matter more than ever:
  https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/
- Social Media Today, Instagram chief: post share rates are a key driver of reach:
  https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/
- Uppbeat, What's working on Instagram right now? Carousels and sends, says Adam Mosseri:
  https://uppbeat.io/blog/creator-news/whats-working-on-instagram-right-now-carousels-and-sends-says-adam-mosseri
- InstantDM (vendor, indicative), viral carousel types:
  https://instantdm.com/blog/create-viral-instagram-carousel-types-that-get-millions-of-views-in-2026
- Entrepreneur, hooks in the first seconds (2026):
  https://www.entrepreneur.com/science-technology/how-these-smart-hook-strategies-can-improve-your-video/502929
- Jelly Marketing, stop the scroll in 3 seconds:
  https://jellymarketing.ca/blog/stop-the-scroll-in-3-seconds-secrets-to-high-performing-short-form-video-hooks/
- Restaurants: NPR on the viral cheese pull (December 2025),
  https://www.npr.org/2025/12/17/nx-s1-5598332/chain-restaurants-viral-cheese-pull-social-media ; TikTok's Must Eat
  guide, https://www.nrn.com/independent-restaurants/tiktok-launches-must-eat-a-dining-guide-powered-by-content-creators ;
  Upworthy on the "lunch in my city" trend,
  https://www.upworthy.com/lunch-in-my-city-trend-helps-you-find-hidden-local-gems-while-helping-small-businesses-thrive/
