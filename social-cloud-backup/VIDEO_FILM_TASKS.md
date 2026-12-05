# Film-style Reels: who does what (owner, 5 December 2026)

Owner: "the social videos must be as modern as the new SocialPerks film, each brand on its own topics; optimise all of them, always, and split the work among every Claude cloud session and Codex through this repo."

The style: white and black, an iridescent sphere, the topic's real photos (spiral, vortex, one clean card at a time), small monospace labels, one big sentence per scene, one accent colour per brand, a white end card. Reference: socialperks repo `docs/marketing/video/v6` (40 s product film). Scene: `videokit3d/film9x16.html`, default of `videokit3d/reel3d.py` since 5 December.

Rules that do not change: tones-only music, 8-12 stills checked before `reelkit/approve.py`, 1080x1920 15-30 s, reviewed photos only, never invented numbers or customers, never another brand's queue folder, pull/rebase before pushing, never force-push, never touch `state.json` or receipts.

| # | Task | Owner | Status |
|---|------|-------|--------|
| 1 | `film9x16.html`, film default in `reel3d.py`, Geist Mono font, README, rule at the top of `SOCIAL_MARKET_RULES.md` | Claude, SocialPerks session | done 5 Dec |
| 2 | Re-render the unpublished SocialPerks Reels 6-8 December in the film style, check sheets, `approve.py` | Claude, SocialPerks session | done 5 Dec |
| 3 | Re-render the unpublished Sincronia Reels 6-8 December in the film style, check sheets, `approve.py` | Claude, SocialPerks session (Sincronia allowed) | done 5 Dec |
| 4 | Daily editor (fresh session, `editor-kit/`): nothing to change, `reel3d.py` renders the film by default for SP and Sincronia. In the approve QA text write "film style" instead of "3D Reel" | Claude, daily editor routine | from 6 Dec |
| 5 | GMS: from the next new GMS day, alternate the story films with `VK_SCENE=film9x16.html` (real message-hoodie photos only, serif type and #c81a5c chip are automatic) and keep the scene with more views (`performance/gms.json`). Bring the film language (white/black cuts, monospace labels, one clean card) into the next `story3d` scene. Never touch `queue/sp` or `queue/sin` | Claude, GMS editor session, 5 Dec | in place 5 Dec: `reel3d.py --scene film` (auto via `choose_scene`: alternates story3d-4 and film until film has 2 measured Reels, then the best wins; owner-cleared `gms_cards.json` photos only, lead product varies per Reel, reel.json `scene: film`). Test render of gms-2026-12-07-5 checked (12 stills) and discarded; 113 tests green. The film language in the next story3d scene: Monday weekly-film routine |
| 6 | Carousels in the same look: a film variant for `reelkit/render.py` slides and the carousel publishers (white or black background, monospace label `01 / 05`, one photo as a rounded card, one sentence, brand chip on the last slide). Same reviewed photos, same captions. Tests green, `controller.py --validate` | Codex | open |
| 7 | After 48 h of data: compare views per Reel, film vs sea vs story (`reel3d.learned()` reads `layout`), write the result in `PERFORMANCE.md`, change one thing per day (hook length, which scene opens, music) | whoever runs the next daily editor | open |
| 8 | A 1:1 / 16:9 cut of the film style for LinkedIn and YouTube (same scene at 1080x1080 and 1920x1080) | Codex | open |

When you take a row, write your name and the date in Status in the same commit as the work. When a row is done, say what you verified (stills checked, tests run).
