# Sowld — Business Plan (December 2026)

Text version of `Sowld_Business_Plan.pdf` (11 pages), for agents. Numbers marked as targets, assumptions or hypotheses are not results: see `POSITIONING.md`.


---

<!-- page 1 -->

Sowld

BUSINESS PLAN

# Engineering machines that discover physical reality.

Sowld is developing autonomous robotic systems that learn through physical experimentation. Robotic hardware, machine learning and multimodal sensing, to understand how objects behave, interact and fail under real-world conditions.

**Emanuel Conti**  
Founder and CEO

**December 2026**  
Barcelona

**sowld.team@gmail.com**  
www.getsowld.com

---

<!-- page 2 -->

1 · Executive summary

## Machines that acquire physical knowledge on their own.

Sowld builds autonomous experiment cells: robots that touch, push, grasp, break and measure real objects, and build their own model of how things behave, interact and fail. No human demonstrations in the loop. The result is physical knowledge other robots can use.

4

behaviour families to learn first: slip, topple, deform, break

4

senses on every contact: force, touch, sound, vision

0

human demonstrations in the learning loop

€3M

seed round, target close mid 2027

### Why now

Robot learning has scaled by copying people: demonstrations, teleoperation and human video. That teaches what people do, not how objects respond, and nobody demonstrates the slips, tears and breaks a robot meets in the real world. Sensors, arms and compute are now cheap enough to let machines run their own experiments around the clock. European robotics raised €1.6B in the first half of 2026; the physical knowledge underneath those robots is still missing.

### How we win

- **Discovery, not imitation.** Others scale by recording more people. We scale by running more experiments, failures included.
- **Not a robot for one job.** We do not compete on kitchens or warehouses. We build the physics every robot needs, so robot makers can be customers.
- **A library that compounds.** Every experiment adds to recordings and models no one else has, reusable across customers.

### The plan and the financing

**A €3,000,000 seed** builds the first experiment cells, the learning stack and the first research partnerships over eighteen months. A €15M Series A around month 18 funds more cells and licences for physical models. Sowld has no system, customer or revenue yet.

|                     | Year 1      | Year 2      | Year 3      |
|---------------------|-------------|-------------|-------------|
| Experiment cells    | 1           | 3           | 8           |
| Revenue             | €100,000    | €900,000    | €3,500,000  |
| Operating cash flow | −€2,300,000 | −€5,600,000 | −€6,500,000 |
| Cash, year end      | €700,000    | €10,100,000 | €3,600,000  |

Seed case of the financial plan, months 1 to 36 from incorporation (first quarter 2027). A plan, not a result: Sowld has no revenue yet.

Sowld · Business plan · December 2026

2

---

<!-- page 3 -->

2 · The problem and the market

## Robots learn by copying people. Physics is not in the copy.

A robot that has only watched people grasp a box does not know when the box will slip, crush or tear. That knowledge comes from contact, and from failure.

### How robots learn today, and why it falls short

- **Demonstrations and teleoperation** show what a person did, slowly and at a high cost per hour, and almost never show a failure.
- **Human video** is plentiful but has no forces, no touch and no record of what the object did.
- **Simulation** is cheap and fast, but misses friction, soft materials and breakage: exactly where real robots fail.
- **Hand-written physics** works for one object in one setting and does not generalise.

### The market

€1.6B

raised by 35 European robotics companies, first half 2026

\$118/h

teleoperation data price, March 2026, one secondary source

Every

robot that handles objects needs to know how they behave

Our working hypothesis: the first buyers are **robot makers and AI labs** that need real physical data and models to train and test their robots, followed by companies that need to know how their **packs, parts and materials** behave when robots handle them. The market is the physical knowledge underneath every robot, not one application.

### Who buys

The head of robot learning or perception at a robot maker or AI lab, and the R&D or quality lead at a company whose products robots will handle. These are hypotheses to test with the first partners; none is a customer yet.

**Contact is the hard part**How hard to hold, when it slips, where it breaks: what demonstrations and simulation miss. Stock photo, for illustration.

Sowld · Business plan · December 2026

3

---

<!-- page 4 -->

3 · The solution

## It touches. It measures. It learns how the world behaves.

An experiment cell runs the same four steps on every object, day and night, and decides by itself what to try next.

01

Touch

The robot pushes, grasps, presses or drops an object, choosing the action itself.

02

Sense

Force, touch, sound and vision record what happened, on one clock.

03

Model

The result updates a model of how the object behaves, interacts and fails.

04

Improve

The next experiment goes where the model is least sure. Its predictions improve on their own.

The website's first screen, getsowld.com, December 2026.

### The experiment cell

A robot arm in a closed cell with force and torque sensing, tactile fingertips, microphones and cameras. Version 0 is built from off-the-shelf parts so that experiments start in months; later versions are our own design, built to run unattended. Sowld is in development: every specification here is a design target.

### Safe by design

Experiments, including breaking objects, run inside a closed cell away from people. Partners' objects and data stay under the agreement with each partner; part of our own experiments will be published as open test sets.

### What each experiment produces

Multimodal recordings

Force, touch, sound and vision on one clock, for every contact.

Failure labels

Slips, drops, tears and breaks, labelled automatically.

A model of the object

Predictions of how it behaves and fails, for other robots to use.

Open test results

How well the model predicts, on test sets anyone can check.

Sowld · Business plan · December 2026

4

---

<!-- page 5 -->

4 · The learning loop and the tools

## The machine decides what to try next.

Live on getsowld.com: a robot maker or lab writes which objects its robots struggle with, and the site assistant answers in their language and passes the request to the team, who reply with what our cell could measure.

- **Active learning:** the next experiment goes where the model's predictions are least certain.
- **Multimodal sensing:** force and torque, tactile, audio and vision, synchronised on every contact.
- **World models:** learned models that predict how an object will move, deform or fail under an action.
- **Autonomy:** the cell resets objects and runs experiments without a person in the loop.

The assistant on getsowld.com: it answers questions and sends contact requests to the team once the visitor confirms.

### Built on open tools, with our own learning loop

Open robotics stack

ROS 2 for the robot, MuJoCo for testing, PyTorch for learning. We build on them instead of reinventing them.

Our part: discovery

The experiment selection, the sensing rig, the failure labelling and the models that come out of it.

Stock photos, for illustration. Sowld is in development.

**How the hardware works.** Version 0 uses an off-the-shelf arm, grippers and sensors, so the money goes into learning, not a first mechanical design. Later cells are designed in-house to run unattended: automatic object reset, more sensing, a lower cost per cell (planned €120k for v0). Each cell is an asset that produces data and models every day.

Sowld · Business plan · December 2026

5

---

<!-- page 6 -->

5 · Distribution and hiring

## Research partners first, then licences.

The first partners are robot makers and labs with objects their robots struggle with. They bring the objects; we bring the experiments, the data and the models.

**The first partnerships**Two research partners in Europe, each with one family of objects: soft packaging, cables, fragile parts. A target, not a signed deal.

### Who we are hiring with the round

CTO

Technical co-founder

Robot learning and physical modelling, with shipped or published work. Co-founder equity.

RL

Robot learning engineer

Active learning, world models and evaluation on real hardware.

MX

Mechatronics engineer

The experiment cell: arm, grippers, automatic object reset.

SN

Sensing engineer

Force, tactile, audio and vision, synchronised and calibrated.

DS

Data and infrastructure

Storage, labelling and the open test sets.

BD

Partnerships lead

Research partners, licences and IP, led by the founder at first.

**Where we look.** Robotics and machine learning groups at Politecnico di Milano and Torino, IIT Genoa, UPC Barcelona, TU Munich and ETH Zürich, and engineers leaving larger robotics companies. These are places we recruit from, not partners.

**Two channels to customers.** Direct research partnerships led by the founder, and open test sets that let robot teams measure their own models against real physics, and find us.

Sowld · Business plan · December 2026

6

---

<!-- page 7 -->

6 · Traction and go-to-market

## What is real today, and the next six months.

### Real today

- **Sowld:** the thesis, the experiment cell design, four behaviour families, the website getsowld.com and the LinkedIn page.
- **No system, no customer and no revenue yet.** The first cell is the first milestone of the seed.
- **Founder track record at SocialPerks:** a live web product and an iPhone app on the App Store, an AI agent in eight languages, Meta's official Instagram API in production, 150+ database migrations and 100+ automated tests.
- **ESADE eWorks Accelerator 2026**, with SocialPerks.

### The first six months after the seed (targets)

- Experiment cell v0 built and running its first behaviour family in Barcelona.
- Three engineers hired, and the technical co-founder seat filled.
- Two research partners signed, each with one family of objects.

### The partner playbook

1 · The objects

A 30-minute call: which objects fail, how, and what the partner needs to know.

2 · The plan

The experiments, the sensing and the test set, agreed before the cell starts.

3 · The pilot

A few weeks of experiments; data, models and a written report.

4 · The licence

Ongoing access to the data and models as the library grows.

### Two more channels

**Open test sets.** Published results on real physics, so robot teams can compare their models and find us. **Object and material testing.** How a pack, part or material behaves when robots handle it, for manufacturers, later and only where it does not slow the research.

Stock photos, for illustration.

Sowld · Business plan · December 2026

7

---

<!-- page 8 -->

7 · Business model and unit economics

## Who pays, and for what: our hypotheses.

| Offer              | What the partner pays for                                                                                           | Status     |
|--------------------|:--------------------------------------------------------------------------------------------------------------------|------------|
| **Research pilot** | A few weeks of experiments on one family of objects: data, a model and a written report. Assumed €60k.              | Hypothesis |
| **Data licence**   | Ongoing access to multimodal recordings with failure labels, for training and testing robots. Assumed €150k a year. | Hypothesis |
| **Model licence**  | Physical models of how objects behave and fail, used inside the partner's robots.                                   | Later      |
| **Testing**        | How a pack, part or material behaves when robots handle it, quoted per project.                                     | Hypothesis |
| **Open test sets** | Free. They build trust and bring partners.                                                                          | Planned    |

No public price and no customer yet. Prices are assumptions to test with the first partners. The website takes no payment.

### Per partner and per cell, from the plan

€60k

assumed research pilot, about 8 weeks

€150k

assumed data licence per partner per year

€120k

planned cost of a v0 experiment cell

80%

licence contribution after direct cost, assumed

| Per cell, per year, EUR          | Year 1   | Year 2  | Year 3  |
|----------------------------------|----------|---------|---------|
| Cell cost, spread over 3 years   | 40,000   | 40,000  | 30,000  |
| Running cost, people and parts   | 120,000  | 110,000 | 90,000  |
| Revenue from pilots and licences | 60,000   | 300,000 | 440,000 |
| Contribution                     | −100,000 | 150,000 | 320,000 |

A cell loses money while it runs its first pilots. It earns more as the same experiments are licensed to more partners: data is produced once and sold many times. These are assumptions, not results.

### Why margins grow

The library compounds. Every object family measured once serves every future partner, and every experiment makes the models better for all of them at no extra cost.

Sowld · Business plan · December 2026

8

---

<!-- page 9 -->

8 · Competition, moat and team

## They copy people. Sowld discovers physics.

| Company               | What it builds                          | How its robots learn                 |
|-----------------------|:----------------------------------------|:-------------------------------------|
| Embodied AI           | AIR, a general robot for workplaces     | From people                          |
| Verne Robotics        | Ardan, a robot for real work            | From people                          |
| Flourish              | Flourish One, a general robot           | From people                          |
| Physical Intelligence | Foundation models for robots            | Teleoperated demonstrations          |
| Figure                | Humanoid robots                         | Teleoperation and human video        |
| Sowld                 | Machines that run their own experiments | Discovers physics, failures included |

Descriptions from public sources, to verify before use. Several of these companies are potential customers: their robots need the physics we measure.

### Moat

- **Not a robot for one job.** We do not build kitchen or warehouse robots. We build the physical knowledge every robot needs.
- **No demonstrations in the loop.** Others scale by recording more people. We scale by running more cells, around the clock.
- **Failure is the product.** Slips, tears and breaks are what demonstrations never show and what robots need most.
- **A library that compounds.** Each experiment adds to data and models that serve every partner at once.

### Team

EC

**Emanuel Conti, founder and CEO.** CEMS Master in Management at Esade and WU Vienna, background in M&A and strategy. Built SocialPerks alone: the product, the AI agent and the network. Sole founder today, recruiting a technical co-founder in robot learning and physical modelling.

The round hires the engineering team first (section 5): robot learning, mechatronics and sensing. Hires follow the cell's milestones, not a date.

**Engineering first**Most of the seed goes to the people and hardware that run the experiments. Stock photo, for illustration.

Sowld · Business plan · December 2026

9

---

<!-- page 10 -->

9 · Financial plan and financing

## Eighteen months to running cells and paying partners.

Revenue run rate from incorporation, seed case and range.

(Chart, end of year 3 run rate: prudent €3.0M, base €6.0M, ambitious €10M.)

| Scenario  | Revenue Y1 | Y2    | Y3    | Cells, end Y3 | Lowest cash |
|-----------|------------|-------|-------|---------------|-------------|
| Prudent   | €50k       | €450k | €1.8M | 5             | €0.4M       |
| Base      | €100k      | €900k | €3.5M | 8             | €0.7M       |
| Ambitious | €200k      | €1.5M | €6.0M | 12            | €0.9M       |

Lowest cash falls just before the Series A in month 18. The prudent case needs the Series A earlier or a bridge.

### Sources of funds

| Source                     | When            | EUR         |
|----------------------------|-----------------|-------------|
| Angels and grants (target) | Now to Q2 2027  | €150,000    |
| Seed round (target)        | Mid 2027        | €3,000,000  |
| Series A (planned)         | Around month 18 | €15,000,000 |
| Total over 36 months       |                 | €18,150,000 |

### Use of the seed

Engineering and hardware 38%, learning stack and compute 27%, sensing and experiment cells 15%, partnerships, legal and IP 10%, buffer 10%. Eighteen months of runway to three cells running and five paid pilots as the Series A target. Round terms are discussed with each investor.

Sowld · Business plan · December 2026

10

---

<!-- page 11 -->

10 · Milestones, risks and sources

## Gates, not hopes.

| When     | Milestone                                                                                       |
|----------|:------------------------------------------------------------------------------------------------|
| Q1 2027  | Company incorporated in Barcelona, angels and grants in place, technical co-founder search open |
| Month 6  | Experiment cell v0 running its first behaviour family; three engineers hired                    |
| Month 12 | Two research partners, first pilot report delivered, first open test set published              |
| Month 18 | Three cells, five paid pilots, first licences, Series A                                         |
| Month 36 | Eight cells and fifteen partners; physical models licensed for use inside robots                |

### Risks and how we handle them

- **The models do not generalise.** We start with four behaviour families and publish how well the models predict on held-out objects before widening.
- **Autonomy is hard.** Version 0 accepts some human resets; later cells add automatic object reset step by step.
- **Willingness to pay.** Research pilots test it early; the business model is a set of hypotheses until partners pay.
- **Team.** The technical co-founder seat is open; the round is sized to fill it and hire the engineers first.
- **Competition.** Well-funded robot companies may build their own; we position them as customers and stay focused on discovery.
- **Safety and IP.** Destructive experiments only in closed cells; partner data under written agreements.

### Sources

European robotics funding, first half 2026: €1.6B across 35 companies, up 166% year on year, as reported in the press in 2026.

Teleoperation data price: about \$118 an hour in March 2026, from a single secondary source, to be confirmed.

Positioning: the Sowld LinkedIn page, "Engineering machines that discover physical reality." Competitor descriptions from public sources, to verify.

Figures marked as plan come from the financial plan. Sowld has no system, customer or revenue yet. Photos are stock, for illustration. Universities named are where we recruit, not partners.

Sowld · Business plan · December 2026

11
