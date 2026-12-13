# Sowld — Investor Deck (December 2026)

Text version of `Sowld_Deck.pdf` (15 slides), for agents. Speaker notes included under each slide.


---

## Slide 1 · cover

Sowld

# Engineering machines that discover physical reality.

Sowld is developing autonomous robotic systems that learn through physical experimentation: they touch, push, grasp, break and measure real objects, and build their own model of how things behave, interact and fail.

Seed · December 2026

Barcelona

getsowld.com

**Speaker notes:** Sowld engineers physical intelligence: machines that acquire physical knowledge on their own, through experiments, instead of copying people. In development in Barcelona. Seed round.

---

## Slide 2 · product

Sowld

The approach

## Machines that learn physics by experimenting.

The experiment loop, in four steps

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

The next experiment goes where the model is least sure. No human demonstration in the loop.

**No demonstrations, no teleoperation.** The machine runs its own experiments, failures included, and its predictions improve on their own.

Cell BCN-01 · experiment plan

Barcelona · draft

Soft packaging, 12 types, 400 experiments

Actions

Push, grasp, squeeze, drop

Sensing

Force, touch, sound, vision

Learns

Where each pack slips and tears

An example plan, not a result.

Propose an object →

**Speaker notes:** The loop: touch, sense, model, improve. The robot decides the next experiment where its model is least sure. Nobody demonstrates anything.

---

## Slide 3 · problem

Sowld

The problem

## Robots learn by copying people. Physics is not in the copy.

Pain points \| The robot maker

Failures nobody demonstrates

Simulation misses contact

Teleoperation is slow and costly

Our solution \| Machines that experiment

Pain points \| The AI lab

Little real contact data

No data on failure

Models that do not transfer

Evidence and model

€1.6B

Raised by European robotics, first half 2026

\$118/h

Teleoperation price, March 2026, one source

0

Human demonstrations in our learning loop

**Speaker notes:** Almost every robot today learns by copying people: demonstrations, teleoperation, human video. That teaches what people do, not how objects respond, and nobody demonstrates the slips and breaks. Sowld lets machines find out for themselves.

---

## Slide 4 · journey

Sowld

How it works

## One experiment, start to finish

Chosen by the model

Object

Push, grasp, press

Touched

Force, touch, sound, vision

Sensed

Slips and breaks, on purpose

Failed

How it behaves

Modelled

Next experiment, alone

Improved

**Speaker notes:** Every experiment follows the same six steps: the model chooses the object, the robot touches it, every sensor records, failures happen on purpose, the model updates, and the next experiment is chosen alone.

---

## Slide 5 · receive

Sowld

Product

## What we are building

Four parts, one system. Photos are stock, for illustration

The experiment cell: an arm that runs its own tests

Multimodal sensing: force, touch, sound, vision

A failure library: slips, tears and breaks

Physical models that other robots can use

**Speaker notes:** Four parts: the experiment cell, the sensing, the failure library and the physical models other robots can use. The photos are stock images.

---

## Slide 6 · technology

Sowld

Technology

## Software shipped. The experiment cell is next.

Shipped by the founder, in production at SocialPerks

Agent

An AI agent live in eight languages at SocialPerks: it reads plain words and the code decides.

Verification

Presence checks that decide before anyone is paid: automatic decisions on real-world evidence.

Platform

Next.js on Vercel, Supabase Postgres with 150+ versioned migrations, and an iPhone app on the App Store.

Meta API

Official Instagram API in production: tokens, webhooks and review passed by Meta.

Runs itself

Scheduled jobs and 100+ automated tests guard every release.

Next, with the round (plan)

Experiment cell v0

An off-the-shelf arm in a closed cell, with force, tactile, audio and vision sensing.

Learning stack

Active learning and world models that choose the next experiment, on open tools: ROS 2, MuJoCo, PyTorch.

Research partners

Two partners with objects their robots struggle with, in Europe.

Team

A technical co-founder and engineers in robot learning, mechatronics and sensing.

**Speaker notes:** Left is what the founder has already shipped in production at SocialPerks. Right is what the round pays for: the experiment cell, the learning stack, the first research partners and the engineering team.

---

## Slide 7 · tiers

Sowld

The model

## Who pays, and for what: our hypotheses.

Three ways to earn, none confirmed yet

Pilots

Paid research pilots

One family of objects, a few weeks of experiments, data and a written report. Hypothesis.

Licences

Data and physical models

Licences for the recordings and the models, for training and testing robots. Hypothesis.

Testing

Object and material tests

How a pack, part or material behaves when robots handle it. Hypothesis.

No public price and no customer yet. These hypotheses are what the first partners will test.

Behaviour families: what the machine learns first

Grasp and slip

How hard to hold, and when an object starts to slip.

Bend and break

How soft objects deform and where materials fail.

Every experiment adds to a library no one else has. The value grows with each object family, for every customer at once.

**Speaker notes:** Three hypotheses about who pays: research pilots, licences for data and physical models, and object or material testing. No customer and no price yet; the first partners test these.

---

## Slide 8 · traction

Sowld

Traction

## Founder evidence, and where Sowld is today

What exists, from the bottom up

Source

04

Sowld: thesis, cell design, site and LinkedIn page. No system or revenue yet

Founders

03

ESADE eWorks Accelerator 2026, with SocialPerks

Accelerator

02

AI agent live in eight languages, at SocialPerks

Product

01

Venues in Spain and Italy and a campus network, from SocialPerks

Network

**Speaker notes:** Honest traction. Sowld has the thesis, the experiment cell design, the website and the LinkedIn page, and no system or revenue yet. The rest is the founder track record at SocialPerks: venues and a campus network, the agent in eight languages, and the ESADE eWorks accelerator.

---

## Slide 9 · gtm

Sowld

How we grow

## Go-to-market

Plan, not results

1

First cell

Barcelona, first half 2027

v0

experiment cell built

4

behaviour families

2

research partners, target

3

engineers hired, target

Robot makers and AI labs in Europe first

2

Partners

Second half 2027

5

paid pilots, target

1

open test set published

3

cells running, target

24/7

experiments, target

First data and model licences

3

Scale

2028

8

cells, target

15

partners, target

API

physical models, plan

EU

then the US

Physical knowledge for every robot

**Speaker notes:** Three stages, all targets: the first experiment cell and two research partners, then paid pilots and an open test set, then more cells and licences for physical models.

---

## Slide 10 · buyers

Sowld

Competition

## They copy people. Sowld discovers physics.

How each one teaches its robots (public descriptions, to verify)

| Company               | What it builds                          | How its robots learn                   |
|-----------------------|:----------------------------------------|:---------------------------------------|
| Embodied AI           | AIR, a general robot for workplaces     | Learns tasks from people               |
| Verne Robotics        | Ardan, a robot for real work            | Learns tasks from people               |
| Flourish              | Flourish One, a general robot           | Learns tasks from people               |
| Physical Intelligence | Foundation models for robots            | Trained on teleoperated demonstrations |
| Figure                | Humanoid robots                         | Teleoperation and human video          |
| Sowld                 | Machines that run their own experiments | Discovers physics, failures included   |

Why Sowld is different

Not a robot for one job

We do not sell a robot for kitchens or warehouses. We build the physical knowledge every robot needs.

No demonstrations in the loop

Others scale by recording more people. We scale by running more experiments, around the clock.

Failure is the product

Slips, tears and breaks are what demonstrations never show, and what robots need most.

The others can be our customers: their robots need the physics we measure.

**Speaker notes:** Five well-known players, all teaching robots by copying people or teleoperating them. Sowld is the only one in this list where the machine discovers physics on its own. The others are potential customers, not only competitors. Descriptions from public sources, to verify before use.

---

## Slide 11 · unit

Sowld

The numbers

## Unit economics (assumptions)

Per experiment cell, per year (assumptions)

| Per cell, EUR                    | Year 1 | Year 2 | Year 3 |
|----------------------------------|--------|--------|--------|
| Cell cost, spread over 3 years   | 40k    | 40k    | 30k    |
| Running cost, people and parts   | 120k   | 110k   | 90k    |
| Revenue from pilots and licences | 60k    | 300k   | 440k   |
| Contribution                     | −100k  | 150k   | 320k   |

Cell assumed at €120k for v0. Revenue per cell rises as the same experiments are licensed to more partners.

Per partner (hypotheses)

| Per partner          | Pilot | Licence, yearly |
|----------------------|-------|-----------------|
| Price                | €60k  | €150k           |
| Weeks of experiments | 8     | ongoing         |
| Direct cost          | €35k  | €30k            |
| Contribution         | €25k  | €120k           |

Every figure here is an assumption to test with the first partners. Sowld has no revenue yet.

**Speaker notes:** Assumptions, not results. A cell loses money in year one and earns more as the same experiments are licensed to more partners.

---

## Slide 12 · financial

Sowld

Financial plan

## Thirty-six months: the seed, then Series A

Seed case, from incorporation (first quarter 2027)

| Seed case        | Year 1 | Year 2 | Year 3 |
|------------------|--------|--------|--------|
| Experiment cells | 1      | 3      | 8      |
| Partners         | 2      | 6      | 15     |
| Revenue          | €0.1M  | €0.9M  | €3.5M  |
| Cash spending    | €2.4M  | €6.5M  | €10.0M |
| Closing cash\*   | €0.7M  | €10.1M | €3.6M  |
| Exit run rate    | €0.25M | €1.8M  | €6.0M  |

The plan, read plainly

\*Cash starts with the €3M seed. A €15M Series A in month 18 funds more cells and the model licences.

A plan, not a result: there is no system, partner or revenue yet.

**Speaker notes:** A plan, not a result. Thirty-six months, the seed then a Series A in month eighteen. Sowld has no revenue yet.

---

## Slide 13 · ask

Sowld

The ask

## €3,000,000 seed

Eighteen months to Series A metrics

€3,000,000

Seed round, mid 2027

To Series A

3 cells, 5 paid pilots, target

Use of funds, the 18 months after the round

Engineering and hardware

38%

Learning stack and compute

27%

Sensing and experiment cells

15%

Partnerships, legal, IP

10%

Buffer

10%

Hiring with the round

Technical co-founder, robot learning, mechatronics and sensing engineers

Team

EC

Founder and CEO

Emanuel Conti

CEMS Master in Management, Esade and WU Vienna. Built SocialPerks: the product, the agent and the venue network.

Technical co-founder

Open seat: robotics and machine learning, recruiting now

Robotics engineers

Robot learning, mechatronics and sensing, Barcelona first

Founder network

Venues in Spain and Italy, from SocialPerks

**Speaker notes:** Three million euros seed, eighteen months to Series A metrics. Most of it builds the experiment cells and the learning stack. The technical co-founder seat is open and we are recruiting robotics engineers.

---

## Slide 14 · path

Sowld

Funding path

## The financing path

Launch with angels and grants, build the experiment cells on the seed, scale with Series A.

1

Launch

Now to the second quarter of 2027

€150k

angels and grants, target

v0

experiment cell

2

research partners

4

behaviour families

Show the machine learning alone, then open the round

2

Seed

Close mid 2027

€3M

target raise

18

months to Series A

3

cells

5

paid pilots, target

Experiments around the clock

3

Series A

Around month 18

€15M

target raise

8

cells, target

15

partners, target

API

physical models

Europe, then the US

**Speaker notes:** Three steps: launch on angels and grants with the first cell, the seed to build cells and pilots, a Series A around month eighteen to scale. All targets.

---

## Slide 15 · close

## Engineering physical intelligence: machines that acquire physical knowledge on their own.

Emanuel Conti · sowld.team@gmail.com · getsowld.com

**Speaker notes:** Close: Sowld engineers physical intelligence, machines that acquire physical knowledge on their own.
