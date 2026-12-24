# flowkit: real person + AI clips (owner, 24 December 2026)

The format of the creator Reels the owner sent: a REAL person filmed with a phone, and in 2-3 moments the
same room and camera with the person swapped for another character (made with AI). Real takes make it
credible; the swaps make it surprising. Free tools only.

## Every day
1. **Script** (scheduled task "Copione video Flow", before 18:00 UTC): `flowkit/scripts/<date>.md` holds,
   for GMS and SocialPerks (Sowld when it fits), a 25-40 s script with the hook in the first 2 seconds,
   the shot list (REAL = phone take, FLOW = AI clip) and the exact Google Flow prompts.
2. **Takes** (owner, phone, vertical, 20-30 s): the REAL lines, same room and light, phone still.
3. **Flow clips** (owner, flow.google.com, free: 50 credits a day = 5 clips of 8 s with Veo 3.1 Lite in
   720p; best after 18:00 UTC; in Europe start from a photo, not from an uploaded video):
   a. take one frame of your take, upload it as an image, run the IMAGE prompt (same room, light, camera,
      other character);
   b. animate that image with the ANIMATE prompt (the character says the line).
4. **Mount** (any Claude session, free, CPU): send the takes and clips in order, then
   `python3 flowkit/assemble.py --lang <it|en|es> --title "<title>" --cta "<cta>" --script "<spoken words>" --out <dir>/reel.mp4 take1 flow1 take2 flow2 take3`
   -> 9:16 1080x1920, big word-by-word captions (one keyword in yellow), red title banner, closing CTA, cover.
   Captions come from a local transcript (faster-whisper); `--script` fixes the spelling.
5. **Queue** it like any Reel with `"ai_generated": true` and `"flowkit": true` in reel.json and the queue item.
   The publisher sends it by itself to Instagram, Facebook, Threads, YouTube and TikTok, and each publisher sets the
   network's own AI label (`is_ai_generated`, `is_made_with_ai`, `containsSyntheticMedia`, `is_aigc`; since 22 December,
   `test_ai_label.py`). Nothing is posted by hand.
6. **Learn**: the next script compares views, watch time and saves of the flowkit Reels, reuses the best
   hooks, drops the worst, and changes ONE thing at a time (hook, character, length, place of the swap).

## Without filming anything
The owner does not want to film every day. When there are no takes, every shot is a FLOW clip and the trick stays the same:
one ordinary room, two people, the cut swaps them.
- **28 to 40 seconds, 4 or 5 clips of 8 s** (owner, 24 December: "they must make sense and not be so short"). Four clips leave
  one retry in the 50 daily credits, five leave none.
- **It must make sense to a stranger:** a real problem, the mistake or the turn, one thing to do, say or send today, a payoff.
  Test: write in one sentence what the viewer takes away. No sentence, no video. A joke alone is not enough.
- Picture 1 from a text prompt (9:16 phone selfie in a lived-in room, "nothing styled, not cinematic"); picture 2 by editing
  picture 1 ("keep exactly the same room, light and framing, replace the person with ..."); then animate each with its line.
- Also for SocialPerks, where neither the owner's name nor his face is needed.
- Complete scripts with prompts, lines and caption: `editorial/cast/*.json`. Write the queue id in `"used"` when one goes out.
- **Join the clips in Flow** in the order of the script (open clip 1, "+", "Aggiungi clip"; it makes a scene): the owner watches
  the story in order and downloads one file. Flow lists the newest clip first, so single clips make no sense to him.
- **Never hand over bare clips as the video.** The finished Reel always has the title, word-by-word captions and the closing request:
  `assemble.py --every 8 --say "line one | line two | ..." --title "..." --cta "..." --out reel.mp4 scene.mp4`.
- `assemble.py --say "line one | line two | line three"` compares every clip with its line, cuts the silence before and after,
  and refuses a clip under 85 % alike: Flow drops and invents words, and such a clip must be generated again.

## Magic: this is the format (owner, 24 December, evening)
Two people talking in turns, cut after cut, is **not** what he wants. In his reference the change happens inside the shot:
a girl pulled in from outside the frame and thrown over the shoulder, the object in the hand that becomes another while he talks,
another person in exactly the same pose, one walks out and another walks in. **At least one change in every clip.**
- **Frames first, they cost no credits** (checked with 0 credits left): one base picture, then edit after edit: "Keep exactly the same room, light,
  framing, phone camera, the same <object> in the same hand and exactly the same pose. Replace only <X> with <Y>."
- **Change by movement:** Veo 3.1 Lite with a first and a last frame (slots "Inizio" and "Fine" in Anima): the video makes the move in between.
- **Change in an instant:** a clip ends on a pose, the next one starts from the same pose with another person or object. The cut is the trick.
- Fixed camera for the whole video: never "handheld" here, or the poses do not match.
- A different voice for each person comes by itself from the clips.
- Mount with `assemble.py --whole --say ...`: clips stay whole (cutting the silence would cut the magic) and each swap gets a whoosh.
- Model, with frames A to H: `editorial/cast/gms-pick-her-up.json` (`"style": "magic"`). The same rule on meaning stands: one useful thing to take away.

## Rules (they win)
- AI characters are never presented as real customers, staff or reviews: they are characters in a sketch.
- Never a real, recognisable person (celebrities, politicians, creators), never police, army or medical
  uniforms, never a cloned voice of a real person.
- GMS: the hoodie print must be IDENTICAL to the real one. Flow garbles text, so the print is shown only in
  REAL takes (the real hoodie) or in real Shopify photos; in FLOW clips the character never shows a print.
  Only hoodies cleared for posts (never You Matter, You Are Enough, It's Okay To Have Low Moments).
- Same short-text rules as every post: hook at most 9 words, captions 1-3 words on screen.
