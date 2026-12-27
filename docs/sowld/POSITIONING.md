# Sowld: official positioning (read this first)

Source of truth: the Sowld LinkedIn page. Follow it to the letter in every site, deck, plan, post or message. Last updated December 2026.

## In one line

- **Tagline:** Engineering machines that discover physical reality.
- **Banner:** Engineering physical intelligence.

## Overview (verbatim, LinkedIn)

> Sowld is developing autonomous robotic systems that learn through physical experimentation. Our approach combines robotic hardware, machine learning and multimodal sensing to understand how objects behave, interact and fail under real-world conditions. Our goal is to enable machines to acquire physical knowledge independently.

## What Sowld is

- Not a robot for one specific job: the **physical intelligence every robot needs**.
- Machines that **discover physical reality by themselves**, through autonomous experiments: touch, sense, model, improve. Failures are data.
- An experiment cell (robot arm, force and torque sensing, tactile fingertips, microphones, cameras) that runs its own experiments and builds models of how objects behave, interact and fail.
- Four behaviour families to learn first: **slip, tip, deform, break**.
- What each experiment produces (planned): multimodal recordings, force and tactile traces, failure labels, a model of the object, open test results.
- Based in Barcelona. Three co-founders: Emanuel Conti (CEO), Kanishk (CTO, first name only) and Ridwaan Joomun (Chief Engineer). One open seat: chief scientist. What may be said of each is on getsowld.com (`PEOPLE` in `getsowld-src/build.py`), and nothing more.

## What Sowld is NOT (never write these)

- No robots for kitchens, hotels, workshops, warehouses or any single job.
- No "Sowld One", no two-arm workplace robot.
- No monthly fee per robot, no robot rental.
- Not a social platform: no phones, @handles, likes, followers or chat bubbles in the visual language. Sowld looks like a physical-intelligence lab.
- Not SocialPerks and not SincronIA (separate projects, see Links).

## Competitors and the difference

| Company | What it builds | How its robots learn |
|---|---|---|
| Embodied AI | AIR, a general robot for workplaces | Learns tasks from people |
| Verne Robotics | Ardan, a robot for real work | Learns tasks from people |
| Flourish | Flourish One, a general robot | Learns tasks from people |
| Physical Intelligence | Foundation models for robots | Teleoperated demonstrations |
| Figure | Humanoid robots | Teleoperation and human video |
| **Sowld** | **Machines that run their own experiments** | **Discovers physics, failures included** |

Descriptions come from public sources and must be verified before external use.

The difference: the others teach robots by **copying people** (demonstrations, teleoperation, human video). Sowld lets machines **discover physical reality on their own** with autonomous experiments. Others scale by recording more people; Sowld scales by running more experiments. Failure, which demonstrations never show, is the product. The others can be customers: their robots need the physics Sowld measures.

## Stage and facts (what is real today)

- In development. **No system, no customer, no revenue yet.** Nothing is on sale, there are no public prices, the website takes no payment.
- Real: the thesis, the experiment cell design, the four behaviour families, the website getsowld.com, the LinkedIn page.
- Never invent traction, customers, users, testimonials, funding, team members, results or statistics. Mark everything unconfirmed as a hypothesis or target.

## Numbers that are hypotheses, targets or assumptions (not results)

| Item | Value | Status |
|---|---|---|
| Seed round | €3,000,000, close mid 2027 | Target |
| Angels and grants | €150,000, now to Q2 2027 | Target |
| Series A | about €15M around month 18 | Planned |
| Experiment cells end of year 1 / 2 / 3 | 1 / 3 / 8 | Plan |
| Revenue year 1 / 2 / 3 | €0.1M / €0.9M / €3.5M | Plan (base case) |
| Revenue year 3 by scenario | Prudent €1.8M, base €3.5M, ambitious €6.0M (cells 5 / 8 / 12) | Scenarios |
| Revenue run rate end of year 3 (chart) | Prudent €3.0M, base €6.0M, ambitious €10M | Scenarios |
| Research pilot | €60k, about 8 weeks | Assumption |
| Data licence | €150k per partner per year | Assumption |
| Cost of a v0 experiment cell | €120k | Plan |
| Licence contribution after direct cost | 80% | Assumption |
| Use of seed | engineering and hardware 38%, learning stack and compute 27%, sensing and cells 15%, partnerships, legal and IP 10%, buffer 10% | Plan |
| First buyers (robot makers and AI labs, then packaging, materials, manufacturing, research) | – | Hypothesis |
| Two research partners in Europe in the first six months | – | Target, not signed |

Market figures with a source (verify before reuse): European robotics funding €1.6B in the first half of 2026 (press); teleoperation data price about $118 per hour (March 2026, one secondary source).

Panels and numbers shown on getsowld.com (exp_0142, slip at 4.1 N, etc.) are illustrative, labelled as such on the site.

## Links

- Website: https://getsowld.com (Render static site "getsowld", built from `getsowld-site/` on branch `claude/ricerche-automatiche-performance-x5pstt`; auto-deploy on push). `getsowld-site/index.html` is generated: change the sources in `getsowld-src/` and rebuild, as `getsowld-src/README.md` explains (design rules, the instant-loading Earth, checks before pushing).
- Site chat agent: `sowld-agent/` (Node web service, to deploy on Render as `sowld-agent`, needs `ANTHROPIC_API_KEY`). Not online: the site does not call it until its address is in `<meta name="sowld-agent">` in `getsowld-src/orig.html`.
- https://sincronia.live = the **old Sowld**, renamed SincronIA (Render service `sowld`, srv-d9k6jnnavr4c73aaidk0). Separate project: do not touch it from Sowld work.
- LinkedIn: the Sowld company page (source of the positioning above).

## Contact

- **sowld.team@gmail.com**. The old hello@getsowld.com is retired; never use it.
- Site contact form and chat send through Web3Forms (form "getsowld.com contact", account sowld.team@gmail.com; public access key in the page code) to sowld.team@gmail.com. FormSubmit is no longer used.

## Files in this folder

- `Sowld_Business_Plan.pdf`: version of 15 December 2026, 12 pages A4. `BUSINESS_PLAN.md` holds the full text of the earlier 11-page version (13 December).
- `Sowld_Deck.pdf`: version of 15 December 2026, 17 slides (720 × 405 pt). `DECK.md` holds the full text, with speaker notes, of the earlier 15-slide version (13 December).
- The 13 December PDFs are in the git history.
- Editable versions live as claude.ai artifacts: deck https://claude.ai/artifact/59pCPg6fpQjbwV5LYPTZsF, business plan https://claude.ai/artifact/Ab9tUk5Vo33Az8Gi5ADQz4. When they change, regenerate the PDFs and the markdown here.

## Private notes

- People (advisor, founding engineers, cofounder search) and reference files that must not be public are in the private repository `emanuelconti/sowld`, file `docs/sowld/PRIVATE.md`. Read it before any work on team, hiring, deck or plan. Never copy its names into this public repository or anywhere public.

## Deck and business plan: provisional

- Both are drafts. The real business plan and deck will be rewritten with the cofounders once the team is in place. Until then, do not polish them unless the owner asks; use them only as a reference for wording and numbers (always within the hypotheses table above).
- Known layout problem, to fix in the rewrite: compared with the SocialPerks deck that served as the model (960 × 540 pt), everything in the Sowld deck is smaller. Measured on the 15 December PDF: text height is about 1.56% of the slide width against 1.80% in the SocialPerks deck (about 13% smaller), and many slides leave the bottom third empty (for example slides 8 and 10). The rewrite should use the SocialPerks type scale and let the content fill the slide.
