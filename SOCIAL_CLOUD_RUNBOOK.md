# Social cloud operations: primary editor, backup editor, one publisher

## Runner media dependencies,13December night

The22:24publisher run49172210336 failed before tests/APIs when the runner's optional Microsoft Ubuntu26.04repository returned403 during apt update. The canonical social-cloud-backup/install-media-tools.sh preserves existing ffmpeg/ffprobe when usable, otherwise installs ffmpeg using the runner's existing Ubuntu Deb822 source and its Signed-By configuration, with an empty temporary sourceparts directory for both update and install. No sources/key files or signature/TLS checks are changed. Legacy images without the Ubuntu source keep their existing apt configuration. Two bounded attempts and both executable/version checks remain mandatory before social APIs. The scheduler workflow calls this helper after its existing Python dependencies; it is not another publisher. Full cloud outcome is recorded in editorial/runner-apt-review-2026-12-13.json.

**25 December 2026, a second source.** Runs 51152392617 (22 December), 51548295821 (24 December) and 51770469971 (25 December) stopped at "Install rendering dependencies": the Ubuntu mirror did not answer, both apt attempts ran out of time and a whole publishing run was lost for every account (the posts went out later the same day: each run publishes one item per brand among the slots already due). `install-media-tools.sh` now tries Ubuntu once (90 s for the update, 150 s for the install; it usually takes 16 to 52 s in all), then takes ffmpeg and ffprobe from conda-forge (about 5 to 10 s), then tries Ubuntu a last time. The conda-forge installer is pinned by its SHA-256, it checks the hash of every package, everything stays in the runner's temporary folder with two links in /usr/local/bin, and both executables are still checked before the tests and the social APIs. Checked on 25 December: the real script with apt refusing ends well in 5 s, and the whole suite passes with conda-forge's ffmpeg 9.1. If the pinned installer ever disappears, choose a newer `micromamba` file of conda-forge/linux-64 and copy its SHA-256 from the channel's repodata.

##13December later: clear stories and current editorial ownership

Read the newest owner block in SOCIAL_MARKET_RULES.md before preparation. Claude main prepares SP Reels, Claude second account GMS Reels, Codex Sowld Reels plus normal carousels for every brand. Other available sessions fill urgent gaps; claim before an actual item starts and never duplicate a claimed render. One clear storyline, short spoken sentences and exact visual meaning; brand connection only where natural. Never a venue how-to teaching our method. The owner judged the Tupperware paper story unclear; the new reference is sp-2026-12-13-4, not permission to copy its title/media. Topic research, image rotation, source rights and full scene/complete-audio review are still required. Pending Sowld comparable evidence remains pending; do not fabricate it or republish expired drafts.

## 12 December evening: voice, item holds and empty slots

The newest owner blocks in SOCIAL_MARKET_RULES.md supersede the voice-off and whole-day-stop prose below. Every new Reel uses Microsoft neural voice through canonical videokit3d/voicestory.py, engine edge: AndrewMultilingualNeural for SP/Sowld, AvaMultilingualNeural for GMS. Never Kokoro or Spanish voice. Captions follow the actual spoken words and align_caps timings; retain original audible music, readable contrast and brand-specific scenes. Approval is automatic since 22 December (`AUTOMATION_RULES.md`): the maker checks frames and decoded audio, nobody waits for the owner. From13December validate requires voiced=true; never obtain approval by flipping that field on old media.

An editorial hold skips its item, not other eligible items that day. If only a safe Reel remains, publish it within the existing guards; a later empty slot skips without an error, a repeated upload or a Reel-as-Pin fallback. A wholly missing market day is a warning and stays in the one GitHub issue; it no longer fails every run (22 December). Full validate lists unresolved editorial holds without failing; held items are still never published (22 December). The five registered carousel holds and the unapproved replacement drafts remain unchanged; this controller correction is not media approval.

Every run reads yesterday's actual per-account results before preparation and records failed/cause/change/result in PERFORMANCE.md. Missing views, retention, saves, shares or follows are unavailable, never zero or proof of a winning format. No new batch or invented optimisation substitutes for the mandatory topic research.

##12December2026 owner correction and carousel stops

Read the newest two blocks of SOCIAL_MARKET_RULES.md: normal1080x1350carousels, no3D/mannequin/Reel frames, image not reused by the account in14days, changing cover layouts. Codex owns carousels/Claude Reels; either covers an urgent brand below2approved days, only today/tomorrow. SP EN/ES with occasional IT. Primary CADENCE_FROM=13December allows SP/GMS up to6items and Sowld up to3, alternating formats; Threads3/Pinterest2andFacebook60minutes remain unchanged. The older schedules and seven-day rendering instructions below are historical where they conflict.

Five unused carousel items are explicitly stopped after this audit: SP12-2/SP13-2/Sowld12-2use3DReel frames; GMS13-2/3reuse exact Shopify source images from used items within14days. No published item, media/hash or receipt was altered. See social-cloud-backup/editorial/carousel-format-review-2026-12-12.json. Clear only after genuine normal-carousel replacement, required source/niche checks and every-slide review, never a metadata rehash. A full validate refusal for these stops is expected and is not an API failure.

## Local Threads preflight, 11 December 2026

The 150-minute guard (20 hours before 5 December) is a local scheduling skip, not a platform restriction. Check it against remote history and durable publication times before recording an attempt, then repeat against the second history. The child publisher emits an explicit successful pre-upload skip for its own gap/cap checks; only those exact local exits may remove the freshly created attempt. Unknown responses, failed uploads and actual restriction signals remain held/locked. Never infer no upload from a generic error.

Run48816628112 at15:46:59UTC exited at the local gap check (41 minutes elapsed) in execution commit5f126ee, before every media/container/publish POST. The resulting false lock was reviewed against that exact source and masked log; only gms-2026-12-11-2:threads was reconciled as skipped expired content, never replayed. Evidence: social-cloud-backup/editorial/threads-preflight-review-2026-12-11.json. This does not clear any separate ambiguous hold or prove a subsequent publication succeeded.

The later owner correction recorded in872918c and PR30 rejects synthetic voice. Current Reels use canonical text/3D scenes plus original music. The voice requirements in older sections are historical.

## Editorial transition stops, 11 December 2026

The latest owner brief makes the former Sincronia account Sowld Robotics and requires the new niche/own-account/hook research before topics are approved. Voiced Reels belong to the existing REEL CON VOCE task; never publish an old music-only film to fill its slot.

`social-cloud-backup/editorial_holds.json` records explicit review stops for affected unpublished item IDs. These are editorial stops, not platform restrictions: normal publication stops before the channel API, health reports `review_required` and zero approved coverage for the affected day, and full `--validate` lists the held items (since 22 December it no longer fails for them; a broken registry still fails). Explicit `--check` can still read identities/history without publishing. A successful media/hash check alone does not clear a stop. Preserve the old assets and all receipts; never rehash or edit provenance to claim review. Clear an item only after a genuine rewrite/replacement under the current owner brief, the required research, complete slide/scene/audio review and normal approval, or remove the unpublished item and its media from the active queue without replaying it. Already-published and API-ambiguous items are not registered as new editorial drafts.

Owner-authorized standing arrangement, 3 November 2026. Read SOCIAL_MARKET_RULES.md first. No paid calls, purchases or new social permissions. Enabled channels remain SP Instagram, Sincronia Instagram and GMS Instagram/Facebook/Threads/YouTube. Pinterest, TikTok and Stories are off.

## Current policy, 4 December 2026

The newer owner rules in SOCIAL_MARKET_RULES.md override the historical channel and eight-item instructions below. At most two posts per account and market day, lunch and evening; Threads keeps its stricter one-post evening limit and 20-hour spacing. Pinterest GMS is authorized. New editorial days contain one reviewed Reel and one reviewed carousel. Validation and health accept this two-item format, with distinct slots and one Reel, while preserving already approved eight-item days. Those older days still publish within the new two-post ceiling. The seven-future-day inventory target remains; extra items on one date do not create extra days of coverage.

## Sources and roles

If health coverage has `review_required`, queued files for that date are not approved coverage. Repair and inspect that date before preparing later dates. The exclusion check reads both carousel metadata and separate Reel folders; a failure blocks only that GMS market day before API calls, without clearing or fabricating platform holds. Do not remove the review failure by editing provenance or rehashing unreviewed media. Rebuild with the canonical `videokit3d/reel3d.py`, review every slide, video scene and soundtrack, then bind actual reviewed hashes. The editor-kit launcher delegates to this canonical renderer so stale copied photo lists cannot bypass current exclusions.

Repository: emanuelconti/claude-restaurants-. Workflow `.github/workflows/social-cloud-backup.yml` lives on default `claude/coao-8jloui` and checks out `codex/social-cloud-backup`. All reviewed inventory and receipts live on that execution branch. Publishing is deterministic on GitHub-hosted runners, not on a Mac or a Claude conversation. The normal Chrome Claude account prepares/optimises content; Safari's Claude account is backup editor only. Routine quotas may stop editors; they do not stop a runner from consuming inventory already prepared.

GMS primary: trig_01JyRzzAfbsqvYfv1TBWZP6R, one daily 07:13 Asia/Singapore. European primary: trig_018CzvbW5QE7qNpfvmjE7WMs, one daily 07:13 Europe/Madrid, with separate SP/Sin briefs. Backup: trig_01SGVvDtrZHjbECD8UZexYQz, one routine at 07:43 and 15:43 Singapore; first check GMS, second check European inventory. Do not create additional publication routines or use run_daily.py --catch-up.

## Replenishing inventory

1. Fetch the latest execution branch and the relevant source branch. Read root SOCIAL_MARKET_RULES.md, current STYLE.md, concise PERFORMANCE.md and cloud `social-cloud-backup/performance/<brand>.json`/`.md`. If the source branch has no journal, also check `social-cloud-backup/editorial/<brand>/PERFORMANCE.md` on this execution branch; it records dated editorial tests and missing metrics, not invented performance gains. Source branches: GMS claude/ricerche-automatiche-performance-x5pstt (sowld-social), SP claude/socialperks-continuous-build-lgdgd6 (social-video), Sin claude/graduate-deadlines-consulting-k8obxv (sincronia/social).
2. Read queue.json, state.json and health.json. Target seven future MARKET days, eight UNIQUE topics/day/brand. Never copy another brand's date or clock. Stop cheaply if healthy. Backup acts only on actual gaps or failed primary work; never overwrite a recent primary preparation. Use a fresh branch and fast-forward/merge preserving newer work; a conflicting queue edit means re-read, never force-push.
3. Render real JPGs/JSON and GMS videos into `social-cloud-backup/queue/<brand>/<local-date>/carousel-<slot>/`. GMS has one reviewed reel per day in `reel/` and seven prebuilt 1080x1920 Shorts in carousel folders. Every source slide, cover and reel scene requires visual review. No fabricated QA flag or regenerated hashes on unreviewed images. The GMS cloud copy's carousels.py is a publishing dependency, not a full current renderer: use the SOURCE branch renderers and current real shop photos.
4. Extend queue.json in the existing schema: stable unique id, brand, date, slot, folder, exact title, sha256 for JPG/JSON/MP4. Reel entries have kind=reel and reel_sha256. GMS publish_order places the reel at lunch; assign the rest by Singapore context. Never reuse an id/title already in queue or receipts. No secrets or private telemetry in public commits.
5. Run `python -m unittest discover -s social-cloud-backup -p 'test_*.py'` and `python social-cloud-backup/controller.py --validate` with genuine ffprobe available. The validator checks all exact media hashes, eight topics per brand/date, no duplicate IDs/titles and one actual valid MP4 per GMS topic. Commit approved files and manifest; fetch/merge remote state before pushing. Never overwrite state.json.
6. Manual workflow mode `check` verifies identities/histories/media and does NOT publish; `validate` uses no social credentials. Normal publication is scheduled. `recover-gms` is a dated 3 November exception and must not be used later. Durable receipts and platform history jointly enforce caps despite eventual consistency.

## Health and optimisation

`health_report.py` runs after workflows, independently of publish success. It takes at most one public-result snapshot per brand's own day: Instagram likes/comments for each brand, plus available Facebook, Threads and YouTube counters for GMS. It writes local-hour medians for mature Instagram posts and keeps missing metrics explicit. The current Facebook grant permits publishing and history but does not expose engagement counters; this is not recorded as zero. It does not claim reach, demographics, orders, ROAS or causal best times from public likes. Editors read real results, adapt audience-specific themes/captions and only change timing when sample sizes justify it. Never mix engagement across brands or markets.

Health reports show seven-day actual reviewed coverage. Below three days including today, one GitHub issue is opened/updated; it closes when coverage recovers. A queue shortage is a real issue, not permission to re-post yesterday or invent an image. A current-day shortage stops only the affected brand. Platform restrictions and ambiguous responses hold only their channel. Report exact required token reauthorization; never buy credits, revoke grants, bypass limits or reveal credentials. Existing schedules resume when Claude quota resets; backup idles once primary work/coverage is healthy.

Current starting inventory was visually verified for 3–5 November only. This is a fact, not seven days of coverage. Replenish promptly when either editor regains quota; cloud health makes the gap visible. A failure-free software schedule cannot guarantee future platform uptime, valid tokens or unlimited fresh content without a functioning editor.

One hourly UTC :41 recovery check shares the same publisher lock and receipts. It does not introduce UTC marketing times: each brand still uses its own local target, date, approved inventory and eight-post cap, and Facebook keeps 60 actual minutes. It only recovers due items after a delayed or missed market-specific trigger.

## Server-timed fallback when cron events are delayed

`social-cloud-watchdog.yml` (workflow ID 405490346, "Social cloud recovery timer") is explicitly dispatched by the final always-run step of the same trusted publisher on the default branch. The timer explicitly dispatches that publisher again; it does not rely on implicit workflow_run chains. Environment `social-publisher-recovery-wait` holds the next recovery for 45 minutes on GitHub's servers, without a runner waiting. Each newer publisher completion replaces the older waiting watchdog. After the timer, it checks that the publisher is still active and dispatches the SAME guarded publisher, not another posting script. A disabled publisher stops the chain. The timer has no social secrets and only read-contents/actions-write for its own repository. No untrusted code or PR payload is executed.

Manual `smoke_test=true` uses the separate one-minute `social-publisher-recovery-smoke` environment ONCE. Automatic successors always return to the normal 45-minute environment. Do not shorten the normal timer or leave a rapid dispatch loop. Ordinary cancelled watchdogs are expected when superseded by a newer successful publisher; check the newest waiter rather than alarming on an older cancellation.

Initial timer-release proof on 3 November: 41608706243 waited, completed successfully and automatically dispatched publisher 41608862247 with GitHub's ephemeral token. The permanent version uses explicit workflow_dispatch in both directions so it does not depend on implicit workflow_run propagation. Native cron events had not yet been observed; do not rewrite that history as cron success. This fallback removes dependence on cron delivery, a Mac or Claude quota for consuming the reviewed queue. Actual future inventory and platform authorization are still required.

Platform restrictions are persistent across runs: state.json records platform_block:<brand>:<channel>. Following recoveries skip that channel BEFORE any API call, and health reporting retains prior metrics without extra probes for that brand. The first restriction is an error; repeated skips do not spam failure alerts. Only clear a lock after verified operator review/reauthorization; ambiguous item holds still require reconciliation. Health.json lists paused_channels. This protection must not be removed by a replenishment or quota-reset routine.

## Facebook image-loss correction, 3 November
Product link-preview cards continued to show blank pictures after scraping. New Facebook posts use unpublished native Page photos, verify stored images for every photo, then attach their IDs in a single photo post. Product names, SGD prices and full product URLs remain in captions. No temporary preview URL is used in the feed. Facebook controls the grid/swipe placement. Existing broken posts have not been rewritten or deleted. Do not restore the child_attachments format without verified evidence. No feed POST is blindly retried.

## Facebook format repair, 3 November evening
The screenshots show missing images in old multi_share_no_end_card link posts. API media URLs alone are not visual proof. Future posts use durable native Page photo IDs, not child_attachments/link-preview cards. Slots 4 and 8 are verified message-hoodie product showcases; other carousel slots use the actual reviewed editorial JPGs and original caption. All contain the full shop URL. No temporary image hosts. Native upload and stored-image acknowledgement precede the single feed creation. Existing old link posts are not repaired by this code change and must not be claimed repaired. Reels are optional only after their own supported publisher and reviewed inventory are verified.

### Native product showcase reliability (3 November evening)

Facebook product slots 4/8 bake verified photo/name/SGD price into a portrait native upload; other slots attach every reviewed editorial slide. Sources and Facebook-native photo dimensions must be at least 320×320. A tiny/missing acknowledgement stops before feed creation, not a partial or link-preview fallback. Product destinations remain in captions. Older broken posts are not implicitly repaired by the new format. YouTube preflight rejects missing or silent audio; preserve original GMS music and test receipts.

### Timely content is editorial, not an autonomous news publisher

The owner permits occasional relevant news explainers within the normal daily slots, subject to the source/date/rights checks in SOCIAL_MARKET_RULES.md. Existing publisher only consumes reviewed assets. Do not create another news posting routine or publish the screenshot’s financial story without fresh verification and brand relevance.

### First baked product showcase visually verified, 4 November

Normal scheduled Facebook post https://www.facebook.com/1429179606036501/posts/1431621302458998 was opened in the authenticated browser. All four native images loaded at 960x1200. The first full photo was opened and showed the complete Enjoy The Little Things garment plus baked product name, S$79 price and shop address. The other three product images, SGD labels and full product URLs were present. This verifies the new native format; it does not repair old link-card posts retroactively. No extra test was published.

## Reels and Facebook formats, 5 November 2026
Read the matching section at the end of SOCIAL_MARKET_RULES.md first.

Editors (primary trig_018CzvbW5QE7qNpfvmjE7WMs for SP/Sin, trig_01JyRzzAfbsqvYfv1TBWZP6R for GMS, backup trig_01SGVvDtrZHjbECD8UZexYQz) produce two Reels per brand per new day:
1. Prepare the eight carousels as before (slides + carousel.json + editorial text in editorial/<brand or europe>-<date>.txt).
2. Render the Reels from the reviewed topics: `python social-cloud-backup/reelkit/render.py --brand sp --ids sp-<date>-1,sp-<date>-3,sp-<date>-5,sp-<date>-7 --cache <scratch> --sheets <scratch>/sheets` (from 7 November four Reels a day: Sin slots 1,3,5,7; GMS publish_order 1,6,7, the lunch reel stays in reel/ via publishers/gms/reel.py or reel-<slot> via render.py). Fonts/marks come from the source branches (publishers/<brand>/fonts, assets; not committed). Output: queue/<brand>/<date>/reel-<slot>/reel.mp4, reel.json, cover.jpg.
3. Inspect every contact sheet; fix and re-render anything unreadable, mismatched or off-brief. Copy the sheets to editorial/qa-reels-<date>/.
4. `python social-cloud-backup/reelkit/approve.py --ids ... --qa "Contact sheet inspected <date>"` writes kind=reel, reel_dir and reel_sha256.
5. Run the unit tests and `controller.py --validate`: every MP4 must be referenced by the queue, 1080x1920, 30 fps, H.264 + AAC with decoded non-silent audio; new Reels 15-30 s with a 1080x1920 cover and a caption opening with the exact title.

Publisher: the controller passes REEL_PUBLIC_VIDEO_URL / REEL_PUBLIC_COVER_URL pinned to the commit for any brand and folder (GMS_PUBLIC_VIDEO_URL kept for compatibility). Instagram: publishers/<brand>/reel_publish.py (SP @socialperks.es Europe/Madrid, Sin @sincronia.live Europe/Paris, GMS Asia/Singapore), shared logic in publishers/reel_common.py. YouTube uses the Reel of reel items. Facebook: reel items go to publishers/gms/fb_reel_publish.py (native Page Reels, local upload to rupload.facebook.com, status read-back); 2/5/8 go to fb_publish.py --format cards. Facebook history now includes Page Reels and a durable last_publish_utc receipt also enforces the 60-minute gap. `--check` runs `fb_publish.py --diagnose-cards` (read-only).

If state.json has fb_cards_paused, cards are off and slots 2/5/8 use the native showcase. Clear it only after reviewing the logged evidence and fixing the cause.

## 9 November 2026: what changed (read before touching the publisher)

- SOCIAL_BACKUP_ENV was overwritten by mistake and every channel stopped. It was rebuilt from the Claude environment (all keys verified live). Never "Update" that secret to add one key: Update replaces the whole JSON. New keys go in their own repository secret, passed by the workflow and merged in controller.py, like the four PINTEREST_* secrets.
- YouTube and Threads are switched on in controller.py (GMS_YOUTUBE_ENABLED=1, GMS_THREADS_ENABLED=1), not by flags in the secret, so a rewritten secret can no longer silently turn them off.
- Pinterest is live for GMS: at most three carousel Pins a day (slots 2, 5, 8, never Reels), lpstylehub account, history read with an identity check. First Pins published 9 November.
- Two holds were reconciled against the platforms and found absent: Facebook gms-2026-11-07-6 (left unpublished, its day had passed) and YouTube gms-2026-11-09-8 (published afterwards).
- Editorial rules at the top of SOCIAL_MARKET_RULES.md win over older briefs: 6 November everyday life and motivation first for SocialPerks and GMS; 13 November Threads paused until 16 November, then one text-only post a day (1-3 sentences, 20 hours apart), no link, no hashtags, no slides; 9 November Pinterest.
- The backup editor routine (trig_01SGVvDtrZHjbECD8UZexYQz, 07:43 and 15:43 Singapore) now prepares inventory whenever fewer than four market days are approved.

## 12 November 2026: link cards retired everywhere

Five Facebook link-card posts (6 to 8 November) came from the OLD source-branch fb_publish.py run by another routine, not from this publisher, and showed blank product pictures in the app (Be Kind Rainbow Hoodie) although the API reported a good image. They were deleted. The source-branch script now refuses to publish; Facebook goes out only from this publisher with Meta-hosted photos. Do not turn CARDS_ENABLED back on.

## Token renewal (5 December 2026, no owner step, no extra secret)
- Every publisher run (controller.py) and the health step call `social-cloud-backup/token_store.py`: Threads GMS is refreshed every 7 days (th_refresh_token, 60-day tokens) and Pinterest when its access token has under 10 days or its 60-day rotating refresh token under 40 days.
- The newest values are kept in `social-cloud-backup/tokens.enc.json` (the repository is PUBLIC, because Instagram fetches the media from it; the file is unreadable without the key), encrypted and authenticated with a key derived from PINTEREST_APP_SECRET_GMS (fallback YOUTUBE_CLIENT_SECRET_GMS); the receipts step commits it. Do not edit or delete it: Pinterest's previous refresh tokens stop working after rotation.
- A new token put in the secrets by the owner is detected and followed automatically.

## Graph API v27.0 and results every four hours (22 December 2026)
- All Meta calls use v27.0. Meta removes v21.0 on 21 January 2027; do not write v21.0 in new code. `publishers/sp/insights_access_check.py` still compares the two on purpose.
- `health_report.py` refreshes each account's numbers every 4 hours (was once a day): followers, views, reach, saves and shares where the token allows it (`publishers/ig_metrics.py` stops at the first refusal and writes the reason in `insights_error`).
- Then `optimise.py` writes `performance/OPTIMISATION.md` (read it before making posts), `optimisation.json` and `history.json` (every measured post since November; snapshots only hold the last 30 to 50). It runs in GitHub Actions, uses no Claude or Codex quota, publishes nothing and changes no queue.
