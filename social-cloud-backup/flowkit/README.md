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
   The publisher sends it automatically only to YouTube and TikTok, which get the AI label from the API.
   Instagram, Facebook and Threads have no AI-label field in the API: the owner posts it there by hand with
   the "AI info" toggle on (2 taps), using reel.mp4 and the caption from reel.json.
6. **Learn**: the next script compares views, watch time and saves of the flowkit Reels, reuses the best
   hooks, drops the worst, and changes ONE thing at a time (hook, character, length, place of the swap).

## Rules (they win)
- AI characters are never presented as real customers, staff or reviews: they are characters in a sketch.
- Never a real, recognisable person (celebrities, politicians, creators), never police, army or medical
  uniforms, never a cloned voice of a real person.
- GMS: the hoodie print must be IDENTICAL to the real one. Flow garbles text, so the print is shown only in
  REAL takes (the real hoodie) or in real Shopify photos; in FLOW clips the character never shows a print.
  Only hoodies cleared for posts (never You Matter, You Are Enough, It's Okay To Have Low Moments).
- Same short-text rules as every post: hook at most 9 words, captions 1-3 words on screen.
