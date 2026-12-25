# The daily magic Reel, from script to queue

For every Claude and Codex session that has the owner's Chrome (side panel, or a task that requires his computer). A cloud
session without his Chrome cannot do steps 2 to 4: it writes scripts, mounts a scene it was given, and queues.

One video a day in all: one Google account, its 50 free credits. **Never use more accounts to get more free credits:** the
allowance is per person, and it would put at risk the owner's Google account, which holds his mail and his YouTube channels.

0. **Chrome first.** No Chrome of the owner in the session: claim nothing, say it in one line, stop.
1. **Claim.** `git fetch`; read `flowkit/daily.json` (`{"2026-12-25": {"script": "gms-pick-her-up", "by": "...", "status": "..."}}`).
   If today (Paris) has an entry younger than 3 hours or `queued`, stop. Otherwise write yours with status `claimed` and push first.
   Script: `flowkit/scripts/<today, Paris>.md`, never the newest file (tomorrow's is written at 17:43); if today's is missing, the unused `"style": "magic"` one of today's brand (24 December sp, 25 gms, then in turn).
2. **Frames** (free): flow.google.com, already signed in. Project named like the script, if it exists (gms-pick-her-up:
   flow.google.com/project/32f16dcf-0eae-425a-b6cf-18288f856424, frames A, B, D, E, F, G, H, C in this order in the history column).
   Otherwise "Crea immagine", 9:16, frame A; then "Modifica" on the right version for each next frame. Look at hands, faces, poses.
3. **Clips.** On the first frame: "Anima", put the last frame in the slot "Fine" when the clip has one, paste the motion prompt, settings:
   9:16, **Veo 3.1 Lite** (it falls back to Omni 360p every time: check "720p, 10 crediti" before sending). Do not leave the page before the
   tile appears in the collection. No credits left: status `waiting`, stop. Never press "Esegui l'upgrade", never accept terms, never buy.
   The credits come back **every day at 17:20 Paris** (read in the account menu on 24 December): start after 18:00, never in the morning.
   Between 15:00 and 18:00 the free plan may refuse videos.
4. **Scene.** Open clip 1, "+", "Aggiungi clip", in the order of the script; select the last clip before each "+". Play it once.
   Download the scene (one file).
5. **Mount:** `assemble.py --whole --every 8 --lang en --title ... --cta ... --say "line | line | ..." --out out/reel.mp4 scene.mp4`.
   Look at 12 frames: the change is there, the poses match, no extra fingers, no garbled words. The finished `reel.mp4` always goes to the owner in the chat too. A clip refused or ugly: status `retry`
   with the clip number; the next day starts from it. Never publish a video without the changes.
6. **Queue** with `europe_photo_item.py reel` (sp) or `gms_photo_item.py reel` (gms): spec with `"ai_generated": true, "voice": "flow"`,
   next free slot, `controller.py --validate`, pull request, merge. `"used"` in the script, status `queued` in `daily.json`.
   The publisher sends it to Instagram, Facebook, Threads, YouTube and TikTok with each network's AI label.
