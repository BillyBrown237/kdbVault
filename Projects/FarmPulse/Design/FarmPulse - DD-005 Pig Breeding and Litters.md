---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-005"
---
# FarmPulse - DD-005 Pig Breeding and Litters

| | |
| --- | --- |
| **Status** | Draft. Parts marked **waits for FP-176** are not settled |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-052 to FR-058 in [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - Farmer Research\|Farmer Research]] · [[FarmPulse - DD-002 Production Engine and Packs\|DD-002]] · [[FarmPulse - DD-004 Broiler Batches\|DD-004]] · [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]] |

## 1. Context and scope

Pigs are followed in two ways on the same farm. Fattening pigs live in groups, like broilers. Sows and boars are known one by one, for years. Between the two are litters: piglets that belong to a sow until they are weaned.

Aniki's father rears pigs. When asked what he writes about each sow, he answered **"everything"** ([[FarmPulse - Farmer Research|Farmer Research]], answer 6). That is a wish, not yet a list. Story [[FP-176]] goes through the candidate list of 4.14 with him before the breeding screens are built. The structure in this document does not depend on his answer. The fields and the reminders do.

Everything already designed for broilers applies here and is not repeated: counts, isolation, backdating, corrections, feed, treatments, waiting period, closing ([[FarmPulse - DD-004 Broiler Batches|DD-004]]), sales and money ([[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]).

## 2. Goals and non-goals
**Goals**
- The farmer knows when each sow should farrow, and is reminded without internet.
- Every piglet is counted from birth to sale, and can change mother or group without being lost or counted twice.
- The cost of a pig follows it, from its mother to the buyer.
- Sows can be compared fairly, with the number of litters always visible.
- A pig chosen for breeding keeps its past.

**Non-goals**
- Genetic calculations or a breeding index.
- Advice on when to remove a sow. The app shows figures; the farmer decides.
- Following each piglet of a litter one by one. A piglet becomes a single record only if the farmer chooses it.

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-052 Fattening batch with start weight | 4.3 |
| FR-053 Single animal record, tag | 4.4 |
| FR-054 Heat, mating, expected farrowing | 4.5 |
| FR-055 Farrowing, litter, fostering, weaning | 4.6 to 4.8 |
| FR-056 Transfers between batch, litter, animal | 4.9, [[FP-ADR-012 - Costs follow the animals on split, merge and transfer\|ADR-012]] |
| FR-057 Compare sows | 4.10 |
| FR-058 Parents and offspring | 4.11 |

## 4. Design

### 4.1 Three records, one engine

```mermaid
flowchart LR
  S["Sow<br/>single animal"] -- farrowing --> L["Litter<br/>piglets with the sow"]
  L -- "fostering" --> L2["Another litter"]
  L -- weaning --> B["Fattening batch"]
  P["Bought weaners"] --> B
  B -- "selection" --> N["Future sow or boar<br/>single animal"]
  B --> X["Sale, home use"]
  S --> X
```

Each is a production cycle of the engine with its own shape: `single`, `litter` or `group` ([[FarmPulse - DD-002 Production Engine and Packs#4.3 Five shapes of a cycle|DD-002 §4.3]]).

### 4.2 Data

```mermaid
erDiagram
  PRODUCTION_CYCLE ||--o| ANIMAL : "details of a sow or boar"
  PRODUCTION_CYCLE ||--o| LITTER : "details of a litter"
  ANIMAL ||--o{ HEAT : shows
  ANIMAL ||--o{ MATING : "is mated"
  MATING |o--o| FARROWING : "leads to"
  ANIMAL ||--o{ FARROWING : has
  FARROWING ||--o| LITTER : starts
  LITTER ||--o{ TRANSFER : "gives or receives piglets"
```

| Record | Main fields |
| --- | --- |
| `animal` | tag or name, sex, breed (optional), birth date and whether it is estimated, origin (bought, born here, chosen from a batch), mother, father, birth litter, farrowings before arrival |
| `heat` | sow, event date, note |
| `mating` | sow, event date, boar **or** insemination (breed or supplier as text), first or repeated mating of the same heat, gestation days copied from the setting, expected farrowing date |
| `farrowing` | sow, event date, mating (optional), born alive, stillborn, total weight (optional), note |
| `litter` | sow, farrowing, parity, and the counts given by its movements |

Common fields, event date and entry date are those of every record. A tag is unique among the living animals of a farm.

### 4.3 Fattening batch

Works like a broiler batch, with these differences:

- **Start weight** is asked at the start: total or average weight, measured or estimated. Without it, daily gain and feed conversion are not shown.
- The batch can start from a purchase, from one or several litters, or from both, on different days. Each arrival keeps its own average weight.
- When pigs of different ages are together, the batch shows "born between 12/03 and 20/03" instead of one age.
- The death limit has no default for pigs. The alert stays off until the farmer gives a number (open question 4).
- Pigs are sold by head, or by the kilogram when they are weighed ([[FarmPulse - DD-006 Sales, Payments and Profit#4.4 Sales|DD-006 §4.4]]).

### 4.4 Sows and boars

- Needed: sex and a tag or a name. Everything else can be added later.
- **Bought with a past:** the farmer can type the number of farrowings before arrival, so parity is right. For a sow bought pregnant, the expected date given by the seller can be typed directly.
- **Chosen from a batch:** the pig leaves the batch with its share of cost (4.9). Birth date and mother are proposed when they are known.
- Weights, treatments, waiting period and costs are those of the engine, for one animal.
- **Feed given to several sows together** is entered once. The app divides the kilograms equally between the chosen sows.
- **Exits:** death, sale, home use, given away, lost. The record then stays readable, with its litters.
- Scanning a tag to open the record comes with [[FP-175]].

### 4.5 Heat, mating and expected farrowing

```mermaid
stateDiagram-v2
  [*] --> Empty : registered
  Empty --> Mated : mating recorded
  Mated --> Empty : heat seen again, or pregnancy lost
  Mated --> Nursing : farrowing recorded
  Nursing --> Empty : last piglet weaned or gone
  Empty --> [*] : exit
  Mated --> [*] : exit
  Nursing --> [*] : exit
```

The state is calculated from the records. Nobody types it. A farrowing can be recorded from any state, because the mating may not have been seen.

**Expected farrowing date = date of the first mating of the heat + gestation days.**

- Gestation is a setting of the pig pack. The proposed default is **114 days**. Two sources differ slightly, both read on 2027-01-01: a [Purdue University page](https://ansc.purdue.edu/stages/singleton/sowrepro/tsld056.htm) says about 114 days; the [Merck Veterinary Manual](https://www.merckvetmanual.com/management-and-nutrition/management-of-reproduction-pigs/breeding-management-of-pigs) says 115 to 116 days, plus or minus 1, counted from the first service. A vet confirms the value (open question 2).
- **Several matings in the same heat** count as one. The app asks "same heat?" when a sow was mated in the last days. The first date is used: a reminder a little early is safer than one too late.
- The gestation days used are copied into the mating. Changing the setting later changes no old date.
- **Check for a return to heat.** The Merck manual says that checking for heat 18 to 24 days after service is a pregnancy check used on smaller farms, and that it is only 75 to 85% accurate. The app therefore reminds the farmer to look on those days and never writes "pregnant" by itself. Both numbers are settings.
- A heat recorded after a mating asks: "Is she not pregnant?" Yes puts her back to *empty*. The mating stays in her history.
- **Reminders:** the check for heat, the days before the expected date, and the day itself. How many days before is for the farmer to say (waits for FP-176).
- **Late:** when the expected date has passed without a farrowing, the app asks: farrowed, not yet, or not pregnant. It never closes the mating by itself.

### 4.6 Farrowing and the litter

- Recorded: date, piglets **born alive**, piglets **stillborn**, and a weight if it was taken.
- Born alive starts the litter with a `birth` movement. Stillborn piglets are written on the farrowing. They never enter the live count and are not deaths of the litter.
- **Parity** of the litter = farrowings before arrival + farrowings recorded here, this one included.
- If no piglet is born alive, the farrowing is recorded without a litter.
- The father comes from the mating. If the sow was mated by two boars in the same heat, both are kept as possible fathers.
- Deaths of piglets are recorded on the litter like any other death.

```text
live piglets = born alive + fostered in - fostered out - deaths - weaned - other exits
deaths before weaning (%) = deaths / (born alive + fostered in - fostered out)
```

Weaned piglets are not taken out of the second formula. Otherwise a litter that is completely weaned would always show a wrong rate.

### 4.7 Fostering

- Moving piglets from one sow to another is a move between two litters, with a date and a number.
- The cost of the first litter follows them (4.9). It is usually small at that age.
- **Born** counts stay with the mother who gave birth. **Weaned** and **deaths before weaning** count for the sow who nursed them. The comparison of sows shows both.
- A litter remembers the mothers of its piglets by number: "9 of her own, 2 from T-014". It cannot say which piglet is which.
- A sow without a litter of her own can receive piglets: the app opens a litter for her with 0 born.

### 4.8 Weaning

- Weaning moves piglets from the litter to a fattening batch, new or existing, with a date, a number, and a weight if it was taken.
- It can be done in several times. The litter ends when no piglet remains.
- Piglets sold at weaning are sold directly from the litter.
- The sow returns to *empty* when the last piglet has left. The time until her next heat is shown in her record.
- The usual weaning age is asked to the farmer. It only serves a reminder.

### 4.9 Moves and their cost

The rule is the one of broilers: **animals moved / (live before the move + already sold, eaten at home or given away) x costs still in the group** ([[FarmPulse - DD-004 Broiler Batches#4.9 Split, merge and move|DD-004 §4.9]]).

| Move | Count | Cost |
| --- | --- | --- |
| Litter to litter (fostering) | Yes | Share of the litter's cost |
| Litter to batch (weaning) | Yes | Share of the litter's cost, after the sow's costs were added to it |
| Batch to batch | Yes | Share |
| Batch to single animal (selection) | Yes | Share for 1 pig |
| Single animal to batch | Yes | All that is still on the animal |

What the animals already sold change here:

- **Litter:** nothing in fostering, or when all piglets are weaned. When some piglets are sold directly from the litter, they keep their part of the cost and the weaned ones take theirs (CC-P16).
- **Choosing a pig from a batch:** after a first sale, the pig takes the cost of one pig raised, not a larger part (CC-P17).
- **Single animal to a batch:** nothing. It is alone in its record, so all its cost moves.

**What about the cost of the sow?** A piglet born on the farm has no purchase price. If nothing is added, home-born pigs look almost free and their profit looks too high. Proposed rule, which waits for Aniki and FP-176:

- On each day when piglets are weaned, or sold from the litter, and **before** they leave, the costs of the sow since her previous litter ended are moved to this litter: feed, treatments, insemination, other expenses.
- Her purchase price stays with her. It is recovered when she is sold.
- If a litter ends with no piglet weaned or sold, the costs stay with the sow and are shown as "litters without weaned piglets". They are not put on the next litter.
- The costs of a boar stay with the boar, or are shared as a farm cost.
- A setting switches this rule off. The sow then keeps all her costs, and the batch says "without the cost of the mothers".

In both cases the profit of the whole farm is the same.

### 4.10 Comparing sows

| Figure | Formula |
| --- | --- |
| Litters | Farrowings recorded here. Parity is shown beside it |
| Born alive per litter | Sum of born alive / litters |
| Stillborn per litter | Sum of stillborn / litters |
| Weaned per litter | Piglets weaned by this sow, fostered ones included / litters |
| Deaths before weaning | Formula of 4.6, over all her litters |
| Days between farrowings | Average, from 2 farrowings |
| Litters per year | 365 / average days between farrowings |
| Cost per weaned piglet | (Sow costs moved to her litters + costs of the litters) / piglets weaned |

- The **number of litters is always shown next to an average**. A sow with one litter is marked "1 litter only" and is not ranked above or below the others.
- Litters still with the sow are left out of weaning figures.
- No colour says "bad sow". The app sorts by the figure the farmer chooses.

### 4.11 Parents and offspring

- A single animal has a mother and a father, known or not. They can be animals of the farm or a text, for a bought animal.
- A litter has one mother and the father of the mating.
- The record of a sow lists her litters, where their piglets went, and which ones became breeding animals.
- **Choosing a future sow from a batch.** Piglets are not followed one by one, so the app proposes the possible mothers: those of the litters that entered the batch, including mothers before fostering. The farmer picks one or "not known". It never guesses.
- Parents link to parents, which gives a simple family tree of animals recorded on the farm.

### 4.12 Edge cases

| Case | Behaviour |
| --- | --- |
| The sow dies while nursing | Her exit is recorded. The litter continues, and the app proposes fostering |
| Farrowing entered days late | Normal backdating. Piglet deaths dated before the farrowing are refused |
| Farrowing far from the expected date | Accepted. The app asks whether the mating date is right |
| More piglets weaned than alive | Refused at entry, or *to check* after sync |
| Two phones record the same farrowing | Two farrowings of one sow close to each other are marked *to check*. Deaths and weanings stay on the litter where they were entered until someone joins them |
| A tag is lost or changed | The tag is changed on the same record. The old tag stays in history and can still be searched |
| A sow is treated while nursing | The waiting period is recorded for the sow. Whether it also concerns the piglets is a question for a vet |
| Treated piglets join a batch | The whole batch waits, as in a merge |
| A boar used for other people's sows | Income is a question for the farmer (open question 8) |
| A sow goes back to a fattening batch before sale | Allowed: the move of 4.9. Her record stays readable |

### 4.13 Calculation cases

Results produced by a script on 2027-01-01. **Prices and weights are illustrative, not market prices or advice.** They complete the cases of [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]] and [[FarmPulse - DD-006 Sales, Payments and Profit#4.18 Calculation cases|DD-006 §4.18]].

| Case | Given | Expected |
| --- | --- | --- |
| CC-P01 Pig batch | 20 weaners at 25,000, average 18 kg. Feed 3,600 kg at 280. Medicine 30,000. Other 42,000. 1 dies, 1 eaten at home. Sold: 12 at 130,000, paid; 6 at 125,000, 300,000 paid. All leave at 90 kg, after 150 days | Cost 1,580,000. Sales 2,310,000. Profit **730,000**, margin 31.6%. Cash 1,860,000, owed 450,000. Death rate 5.0%. Weight gained 1,350 kg, FCR **2.67**, daily gain 480.0 g |
| CC-P02 Lowest price | CC-P01 after the first sale and the death, before home use | 7 left. (1,580,000 - 1,560,000) / 7 = **2,858** |
| CC-P03 Expected farrowing | First mating 10/02/2027, again on 11/02. Gestation 114 | **04/06/2027**. With 115: 05/06/2027. Check for heat from 28/02 to 06/03 |
| CC-P04 Leap year | Mating 01/12/2027, gestation 114 | 24/03/2028. The same dates a year earlier, 01/12/2026, give 25/03/2027 |
| CC-P05 Litter | 12 born alive, 1 stillborn, 2 fostered in, 2 die, 12 weaned | Live 0. Deaths before weaning 2 / 14 = 14.3%. The stillborn piglet counts in neither |
| CC-P06 Fostering | Litter with 12 live and 6,000 of cost. 3 piglets move to another sow | 1,500 moves. 9 live and 4,500 stay |
| CC-P07 Weaning | Sow costs since her last litter: feed 70,000, treatment 20,000. Litter costs 15,000. 10 piglets weaned on one day | 90,000 moves from sow to litter, then **105,000** to the batch: 10,500 per pig. Litter 0 |
| CC-P08 Same, rule switched off | As CC-P07 | 15,000 to the batch: 1,500 per pig. The sow keeps 90,000 |
| CC-P09 Weaning in two times | CC-P07, but 6 of 10 are weaned first. Then the sow costs 4,000 more and the litter 3,000 more, and 4 are weaned | First 63,000. Then 42,000 + 4,000 + 3,000 = 49,000. Total 112,000 |
| CC-P10 Litter lost | 11 born alive, all die. Sow costs 80,000, litter costs 5,000 | Litter closed with a result of -5,000. The sow keeps 80,000. Her next litter starts from 0 |
| CC-P11 Two litters into one batch | 10 piglets with 105,000 and 8 piglets with 92,000 | 18 live, 197,000, 10,944 per pig |
| CC-P12 Choosing a future sow | Batch of 19 live with costs of 950,000. 1 pig becomes a single record | 50,000 on the new sow. Batch: 18 live, 900,000. Parity 0 |
| CC-P13 Comparing, three litters | Farrowings 12/01/2026, 10/06/2026 and 02/11/2026. Born alive 11, 12, 10. Weaned 9, 11, 10. 3 died, no fostering. Costs 330,000 | 149 and 145 days, average 147.0. 2.48 litters per year. Born 11.0, weaned 10.0, deaths 9.1%. 11,000 per weaned piglet |
| CC-P14 Comparing, one litter | Born alive 14, weaned 9, 5 died. Costs 108,000 | Deaths 35.7%. 12,000 per weaned piglet. No days between farrowings. "1 litter only" |
| CC-P15 Selling a sow | Bought 120,000. 25,000 of costs not moved to a litter. Sold 180,000, paid | Profit of the sow record 35,000 |
| CC-P16 Some piglets sold at weaning | CC-P07, but 4 of the 10 piglets are sold from the litter and 6 are weaned the same day | 6 / (6 + 4) x 105,000 = **63,000** to the batch. 42,000 stays in the litter with its sale |
| CC-P17 Choosing a pig after a sale | CC-P02: 7 live, 12 sold, costs 1,580,000. 1 pig becomes a single record | 1 / 19: 83,158 on the animal. 1,496,842 stays |

### 4.14 What waits for the farmer

The first column is enough for the requirements. The second is a list of **candidates** to read with Aniki's father in [[FP-176]]: for each one, does he want it, and would he really write it down?

| Subject | Needed in any case | Candidates, not decided |
| --- | --- | --- |
| Identity | Tag or name, sex | Breed, photo, temperament, number of teats |
| Heat | Date | Signs seen, hour |
| Mating | Date, boar or insemination | Who did it, price, number of matings |
| Pregnancy | Expected date | Result of a check, feed change, days in the farrowing pen |
| Farrowing | Date, born alive, stillborn | Hour, help given, mummified piglets, weight of the litter or of each piglet |
| Piglets | Deaths, fostering, weaning | Causes of death, care in the first days and its dates, sex |
| Weaning | Date, number | Weight, reason when it is early |
| Sow | Treatments, costs, exit | Weight, body condition, feed per day, reason for removing her |

Also waiting: the days of warning before farrowing, the usual weaning age, the reasons for exit, and the rule on the cost of the sow.

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| Mating not recorded | No reminder before farrowing | Farrowings without mating | Farrowing can be recorded anyway; the app asks for the mating at the next heat |
| Wrong gestation setting | Reminder too late | Average difference between expected and real dates | Show that difference to the farmer and propose to change the setting |
| Too many fields | The farmer stops recording | Time per record in the pilot | Short screen first, candidates of 4.14 only if he asks for them |
| Sows compared on too few litters | A good sow is sold | Averages on 1 litter | Number of litters beside every average |
| The cost moved from sow to litter is not understood | Loss of trust in the figures | Questions in the pilot | Each amount opens to the list of costs behind it; a setting switches the rule off |
| Mothers mixed by fostering | Wrong family link | More than one possible mother | The app lists them and accepts "not known" |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Litter | Its own count linked to the sow · a number on the farrowing · each piglet as an animal | Its own count. A number cannot follow deaths, fostering and partial weaning. Single piglets are too much work for a group nobody tags |
| Sow | A cycle of the same engine · a separate module | Same engine ([[FP-ADR-004 - One production engine with activity packs\|ADR-004]]) |
| Cost of the sow | Moved to the litter at weaning · kept on the sow · spread over all pigs of the farm | Moved at weaning, **proposed**. Kept on the sow is simpler, and available as a setting. Spreading hides which sow costs too much |
| Date used for farrowing | First mating · last mating | First. The Merck manual counts from the first service, and an early reminder does less harm |
| Pregnancy | Confirmed by the farmer · assumed when no heat is seen | Confirmed. The check by return to heat is wrong in 15 to 25% of cases according to the same source |
| Who gets the weaned piglets in a comparison | The sow who nursed · the sow who gave birth | Both are shown: born for one, weaned for the other |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Same rights as batches ([[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]]). Sow costs are money and hidden in the same way |
| Privacy | No personal data, except the name of a seller or an inseminator if it is typed |
| Reliability | Dates, reminders and moves work without internet |
| Observability | Farrowings without mating, records to check, average difference between expected and real farrowing dates, without personal data |
| Cost | Few records: breeding adds little to storage or sync |
| Accessibility and localization | Farm words in French and English are checked with the farmer. Dates can be typed as "today" or "yesterday" |

## 8. Testing and rollout

- The cases of 4.13 run in Kotlin and C# in every build ([[FP-115]]).
- **Conservation test:** in random farms, the number of pigs born, bought, moved and gone always adds up, and the cost of all pigs equals the cost of all records.
- Order of delivery: fattening batch ([[FP-170]]), single animals ([[FP-171]], [[FP-173]]), moves ([[FP-172]]), then [[FP-176]] with the farmer, then heat and mating ([[FP-177]]), expected date ([[FP-178]]), farrowing ([[FP-179]]), weaning ([[FP-180]]), comparison ([[FP-181]]), profit ([[FP-182]]).
- The farmer enters his present sows with their last mating or farrowing, and compares the expected dates with his own.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | What does "everything" mean for a sow? The list of 4.14, line by line ([[FP-176]]) | Farmer | M2 |
| 2 | Which gestation length should be the default, and are 18 to 24 days right for checking the return to heat? | Vet | M2 |
| 3 | How does he know that a sow is pregnant? | Farmer | M2 |
| 4 | How many pig deaths in a day, in a fattening batch and in a litter, are worrying? | Farmer, Vet | M2 |
| 5 | Should the cost of the sow go to her piglets at weaning? | Aniki, Farmer | M2 |
| 6 | At what age does he wean, and does he wean all piglets on one day? | Farmer | M2 |
| 7 | Does a medicine given to a nursing sow also concern her piglets? | Vet | M2 |
| 8 | Does he earn money from his boar with other farmers' sows? | Farmer | M2 |
| 9 | Should the app warn when a boar and a sow share a parent? | Farmer, Vet | M2 |
| 10 | Are his sows tagged, and how? | Farmer | M2 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
