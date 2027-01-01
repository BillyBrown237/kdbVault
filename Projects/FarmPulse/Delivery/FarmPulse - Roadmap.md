---
type: roadmap
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, roadmap]
---
# FarmPulse - Roadmap

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Upstream** | [[FarmPulse - PRD]] |
| **Work items** | [[FarmPulse - Backlog]] |

## 1. Milestones

Nothing is dropped: the milestones only set the order ([[FP-ADR-001 - Full scope delivered in ordered milestones|ADR-001]]). From M1 on, each one ships something a farmer can use.

```mermaid
flowchart LR
  M0["M0 Foundations"]
  M1["M1 Broilers"]
  M2["M2 Pigs"]
  M3["M3 Farm team and business"]
  M4["M4 Cooperatives and channels"]
  M5["M5 Other farm activities"]
  M6["M6 Large farms and partners"]
  M7["M7 Insight, voice and new countries"]
  M0 --> M1 --> M2 --> M3 --> M4 --> M5 --> M6 --> M7
```

### Before M0 · Confirm the direction
**Goal:** settle the points that are expensive to change later.

- [ ] Aniki accepts or changes the proposed decisions in the [[FarmPulse - Decision Log]]
- [ ] The open questions of the [[FarmPulse - Farmer Research]] are asked
- [ ] A lawyer has the questions of the [[FarmPulse - Data Protection Impact Assessment]]

**Start early, because others set the pace:** the legal advice, the SMS supplier, the Mobile Money partner (M3), the WhatsApp business account (M3) and the basic-phone code with the mobile operators (M4).

### M0 · Foundations
**Goal:** A farmer's record typed without internet reaches the server once, safely, and nothing else is lost on the way.

**Epics:** [[FP-E01|E01 Project foundations]] · [[FP-E02|E02 Production engine and packs]] · [[FP-E03|E03 Accounts, farms and access]] · [[FP-E04|E04 Phone database and sync]]

**Exit criteria**
- [ ] A person signs in with a phone number on a real Android phone and creates a farm ([[FP-116]], [[FP-118]])
- [ ] Two simulated phones record deaths offline on the same batch, and both are counted after sync ([[FP-130]])
- [ ] One organization can never read another's data, proven on every change ([[FP-119]])
- [ ] The fish pack is described without new application code ([[FP-114]])
- [ ] The phone database is proven encrypted on Android and iPhone, or the fallback is chosen ([[FP-123]])
- [ ] The calculation cases give the same results in Kotlin and C# ([[FP-115]])
- [ ] A restore and a rollback have been tried ([[FP-104]])

**Rollout:** Aniki only.

### M1 · Broilers
**Goal:** A broiler farmer follows one real batch from arrival to the last bird, and trusts the count, the profit and the money owed.

**Epics:** [[FP-E05|E05 Broiler batches]] · [[FP-E06|E06 Feed and expenses]] · [[FP-E07|E07 Health and reminders]] · [[FP-E08|E08 Sales, payments and profit]] · [[FP-E09|E09 Home screen and alerts]] · [[FP-E10|E10 Farmer pilot]]

**Exit criteria**
- [ ] Journeys J1 to J6 work in French and English, without internet, on a low-end phone
- [ ] The farmer has confirmed or corrected the isolation, death alert and waiting period rules ([[FP-166]])
- [ ] One full batch is followed, and the app's count and profit match the farmer's own ([[FP-169]])
- [ ] No record was lost during the pilot
- [ ] The legal questions of the [[FarmPulse - Data Protection Impact Assessment]] that block the pilot are answered
- [ ] The [[FarmPulse - Production Readiness Review]] is passed

**Rollout:** Aniki's father first, then his farmer friends, then a few farmers who do not know Aniki. See the [[FarmPulse - Launch Plan]].

### M2 · Pigs
**Goal:** A pig breeder knows when each sow will farrow, and which sows earn money.

**Epics:** [[FP-E11|E11 Pig records]] · [[FP-E12|E12 Breeding and litters]]

**Exit criteria**
- [ ] The list of sow records is written out and confirmed by the farmer ([[FP-176]])
- [ ] Journey J7 works, from mating to weaning
- [ ] Moving piglets from a litter to a fattening batch keeps their cost ([[FP-172]], [[FP-180]])
- [ ] The gestation length and the other pig settings are confirmed by a vet

**Rollout:** The pilot farmers who keep pigs.

### M3 · Farm team and business
**Goal:** Other people help with the records, and farms can pay for a plan.

**Epics:** [[FP-E13|E13 Farm team and daily work]] · [[FP-E14|E14 Administration console]] · [[FP-E15|E15 Plans and subscription]] · [[FP-E16|E16 Inputs, planning and land]]

**Exit criteria**
- [ ] Journey J8 works for a worker, an agent and a vet
- [ ] A worker's phone holds no money field, checked in its database ([[FP-184]])
- [ ] A subscription is paid with Mobile Money, from the phone to the receipt ([[FP-199]])
- [ ] A farm whose subscription ended still has all its records ([[FP-201]])
- [ ] A support agent cannot open a farm without the owner's consent ([[FP-194]])

**Rollout:** Open to new farmers, once plans and prices are decided.

### M4 · Cooperatives and channels
**Goal:** A cooperative serves its members, and a farmer with a basic phone can take part.

**Epics:** [[FP-E17|E17 Cooperatives and data sharing]] · [[FP-E18|E18 Basic phones, market and advice]]

**Exit criteria**
- [ ] Journey J9 works with one real cooperative
- [ ] A member who stops sharing is no longer visible to the cooperative ([[FP-207]])
- [ ] A record sent from a basic phone reaches the right farm, once ([[FP-210]])

**Rollout:** One cooperative, then others.

### M5 · Other farm activities
**Goal:** Layers, ruminants, fish, crops and the rest run on the same engine.

**Epics:** [[FP-E19|E19 Other animals]] · [[FP-E20|E20 Crops, trees and processing]]

**Exit criteria**
- [ ] Each activity pack is checked by someone who practises that activity before it is released
- [ ] A mixed farm sees the profit of each activity and of the whole farm ([[FP-225]])

**Rollout:** Pack by pack, each to a few farmers of that activity.

### M6 · Large farms and partners
**Goal:** A large farm runs its operations here and can prove where a product comes from.

**Epics:** [[FP-E21|E21 Large-farm operations]] · [[FP-E22|E22 Traceability, contracts and partners]] · [[FP-E23|E23 Public API and integrations]]

**Exit criteria**
- [ ] Journey J10 works on one real product, from the farm to the shipment ([[FP-231]])
- [ ] An outside system reads data with a key and receives events ([[FP-237]], [[FP-238]])
- [ ] The platform holds 1,000 people at the same time ([[FP-242]])

**Rollout:** One large farm and one partner at a time.

### M7 · Insight, voice and new countries
**Goal:** Records turn into comparisons and forecasts, and the product leaves its first country and its first two languages.

**Epics:** [[FP-E24|E24 Insight and comparison]] · [[FP-E25|E25 Voice, languages and new countries]]

**Exit criteria**
- [ ] A farmer who does not read completes a day's record with the audio prompts ([[FP-248]])
- [ ] A comparison is never shown when the group is too small to hide a farmer ([[FP-244]])
- [ ] A second country opens with a country pack and settings, without new application code ([[FP-251]])

**Rollout:** By language, then by country.

## 2. Sizing and calendar

Assumes **3 hours per point** plus **30% contingency**. This is a guess taken from the plan of the [[Social Proof Platform]], with no history behind it. Aniki expects AI to make the work faster. Measure the first ten finished stories and replace it. Aniki's hours per week are not known yet, so three are shown.

| Milestone | Stories | Points | Hours with contingency | Weeks at 10 h/week | Weeks at 20 h/week | Weeks at 35 h/week |
| --- | --- | --- | --- | --- | --- | --- |
| M0 Foundations | 30 | 146 | 569 | 57 | 29 | 17 |
| M1 Broilers | 39 | 158 | 616 | 62 | 31 | 18 |
| M2 Pigs | 13 | 46 | 179 | 18 | 9 | 6 |
| M3 Farm team and business | 29 | 143 | 558 | 56 | 28 | 16 |
| M4 Cooperatives and channels | 12 | 68 | 265 | 27 | 14 | 8 |
| M5 Other farm activities | 10 | 57 | 222 | 23 | 12 | 7 |
| M6 Large farms and partners | 17 | 95 | 370 | 37 | 19 | 11 |
| M7 Insight, voice and new countries | 10 | 65 | 254 | 26 | 13 | 8 |
| **Total** | **160** | **778** | **3034** | **304** | **152** | **87** |

Each row is rounded up on its own, so the rows do not add up exactly to the total.

**What work alone cannot shorten:**
- The M1 pilot lasts as long as a real batch, so its start depends on when a farmer receives chicks
- A sow's cycle from mating to weaning lasts several months. Farmers can start recording matings as soon as [[FP-177]] is ready
- Legal advice, partner contracts and checks by people who practise each activity

Stories from M4 onwards are written to keep the full scope visible. Review them before their milestone starts, because the pilot will change some of them.

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
