# Cast Reels: people talking to the camera

Owner, 24 December 2026: this is the look he wants. Reference: a person filmed by phone in an ordinary room who talks to
the camera while objects and people around him change. Free tools only: no Replicate, no paid API, no card.

## What makes it work
- An ordinary room, a phone held in the hand, plain light, something untidy in the corner. Never a studio, never cinematic.
- **The trick is the swap:** same room, same framing, same light; the person changes at the cut.
- A line people say in real life, one joke or one truth, a payoff in the last clip. 12 to 28 seconds, 3 clips.
- Big captions, one to three words at a time, in time with the voice. A coloured title in the first seconds, one request at the end.

## Limits
- This format is the one exception to "never photorealistic AI people" (22 December). Everywhere else that rule stands.
- Always declared: `"ai_generated": true` in the post spec, voice `"flow"`. Never `"recording"` when a clip is generated.
- The people are characters in a sketch. Never customers, venue owners or founders of ours giving an opinion, a result or a review.
- Never a public figure, a real person who has not agreed, a minor, a police or medical uniform, a brand.
- Good Message Studio: a generated picture never shows the hoodie; the print comes out wrong. The product appears only in real photos or footage.
- SocialPerks: never the owner's name, and his own face only if he sends the footage for it. The offer is section 6 of AUTOMATION_RULES.md.
- One a day in all, the best brief of the three brands. Quality before number.

## How one is made
1. **Brief** in `editorial/cast/<id>.json` (written by the scheduled task): the lines, the picture prompts, the motion prompts.
2. **Clips** in Google Flow (flow.google.com), in the owner's Chrome: 50 free credits a day, a Veo 3.1 Lite clip of 4, 6 or 8 seconds
   costs 10. Three clips and two retries a day. Around 15:00 to 18:00 Paris time the free plan may refuse videos. A cloud session cannot do
   this step: it has no login. In Europe Flow does not edit an uploaded video, so start from a picture:
   - picture 1 from `room` + `people[0]`, vertical 9:16; look at hands, eyes, teeth; again if anything is off;
   - the other people by editing picture 1: "Keep the same room, light, camera and framing. Replace the person with ...";
   - each picture becomes a clip with `motion` and its line in quotation marks.
3. **Hand over** the files as `editorial/cast/clips/<id>/1.mp4`, `2.mp4`, `3.mp4` (under 10 MB each), or straight to a Claude chat.
4. **Cut:** `pip install faster-whisper soundfile`, then `castreel.py spec.json out --sheet`; look at every shot; `--stills`.
   A clip that says something else is refused: generate it again, never caption words nobody said.
5. **Queue** with `europe_photo_item.py reel` or `gms_photo_item.py reel`: spec with `"ai_generated": true, "voice": "flow"`.
   Set `"used": "<item id>"` in the brief and remove its clips in the same commit.

## Learning
Compare each cast Reel with the median Reel of the same brand in `performance/OPTIMISATION.md`, after 24 hours. Change one thing at a time:
the first line, the kind of people, or the length. Two under the median: another idea, not another version.
Write it in `editorial/optimisation-<date>.md`. Say how small the sample is.
