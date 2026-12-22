# Notes for agents (Codex and others)

## Automations: read this before publishing, scheduling or queueing anything

One rulebook for every Claude account and Codex: `AUTOMATION_RULES.md` on branch `codex/social-cloud-backup` of `emanuelconti/claude-restaurants-` (`git fetch origin codex/social-cloud-backup && git show FETCH_HEAD:AUTOMATION_RULES.md`). It says who publishes, who fills the queue, how to claim a slot, and where to see what has already gone out. Nothing waits for the owner's approval, and he gets no alert unless a social network blocks an account or a login expires.

If you work on the social accounts (@socialperks.es, Good Message Studio on Instagram and Facebook, @sincronia.live) or their routines, read `SOCIAL_HANDOFF.md` at the root of this repository first, and update it when you change something. It holds the owner's rules (limits that never change, premium look, cover rotation, Facebook carousel), where each account lives, and the scheduled routines.

Every task, first thing: read the section "Outreach heartbeat" in `SOCIAL_HANDOFF.md`. If it says ALERT, or its date is more than 3 working days old, tell the owner before anything else: "outreach fermo: controlla le routine Claude (limite di utilizzo o connettori)". Codex never sends emails and never changes routines; see "Who does what" in the same file.

## Sowld

For anything about Sowld (getsowld.com, deck, business plan, investors, posts), read `docs/sowld/POSITIONING.md` first: official positioning from the LinkedIn page, what Sowld is not, competitors, links, contact (sowld.team@gmail.com) and which numbers are hypotheses. Full texts: `docs/sowld/BUSINESS_PLAN.md` and `docs/sowld/DECK.md`; final PDFs in the same folder. Never invent traction. sincronia.live is the old Sowld, renamed SincronIA: a separate project.
