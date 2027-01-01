---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-002"
---
# FarmPulse - DD-002 Production Engine and Packs

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-011 to FR-015, NFR-020, NFR-021, and the shared model behind FR-070 to FR-077 and FR-106 in [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - DD-001 System Architecture\|DD-001]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FarmPulse - DD-004 Broiler Batches\|DD-004]] · [[FarmPulse - DD-005 Pig Breeding and Litters\|DD-005]] · [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]] |

## 1. Context and scope

FarmPulse must follow every farm activity: broilers and pigs first, then layers, cattle, fish, crops, trees, bees and processing. Writing one program per activity would mean writing the same things many times: dates, counts, costs, reminders, sales.

The July 2026 architecture answered this with one production engine, described by **activity packs**, and with **country packs** for everything that changes with the market. This document makes that idea precise enough to build:

- the one model that holds any activity;
- what an activity pack and a country pack contain, with a broiler, a pig and a fish example;
- the order in which settings apply;
- how packs are versioned and kept on the phone;
- what a farm can add by itself;
- **what a pack cannot do**, so that nobody expects configuration to replace code;
- how each activity of M5 fits.

The rules of one activity are in their own documents: broilers in [[FarmPulse - DD-004 Broiler Batches|DD-004]], pigs in [[FarmPulse - DD-005 Pig Breeding and Litters|DD-005]], money in [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]. Module boundaries are in [[FarmPulse - DD-001 System Architecture|DD-001]] and the exchange with the server is in [[FarmPulse - DD-003 Offline Sync|DD-003]].

## 2. Goals and non-goals
**Goals**
- One set of tables and one set of calculations for every activity.
- A new activity that uses only behaviours the engine already has needs a pack, not a release of the application (NFR-021).
- Farm settings work without internet, and change what the app does at once.
- A wrong pack cannot be published, and a health value without a source cannot be hidden inside one.
- Old records keep their meaning when a pack changes.

**Non-goals**
- A general form builder or a programming language inside packs.
- Packs that change money rules, permissions or sync rules.
- An editor for packs on the web console. It arrives in M3 with [[FP-196]]; before that, packs are files reviewed like code.

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-011 Activity packs on one engine | One model (4.2), behaviours switched on by packs (4.5), pack schema (4.6) |
| FR-012 Country packs | Country pack schema (4.7) |
| FR-013 Layered settings down to the farm | Five layers and one resolving function (4.8) |
| FR-014 Custom activities and fields | Farm additions stored beside the pack (4.10) |
| FR-015 Versioned packs kept offline | Immutable versions, pinned per cycle (4.9) |
| NFR-020 Same results on phone and server | Setting resolution and figures are covered by shared calculation cases ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp\|ADR-021]]) |
| NFR-021 No application code for what the engine supports | 4.5 lists what the engine supports, 4.11 says what it does not |
| FR-070 to FR-077 Other activities (M5) | Mapping in 4.12 |
| FR-106 Indicators defined by packs (M7) | Until M7 a pack chooses among named figures; formulas in packs arrive with [[FP-243]] |

## 4. Design

### 4.1 The idea in one picture

```mermaid
flowchart LR
  AP["Activity pack<br/>broiler, pig, fish"] --> R["Resolved settings"]
  CP["Country pack<br/>Cameroon"] --> R
  FS["Farm settings<br/>and user choices"] --> R
  R --> E["Production engine<br/>units, cycles, movements,<br/>activities, health, yields"]
  E --> C["Calculations<br/>counts, costs, dates, alerts"]
  C --> S["Screens, reminders, reports"]
```

Packs say **what** and **how much**. Code says **how**.

### 4.2 The one model

```mermaid
erDiagram
  FARM ||--o{ PRODUCTION_UNIT : has
  PRODUCTION_UNIT ||--o{ PRODUCTION_CYCLE : hosts
  PRODUCTION_CYCLE ||--o{ CYCLE_GROUP : "is divided into"
  PRODUCTION_CYCLE ||--o{ MOVEMENT : "changes by"
  CYCLE_GROUP ||--o{ MOVEMENT : "gives or receives"
  PRODUCTION_CYCLE ||--o{ ACTIVITY : records
  PRODUCTION_CYCLE ||--o{ HEALTH_EVENT : records
  PRODUCTION_CYCLE ||--o{ YIELD_RECORD : produces
  TRANSFER ||--|{ MOVEMENT : "is made of"
  PRODUCTION_CYCLE ||--o| ANIMAL : "details of one animal"
  PRODUCTION_CYCLE ||--o| LITTER : "details of a litter"
```

| Record | What it holds |
| --- | --- |
| `production_unit` | Where production happens: house, pen, pond, field, hive. Farm, kind, name, capacity, pack-defined attributes, and from M3 an optional link to a plot |
| `production_cycle` | One production run, shown as *batch*, *sow*, *litter* or *season*. Farm, unit, activity pack and its version, shape, name, start date, status, pack-defined attributes, and the few settings the farmer fixed for this cycle |
| `cycle_group` | A part of a cycle with its own count. Every counted cycle has one `main` group. An isolation group is a second one |
| `movement` | One change of a count (4.4) |
| `transfer` | A move between two cycles: two movements and the cost that goes with the animals ([[FP-ADR-012 - Costs follow the animals on split, merge and transfer\|ADR-012]]) |
| `activity` | A dated fact that changes no count: feed given, weighing, heat, pond check, weeding. Type, quantities, pack-defined fields, photo links |
| `health_event` | A treatment with its doses, a vaccination, a diagnosis |
| `yield_record` | What a cycle produces without ending: eggs, milk, honey, a harvest. Local unit, kilograms or pieces, grade, destination |
| `animal`, `litter` | Extra columns for a single animal or a litter ([[FarmPulse - DD-005 Pig Breeding and Litters\|DD-005]]) |

Every record also has: an identifier made on the phone (UUIDv7), organization and farm, **event date** and **entry date** ([[FP-ADR-016 - Two dates on every record|ADR-016]]), who recorded it and for whom, and, when it corrects another record, the identifier of that record.

Attributes that differ between activities are stored as JSON on the unit, cycle, activity or yield, and checked against the field list of the pack. Everything the engine calculates with is a real column: quantities, dates, groups, kinds and amounts are never in JSON.

Stock and money have their own tables. Feed and supplies change by **stock movements** (Inventory module), and amounts are **money lines** (Finance module, [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]). Both are append-only like count movements.

### 4.3 Five shapes of a cycle

| Shape | Used for | Count | Ends when |
| --- | --- | --- | --- |
| `group` | Broilers, fattening pigs, layers, fish, nursery plants | Calculated from movements. May be marked as an estimate (fish) | No live animal remains and the farmer closes it |
| `single` | Sow, boar, bull, dairy cow | 1, then 0 after an exit | The animal leaves |
| `litter` | Piglets before weaning, lambs, rabbits | Calculated, and linked to the mother | The last young is weaned or leaves |
| `area` | Maize, tomato, cocoa block, woodlot | None: size in hectares | The farmer ends the season or campaign |
| `run` | Drying, milling, hatching, honey extraction | None: inputs and outputs with quantities | The outputs are recorded |

A sow and a broiler batch are both cycles. This is why treatments, costs, waiting periods, sales and profit are written once.

### 4.4 Movements

The live count is never stored as a truth of its own ([[FP-ADR-010 - Animal counts come from movements|ADR-010]]). It is the sum of movements that are not voided.

| Kind | Effect on the count | Carries cost? | Notes |
| --- | --- | --- | --- |
| `arrival` | + | Purchase cost is a money line | The animals placed at the start, or added later |
| `birth` | + | No | Born alive, into a litter |
| `move_in`, `move_out` | + / - | Yes, through the transfer | Split, merge, weaning, fostering, selection |
| `isolate`, `return` | 0 | No | Between the main group and an isolation group of the same cycle |
| `death` | - | No | With a cause from the pack's list, or none |
| `sale` | - | No | Created with the sale |
| `home_use`, `given_away`, `lost` | - | No | Exits without income |
| `recount` | + or - | No | The difference after a physical count, with a reason |

- A movement has a positive quantity, a group it leaves, a group it enters, or both.
- Movements on the same event date are added together. The engine checks the count **at the end of each day**, so the order of entries within a day does not matter.
- A record is corrected by voiding it and adding a new one. Nothing is edited in place.
- The list of kinds is code. A pack chooses which kinds an activity uses and can forbid some. It cannot add a kind.

### 4.5 Behaviours: what the engine knows how to do

A pack switches behaviours on and gives them their numbers. Each behaviour is written and tested once.

| Behaviour | What the code does | What a pack sets | Arrives |
| --- | --- | --- | --- |
| Units, cycles, activities, typed fields | Stores, checks and shows records | Kinds, names, fields, required or not | M0 |
| Count by movements | Live count per day and per group, refusal of impossible counts | Allowed movement kinds | M1 |
| Isolation | Group inside a cycle, in and out | On or off | M1 |
| Transfers with cost | Cost share, origin links | Allowed targets | M1, M2 |
| Stock given | Stock movements, average cost, days left | Types of feed, warning limit | M1 |
| Weighing and growth | Averages, daily gain, feed conversion | Method (sample or each animal) | M1 |
| Plan by age | Dates, reminders, overdue | The items of the plan | M1 |
| Treatments and waiting period | Doses, safe-to-sell date, warnings | Species, products concerned | M1 |
| Alert on consecutive days | Runs over a limit, missed days | Limit, number of days | M1 |
| Breeding and litters | Mating, expected birth date, parity, litters | Gestation, names, reminders | M2 |
| Collection | Repeated output that does not reduce the count | Product, unit, grades | M5 |
| Estimated count | Exits in kilograms converted with an average weight | On or off | M5 |
| Area season | Size, inputs per hectare, harvests in local units | Units, stages | M5 |
| Run | Inputs to outputs, loss, cost passed on | Recipe, expected yield | M5 |
| Formulas written in packs | Reads simple formulas for new indicators | The formula | M7 |

### 4.6 Activity pack

A pack is a YAML file in the code repository, reviewed like code. Publishing turns it into one immutable JSON file per version.

| Section | Content | Rule |
| --- | --- | --- |
| `pack`, `version`, `engine`, `family`, `species` | Identity, and the lowest engine version that can run it | A phone ignores a version that needs a newer engine and keeps the one it has |
| `names` and every label | Keys to French and English texts | Both languages must exist |
| `unit_kinds`, `unit_attributes`, `cycle` (or `cycles` when a pack has several shapes) | Kinds of place, their fields, the shape of the cycle | Field types: whole number, decimal with unit, text, choice, date, yes or no |
| `behaviours` | Which behaviours are on, and their options | Only names from 4.5 |
| `activity_types` | Dated facts specific to this activity, with their fields | They never change a count or a stock |
| `sale_units` | Units in which the product may be sold, and the default: head, kilogram, litre, tray, piece, local measure | Animals sold by the kilogram also need the number of animals |
| `settings` | Key, type, default, minimum, maximum, and where it may be changed | See 4.8 |
| `plans` | Vaccine and treatment plans by age, daily tasks | Items carry a source |
| `figures` | Names of the calculations to show | Only names that exist in code until M7 |

**Two checks before publishing** ([[FP-109]]):

1. *Structure:* the file follows the JSON Schema of packs.
2. *Meaning:* every referenced key exists, both languages are complete, defaults are inside their limits, every behaviour is known, and **every health value has a source or is left empty with `ask: vet` or `ask: farmer`**. An empty value makes the app ask the farmer; it never becomes zero.

**Broiler example** (shortened)

```yaml
pack: poultry-broiler
version: 1
engine: 1
family: poultry
species: chicken
unit_kinds: [house, pen]
unit_attributes: { house: { capacity: { type: integer, min: 1 } } }
cycle: { shape: group, label: broiler.batch }
behaviours:
  movements:  { in: [arrival, move_in], out: [death, sale, home_use, given_away, lost, move_out] }
  isolation:  { enabled: true }
  stock_given: { kind: feed, types: [starter, grower, finisher, other] }
  weighing:   { method: sample }
  age_plan:   { plan: broiler-health }
  treatments: { products: [meat] }
  consecutive_alert: { event: death }
  transfers:  { to: [group] }
sale_units: { live_animals: { default: head, allowed: [head, kilogram] } }
settings:
  arrival_day_number:    { type: integer, default: 1, min: 0, max: 1, levels: [farm, cycle], ask: farmer }
  death_limit_per_day:   { type: integer, default: 5, min: 1, levels: [farm, cycle], ask: farmer,
                           source: "Farmer Research, answer 2, for 1,000 birds" }
  death_days_in_a_row:   { type: integer, default: 2, min: 1, max: 7, levels: [farm, cycle], ask: farmer,
                           source: "FP-ADR-013, a proposal" }
  death_limit_one_day:   { type: integer, default: null, levels: [farm, cycle], ask: farmer }
  low_feed_days:         { type: integer, default: 7, min: 1, levels: [farm],
                           source: "February 2026 PRD, section 9.2" }
  usual_age_at_sale:     { type: integer, default: null, levels: [farm, cycle], ask: farmer }
death_causes: [disease, accident, heat, predator, unknown, other]
plans:
  broiler-health: { items: [], ask: vet }
figures: [live_count, death_rate, batch_cost, feed_conversion, daily_gain, lowest_price, profit]
```

The plan is empty on purpose. The February documents name vaccines and days, but give no veterinary source for them. The plan is filled when a vet has approved it; until then farmers can write their own items.

**Pig example** (shortened): one pack with three shapes.

```yaml
pack: pig
version: 1
engine: 1
family: pigs
species: pig
unit_kinds: [pen, farrowing_pen]
cycles:
  fattening: { shape: group,  label: pig.batch }
  breeder:   { shape: single, label: pig.breeder, attributes: { sex: [sow, boar], breed: text } }
  litter:    { shape: litter, label: pig.litter }
behaviours:
  isolation:  { enabled: true }
  stock_given: { kind: feed, types: [starter, grower, finisher, sow, other] }
  weighing:   { method: sample_or_each }
  treatments: { products: [meat] }
  consecutive_alert: { event: death }
  breeding:   { mother: breeder, young: litter }
  transfers:
    litter:    { to: [litter, group] }
    fattening: { to: [group, single] }
    breeder:   { to: [group] }
sale_units: { live_animals: { default: head, allowed: [head, kilogram] } }
settings:
  gestation_days:        { type: integer, default: 114, min: 100, max: 130, levels: [farm], ask: vet,
                           source: "DD-005, section 4.5" }
  heat_return_from_day:  { type: integer, default: 18, min: 1, levels: [farm], ask: vet, source: "DD-005, section 4.5" }
  heat_return_to_day:    { type: integer, default: 24, min: 1, levels: [farm], ask: vet, source: "DD-005, section 4.5" }
  weaning_age_days:      { type: integer, default: null, levels: [farm, cycle], ask: farmer }
  death_limit_per_day:   { type: integer, default: null, levels: [farm, cycle], ask: farmer }
  sow_costs_to_litter:   { type: boolean, default: true, levels: [farm] }
figures: [live_count, death_rate, batch_cost, feed_conversion, daily_gain, sow_comparison, lowest_price, profit]
```

**Fish example** (shortened), adapted from the tilapia pack of the July architecture:

```yaml
pack: aquaculture-pond
version: 1
engine: 2                        # needs collection and estimated counts, M5
family: aquaculture
species: fish
unit_kinds: [pond, cage, tank]
unit_attributes:
  pond: { surface_m2: { type: decimal }, depth_m: { type: decimal }, water_source: { type: choice } }
cycle: { shape: group, label: fish.stocking_cycle, attributes: { fish_species: [tilapia, catfish] } }
behaviours:
  movements:  { in: [arrival, move_in], out: [death, sale, home_use, given_away, lost, move_out] }
  estimated_count: { enabled: true }
  stock_given: { kind: feed, types: [pellet, other] }
  weighing:   { method: sample }
  treatments: { products: [meat] }
activity_types:
  - { id: water_check, fields: { ph: decimal, temperature_c: decimal, oxygen_mg_l: decimal } }
sale_units: { fish: { default: kilogram, allowed: [kilogram, piece] } }
settings:
  water_check_every_days: { type: integer, default: null, levels: [farm], ask: farmer }
figures: [live_count_estimated, survival_rate, batch_cost, feed_conversion, daily_gain, profit]
```

Story [[FP-114]] writes these three packs for real in M0 and proves that the model holds them, before any broiler screen is built.

### 4.7 Country pack

A country pack answers the questions that change at a border. Cameroon is the first one ([[FP-110]]).

| Section | Cameroon | Source |
| --- | --- | --- |
| Identity | `cm`, languages French then English | Decision of 2027-01-01 |
| Money | `XAF`, no decimals, shown as `1 250 FCFA` | July 2026 architecture, section 9.1 |
| Dates and numbers | DD/MM/YYYY in both languages, time zone `Africa/Douala` | Decision of 2027-01-01 |
| Local units | Name, product, kilograms. The values of July (100 kg maize bag, 25 kg tomato basin, 20 kg plantain bunch) have no source and must be checked before they are used | Open question 5 |
| Agro-ecological zones | Five zones with their regions | July 2026 architecture, section 9.1; to check before M5 |
| Active activity packs | Broiler in M1, pig in M2, then M5 | [[FarmPulse - Roadmap\|Roadmap]] |
| Channels of each kind of message | App, SMS, WhatsApp, email, in order | [[FarmPulse - DD-009 Plans, Cooperatives and Channels#4.14 Which channel carries a message\|DD-009 §4.14]] |
| Providers by name | SMS, WhatsApp, email, payments, weather | [[FarmPulse - DD-001 System Architecture\|DD-001]] |
| Document templates, data law | Receipt layout, consent texts | [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]], [[FarmPulse - Data Protection Impact Assessment\|DPIA]] |

A country pack can also change the **default** of an activity pack's setting, for example the kilograms in a bag of feed. It cannot switch on a behaviour the activity pack does not use.

### 4.8 The order in which settings apply

Later layers win:

| # | Layer | Who changes it | Example |
| --- | --- | --- | --- |
| 1 | Platform | FarmPulse, in a release | Reminder hour |
| 2 | Activity pack | FarmPulse, by publishing a version | 2 days in a row for the death alert |
| 3 | Country pack | FarmPulse, by publishing a version | Kilograms in a feed bag |
| 4 | Farm | Owner or Manager | "My limit is 4 deaths a day" |
| 5 | User | Each person, for themselves | Language, which alerts I receive and by which channel |

Rules:

- **The user layer never changes a calculation.** It only holds display and notification choices. Two people looking at the same batch always see the same figures.
- **A batch may hold its own value** for settings that list `cycle` in `levels`, such as the death limit of a batch of 200 birds. This value is a field of the batch, set when it starts or later. It is not a sixth layer of packs.
- Each setting has limits. A value outside them is refused with the reason, at every layer.
- An empty value means "not known". The app asks, or switches the feature off and says so. It never replaces an unknown health value with a guess.
- Changing a farm setting keeps its history: old value, new value, who, when.
- An owner with several farms can copy settings from one farm to another. There is no shared layer above the farm.

**Example.** Death limit: the platform has none, the broiler pack says 5, the Cameroon pack says nothing, the farm says 4, and batch B7 says 2. Batch B7 uses 2, the other batches use 4, and another farm uses 5.

One function resolves settings. It runs **on the phone**, because a farmer changes a setting without internet and expects it to work at once, and on the server, with shared calculation cases. This changes the July plan, which resolved settings on the server only.

**Values are copied into the records that use them.** Kilograms per bag, waiting days and gestation days are written into the record. Changing the setting later never rewrites the past.

### 4.9 Versions and publication

```mermaid
sequenceDiagram
  participant A as Pack author
  participant CI as Automatic build
  participant S as Server
  participant P as Phone
  A->>CI: Propose version 2 of a pack
  CI->>CI: Check structure, meaning, sources, languages
  CI->>S: Publish as a new immutable file
  P->>S: Sync, and ask which versions are current
  S-->>P: List of packs, versions, needed engine
  P->>P: Download what is missing, keep the rest
  Note over P: New batches use version 2.<br/>Running batches stay on version 1.
```

- A published version is never changed. A mistake is fixed by a new version.
- **A cycle keeps the activity pack version it started with.** Farm settings are different: a change applies to running batches from that moment, because the farmer expects it.
- A version can be marked *urgent* when an old health value is wrong. The app then shows the change to farmers with running batches and asks them to accept it. Nothing changes silently.
- The packs of the home country are inside the installed app, so a new phone works before its first download.
- The phone keeps every version that one of its cycles uses.

### 4.10 What a farm can add (FR-014)

| The farmer can | Limits |
| --- | --- |
| Create an activity type: name, icon, fields, an optional cost, an optional repeat reminder | It records facts. It cannot change a count, a stock or a waiting period |
| Add fields to a unit, a batch, an animal or an existing activity | Same field types as a pack. A field can be hidden, never deleted, so old values stay readable |
| Add items to lists: death causes, feed types, expense categories | Items can be renamed or hidden |
| Write their own vaccine and treatment plan | Items say "written by you" instead of a source |
| Change any setting that allows the farm level | Within its limits |

Farm additions are ordinary synced records with the farm's identifier. They are stored beside the pack, not inside it, so a new pack version never overwrites them. Custom fields appear in exports. They do not appear in calculations.

### 4.11 What a pack cannot do

This is deliberate. Each of these needs code, tests and a release:

| Not possible in a pack | Why |
| --- | --- |
| Add a kind of movement or a shape of cycle | Counts and costs must be right in every case |
| Change how profit, cost shares, payments or corrections work | Money rules must be the same for everyone, and provable |
| Change who may see or do what | Permissions are security |
| Change how conflicts are settled | Records would be lost |
| Write a new formula (until M7) | A formula must give the same result in Kotlin and C# |
| Create a new kind of alert or a new screen | Packs only choose and set existing ones |
| Use a waiting period that is not a number of days | See below |
| Link lots, shipments and export documents | Traceability is evidence and has a fixed structure (M6) |
| Call an outside service | Every provider has its own tested connection |

Two limits are already known for M5:

- **Waiting periods per product.** Eggs and milk need their own waiting period, separate from meat. The European Union's rule for medicines used outside their authorization, for example, sets separate periods for meat, milk, eggs and aquatic animals ([Regulation (EU) 2019/6, Article 115](https://eur-lex.europa.eu/eli/reg/2019/6/oj/eng), read on 2027-01-01). A medicine therefore has one number of days **per species and product**, and a sale is checked against the product sold ([[FarmPulse - DD-006 Sales, Payments and Profit#4.4 Sales|DD-006 §4.4]]). The field exists from M1 with the single value `meat`, which is all that broilers and pigs need. Eggs arrive with [[FP-216]], milk with [[FP-218]].
- **Fish use degree-days.** The same article expresses the period for aquatic animals in degree-days: days multiplied by water temperature. The engine counts days. Fish therefore need new code in [[FP-219]], not only a pack.

**The honest version of "no code".** The July document says a new activity family needs no code change. That is true only when the family uses behaviours of 4.5 that already exist. The first activity of a new kind pays for its behaviour once, and the following ones reuse it.

### 4.12 How the M5 activities map

| Activity | Unit | Shape | Comes in | Repeats | Goes out | New code needed |
| --- | --- | --- | --- | --- | --- | --- |
| Layers ([[FP-216]]) | House | `group` | Arrival | Feed, **egg collection** | Eggs, then the hens | Collection; waiting period for eggs |
| Hatchery ([[FP-217]]) | Incubator | `run` | Eggs set | Checks | Live chicks, which start a batch | Run whose output is a count |
| Cattle, sheep, goats ([[FP-218]]) | Herd, pen | `single` and `group` | Birth, purchase | Weighing, **milk** | Sale, death, home use | Figures per period, because a herd never ends |
| Fish ponds ([[FP-219]]) | Pond, cage, tank | `group`, estimated | Stocking | Feed, sampling, water checks | Harvest in kilograms | Estimated count; degree-days |
| Bees ([[FP-220]]) | Hive, apiary | `group` of colonies | Colony, swarm | Inspection, **honey** | Loss, sale | None beyond collection |
| Mushrooms ([[FP-220]]) | Room | `group` of bags | Bags prepared | Several **harvests** | Discarded bags | None beyond collection |
| Rabbits, snails, other small livestock ([[FP-220]]) | Pen, cage | `group`, `single`, `litter` | Purchase, birth | Feed, weighing | Sale, home use, death | None: breeding of M2 with other settings |
| Field crops, vegetables ([[FP-221]]) | Plot, bed | `area` | Seed, inputs | Weeding, fertilizer, treatment | **Harvest** in local units | Area season |
| Nurseries ([[FP-221]]) | Nursery bed | `group` of plants | Sowing | Watering, treatment | Sale, planting out, loss | None beyond area season inputs |
| Cocoa, coffee, other trees ([[FP-222]]) | Block | `area`, one cycle per campaign | Planting, inputs | Pruning, treatment | **Harvests** over the campaign | Costs of the years before the first harvest |
| Woodlots, forest products ([[FP-223]]) | Stand | `area`, several years | Planting | Thinning | Timber, collected products | Same as trees |
| Processing ([[FP-224]]) | Line, dryer | `run` | Input lots | Checks | Output lots, loss | Run, and sharing cost between several outputs |
| Mixed farm profit ([[FP-225]]) | All | All | | | | Value of produce used on the farm, such as maize fed to chickens |

The order inside M5 should follow this table: collection first (layers, bees, mushrooms), then area, then run.

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| A pack with a mistake reaches phones | Wrong names, wrong defaults | Checks before publishing; reports from farmers | Publish a corrected version; running cycles keep their version unless the farmer accepts the urgent change |
| A health value without a source | A farmer trusts a guess | The meaning check refuses it | Value left empty, the app asks |
| The phone's engine is too old for a new pack | New activity not visible | The phone reports its engine version at sync | Keep the previous version and say "update the app" |
| Phone and server resolve a setting differently | Different figures for the same batch | Shared calculation cases; comparison of totals at sync | Fix the code; the server's value is shown meanwhile |
| A farmer sets a strange limit | Too many or no alerts | Limits on each setting | Show the default beside the value, one tap to go back |
| Too many custom fields | Slow entry screens | Count per farm in platform figures | Custom fields sit under "more" and never on the two-minute daily path |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| How to hold many activities | One model with packs · one module and one schema per activity · everything in free JSON | One model with packs ([[FP-ADR-004 - One production engine with activity packs\|ADR-004]]). Separate modules repeat counts, costs and alerts. Free JSON cannot protect a count or a sum |
| Where a sow fits | A cycle of shape `single` · a separate animals module | A cycle. Costs, treatments, waiting periods, sales and sync then work without a second version |
| Where settings are resolved | On the phone and the server with shared cases · on the server only (July) | Both. A setting changed offline must work at once |
| Running batches and new pack versions | Keep the starting version · always use the newest | Keep the starting version. Rules must not change under a farmer in the middle of a batch |
| Logic in packs | Named behaviours and figures, formulas in M7 · a small language from the start | Named behaviours. A language has to be built twice, secured and explained before it helps one farmer |
| Format | YAML written, JSON published · JSON only · tables edited in an admin page | YAML for authors, because it allows comments and sources beside values; one automatic conversion at build time. The admin page comes in M3 |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Packs are signed by the publishing build and checked by hash on the phone. They contain no code. Only a Platform administrator can publish from M3, and it is logged |
| Privacy | Packs hold no personal data. Farm additions belong to the organization and follow its isolation rules ([[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]]). Names of custom fields may reveal things, so they are never copied into logs |
| Reliability | Packs of the home country ship inside the app. No screen waits for a download |
| Observability | Pack version and engine version on every sync; number of farms per pack version |
| Cost | Packs are small static files on the same storage as other files |
| Accessibility and localization | Every label is a key with French and English. Audio for labels arrives with M7 ([[FP-248]]) |

## 8. Testing and rollout

- **Model:** the three packs of 4.6 are loaded in [[FP-114]], and a short story of each (start, feed, loss, output, close) is replayed on the phone code and on the server code.
- **Pack checks:** one bad example per rule of 4.6 must be refused with a clear message.
- **Settings:** calculation cases for the order of layers, the batch value, limits and empty values.
- **Versions:** a batch started on version 1 gives the same figures after version 2 is published.
- **Rollout:** the broiler pack and the Cameroon pack ship inside the first pilot build. Pig in M2. A pack for M5 is first given to one farm, then opened to all.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Who approves the broiler vaccine plan that ships in the pack, and from which source? | Vet | M1 |
| 2 | Which library checks packs against the JSON Schema in the .NET build? NJsonSchema is listed as MIT on NuGet. JsonSchema.Net asks a maintenance fee for its binary package (both read on 2027-01-01). The choice belongs to [[FP-109]] | Aniki | M0 |
| 3 | Should an owner of several farms be able to set a value for all farms at once, instead of copying it? | Aniki | M3 |
| 4 | Is arrival day "day 1" or "day 0" for the farmer and for the hatchery's vaccine card? | Farmer | M1 |
| 5 | Which local units are used, and how many kilograms is each? | Farmer | M5 |
| 6 | For trees, over how many years should the costs before the first harvest be spread? | Aniki, with an accountant | M5 |
| 7 | When a run gives several products, is cost shared by weight or by value? | Aniki, with a processor | M5 |
| 8 | At what price should produce used on the farm be counted: its cost, or the market price? | Farmer | M5 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
