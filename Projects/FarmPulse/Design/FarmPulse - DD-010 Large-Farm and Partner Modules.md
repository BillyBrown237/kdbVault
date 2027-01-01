---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-010"
---
# FarmPulse - DD-010 Large-Farm and Partner Modules

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-069, 092 to 111 of the [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - DD-001 System Architecture\|DD-001]] · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] · [[FarmPulse - DD-009 Plans, Cooperatives and Channels\|DD-009]] |

## 1. Context and scope

This document sketches the last two milestones. **M6** serves large farms, companies and their partners. **M7** turns the records into comparisons and forecasts, and opens other countries. It also covers plots and land, which start in M3.

It is a sketch on purpose. These modules are far away, and nobody from a large farm, an export company, a certifier or a lender has been asked yet. Its job is to check that the base built in M0 to M5 can carry them, and to name what must be learned first. **Each section must be rewritten before its milestone starts.**

Modules and their milestones are in [[FarmPulse - DD-001 System Architecture|DD-001]], roles and grants in [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]], cooperatives in [[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]].

## 2. Goals and non-goals

**Goals**

- A large farm uses the same engine, sync and money rules as a small one
- A product can be followed back to the farms it came from
- An outside system gets what the farm allows, and no more
- Every comparison or forecast says what it is based on

**Non-goals**

- Replacing accounting software, a certifier, a laboratory or a customs declaration
- Steering machines or opening valves
- Scores that decide on a person or a credit
- Any of this on the screens of a small farm

## 3. Requirements

| Requirement | Section |
| --- | --- |
| FR-069 Plots, land, soil (M3) | 4.1 |
| FR-105 Sites and own roles | 4.2 |
| FR-092, FR-093 Equipment, water | 4.3 |
| FR-094 Storage and quality | 4.4 |
| FR-095 Shipments | 4.5 |
| FR-096 Contracts and out-growers | 4.6 |
| FR-097 Lots and export documents | 4.7 |
| FR-098, FR-100 Certification, sustainable practices | 4.8 |
| FR-099 Credit, insurance, subsidies | 4.9 |
| FR-101, FR-102 Public API, webhooks, company sign-in | 4.10 |
| FR-103 Accounting | 4.11 |
| FR-104 Sensors and satellite | 4.12 |
| FR-106, FR-107, FR-108 Indicators, comparisons, forecasts | 4.13, 4.14 |
| FR-109, FR-110 Disease signals, government view | 4.15 |
| FR-111 Second country and region | 4.16 |

## 4. Design

### 4.1 Plots and land (M3, Land)

| Record | Content |
| --- | --- |
| `plot` | Name, border or point, area calculated from the border, **area declared by the farmer**, slope, water |
| `plot_right` | Owned, rented, shared, community; dates; optional document |
| `soil_test` | Date, laboratory, values, file |

- The two areas are kept side by side. The app never replaces what the farmer declared.
- A border is walked with the phone, or drawn. Poor GPS accuracy is shown.
- A plot can be divided or merged. The old one is closed, not erased, because harvests point to it.
- Positions are personal data of the farmer. They leave only through a grant.

### 4.2 Sites and own roles (M6, Land and Orgs)

- A **site** is a group of farms and stores inside an organization. A farm without a site works as before.
- The scope of a membership can name sites. The permissions stay the same.
- An **own role** is a named set of permissions, for example "Storekeeper: stock".
- Since M3 the owner can already add six rights to a Manager ([[FP-ADR-024 - Fixed rights for a manager, extra rights from the owner|ADR-024]]). Own roles go further: any set, for any person.
- Nobody can give a right that they do not have.
- Some rights stay with the owner: delete the organization, pay the plan, give grants, name another owner, open money to a role.
- Changing a role changes what its members' phones may hold, so they download a fresh copy.
- A second person's approval for large expenses is an idea to ask about, not a decision.

### 4.3 Equipment and water (M6)

| Module | Records | Rules |
| --- | --- | --- |
| **Equipment** | Machine, tool or building; meter readings; maintenance plan; work done; fuel | A meter never goes back, unless it was replaced. The next service is calculated by hours, by date, or both. Its cost becomes an expense in Finance |
| **Water** | Source, irrigation plan, water used | Volume from the meter. Without a meter, only the duration is kept. The app never invents a volume |

Example: last service at 420 hours, one every 250 hours. At 655 hours, the service is due at 670, in 15 hours.

Reminders use the phone, as for vaccines. Water for animals is a use of a source, like irrigation (proposal).

### 4.4 Storage and quality (M6)

- **Stock changes only by movements**, as everywhere: received, graded, moved, lost, taken out. A store cannot give more than it holds.
- **Storage** knows places and conditions. **Quality** knows grades, tests and limits. Inventory (M1) keeps the quantities of inputs such as feed.
- Grading divides a quantity. The parts always add up to the whole: 5,000 kg becomes 3,800 of grade A, 1,000 of B and 200 refused.
- A loss needs a reason. A value over a limit warns and marks the stock. It does not block the record.
- Grades and limits come from the activity pack, with a source.

### 4.5 Shipments (M6, Logistics)

```mermaid
stateDiagram-v2
  [*] --> Prepared
  Prepared --> Loaded: quantity leaves the store
  Loaded --> Delivered: the receiver confirms
  Delivered --> Closed: differences explained
  Prepared --> Cancelled
```

- The receiver's quantity is a second figure. 2,000 kg loaded and 1,960 received shows 40 kg missing, 2.0%, and asks for a reason.
- After departure, a change is a correction that stays visible.
- The driver can record the delivery without internet.
- Temperature is followed when the product needs it, typed or read by a sensor.

### 4.6 Contracts and out-growers (M6, Contracts)

- A contract has a buyer, a grower, a product, a quantity, a price, dates, advances, and a limit on what is deducted from each delivery.
- Each new version must be accepted by both sides. Earlier deliveries keep their price.
- A delivery can be disputed. Nothing is deducted while it is disputed.
- Accounts of growers work like member accounts ([[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]]): lines only, readable by the grower.
- The company sees the contract and the deliveries. To see the grower's farm, it needs a grant.

**Example.** 1,000 kg at 400 FCFA, advance of 150,000, at most 40% deducted.

| Delivery | Value | Deducted | To pay | Advance left | Quantity left |
| --- | --- | --- | --- | --- | --- |
| 600 kg | 240,000 | 96,000 | 144,000 | 54,000 | 400 kg |
| 450 kg | 180,000 | 54,000 | 126,000 | 0 | 50 kg more than promised |

Payments stay outside or go through a licensed partner ([[FP-ADR-022 - Licensed partners for money moved on behalf of others|ADR-022]]).

### 4.7 Lots and export documents (M6, Traceability)

A **lot** is a quantity of product that stays together. Its life is a list of steps that is only added to.

```mermaid
flowchart LR
  A["Harvest A<br/>300 kg"] --> P["Processing<br/>600 kg in"]
  B["Harvest B<br/>200 kg"] --> P
  C["Harvest C<br/>100 kg"] --> P
  P --> L["Lot<br/>240 kg"]
  L --> S["Store"] --> E["Shipment"]
```

- Each step links input lots to output lots with quantities. From a shipment one finds the farms, and from a farm one finds the shipments.
- No more leaves a lot than entered it.
- A correction is a new step. A wrong step stays visible.
- Mixing two lots mixes their origins. The app then names all possible origins, and never guesses which bag came from whom.
- A public page for a buyer shows product, region and dates. No name, phone number or exact place.
- A batch of animals sold alive is also a lot (proposal).

Since M0 the base is ready: every harvest, run and movement knows its source.

**Export documents** are made from records and a template. If a fact is missing, the document is not made, and the missing fact is named. A document that was produced never changes.

**The European rule on deforestation** is the first known need for cocoa and coffee. Read on 2027-01-01:

| Fact | Source |
| --- | --- |
| It covers cattle, cocoa, coffee, oil palm, rubber, soy and wood | [European Commission](https://green-forum.ec.europa.eu/nature-and-biodiversity/deforestation-regulation-implementation_en) |
| It applies to large and medium operators since 30 December 2026, and to most micro and small ones from 30 June 2027 | Same page |
| Plots are described with at least 6 decimals of latitude and longitude. Plots of more than 4 hectares need a border, except for cattle | [Commission, questions and answers](https://acceptance.eudr.webcloud.ec.europa.eu/tracesnt/help/eudr-documentation/operator/faq.html) |

So positions keep at least 6 decimals from M3 on. The rule has been delayed and changed before. Read the official text again when [[FP-232]] starts. The declaration is made by the company that puts the product on the European market, in the Commission's system. FarmPulse prepares the facts.

### 4.8 Certification and sustainable practices (M6)

- **Certification:** a scheme is a list of requirements. Each one points to records that count as proof, with a period. The app shows what has a proof, what is missing and what is too old.
- It says "the file is complete", never "the farm is certified".
- An auditor receives a grant with an end, and each page opened is logged.
- The lists belong to the schemes. Using them in the app needs their permission.
- **Practices:** what was done, where, when, with a photo, and the inputs per hectare. 75 kg on 0.5 hectare is 150 kg per hectare. Without an area, no figure.
- **Carbon:** facts only. No quantity and no promise of payment without a recognized method and a specialist.

### 4.9 Credit, insurance and subsidies (M6, Partnerships)

```mermaid
sequenceDiagram
  participant F as Farmer
  participant A as FarmPulse
  participant P as Partner
  P->>A: List of records needed
  A->>F: Shows the exact figures that will leave
  F->>A: Removes some, confirms with PIN
  A->>P: Grant until the answer, 90 days at most
  P->>A: Answer and payment dates
  A->>F: Answer, then the access ends
```

- FarmPulse gives no score and no opinion. The partner decides and must say how to contact them.
- The money goes from the partner to the farmer.
- The farmer sees if FarmPulse is paid for the contact.
- The lawyer must first say if this is allowed, and if it counts as "profiling" ([[FarmPulse - Data Protection Impact Assessment|DPIA]], question 12).

### 4.10 Public API, webhooks and company sign-in (M6)

**Keys**

- A key belongs to an organization, with chosen permissions, an optional scope, an end date and a limit of requests. It is shown once and stored hashed.
- It passes through the same access function as a phone. A key without `money.read` never receives an amount, and a private activity stays private.
- A missing record and a forbidden record give the same answer.
- Writing needs an idempotency key, so that a repeated request creates one record.
- The form of addresses, pages and errors is in the [[FarmPulse - API Style Guide]].

**Webhooks**

- An event is sent by the job table of [[FarmPulse - DD-001 System Architecture|DD-001]], with an identifier, the time and a signature. The receiver checks the signature and ignores what it has already seen.
- It holds identifiers and allowed fields. It respects the rights of the key.
- Tries are spaced out over a period to decide. Then the event is marked as failed and can be sent again by hand.
- Addresses inside private networks are refused, when they are registered and at each sending.
- First events (from July): harvest recorded, lot shipped, contract delivery. Sale recorded is added.

**Company sign-in** is in [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]].

### 4.11 Accounting (M6, Finance)

- An accountant links each kind of sale, payment and expense to an account number. Without a number, the export stops and names the kind.
- The file is balanced. In the worked example of the batch, both sides hold 4,216,000, with 220,000 on the customers' account.
- An exported period does not change. A correction appears later, as a reversing entry and a new one.
- Files first (CSV). A direct link to Sage, SAP or QuickBooks only for a real customer.
- The chart of accounts and the dates must be given by an accountant.

### 4.12 Sensors and satellite images (M6, Equipment and Land)

```mermaid
flowchart LR
  S["Sensors"] --> G["Box on the farm<br/>keeps readings offline"]
  G --> I["Entry point<br/>key per box"]
  I --> R[("Readings,<br/>by month")]
  R --> U["Summary per hour<br/>on the house or plot"]
  U --> A["Alert"]
  SAT["Satellite source"] --> N["Vegetation index<br/>per plot"]
```

- A reading has the time of measure and the time of arrival, like every record. It is an attachment of a unit. It never changes a count, stock or money.
- Impossible values are kept as faults and start no alert. Silence is shown as silence, not as "normal".
- Raw readings are erased after a time to decide. Hourly summaries stay. This protects the size of the database.
- HTTP first. Another protocol such as MQTT only if the chosen sensors need it, because it adds a server.
- Clouds hide fields. The app gives the date of the last clear image, and no value for later.
- July named Sentinel-2 images. Their source, licence and cost must be checked when [[FP-241]] starts.

### 4.13 Indicators (M7, Analytics)

An indicator is described in the **activity pack**: name, formula, unit, facts needed, and whether it reveals money.

- Formulas use a short list of operations, without loops or conditions written by hand. Kotlin and C# must give the same result ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp|ADR-021]]).
- A formula that uses an unknown fact cannot be published.
- If a fact is missing, the app says which one. It does not show zero.
- Indicators with money follow the money rules. The death rate, feed conversion and profit of M1 stay in the engine; this opens the same possibility to every pack.

### 4.14 Comparisons and forecasts (M7, Analytics)

**Comparisons** are calculated at night, from farms that accepted this use.

| Rule | Value |
| --- | --- |
| Smallest group | 10 farms (proposal of the DPIA) |
| Largest part of one farm | 25% (same) |
| Place | Division or larger |
| Filters | Fixed groups only |
| Shown | Own value, middle value, number of farms |
| Hidden groups | Cannot be found by subtraction |

A farmer who refused to be counted still sees the comparison.

**Forecasts** start simple: the farm's own last days, continued.

| Forecast | Method | Example |
| --- | --- | --- |
| Feed | What is left, divided by the average of the last 7 days | 300 kg at 60 kg a day: 5 days |
| Sale date | Weight left to gain, divided by the gain per day | From 1.4 to 2.0 kg at 60 g a day: 10 days |
| Cash, next 30 days | Debts with a date, planned costs | To design with a farmer |
| What if | The profit calculated again with another price. Nothing is saved | To design |

- Each forecast is labelled as an estimate and says what it used. With too few facts, no forecast.
- February and July thought of machine learning. It comes only when enough closed batches exist, when a simple method has been measured, and when it does better. No separate program for it is planned now.

### 4.15 Disease signals and government view (M7)

**Signals**

1. Each night, count the farms with a death alert, per activity and division, among farms that accepted.
2. If the number passes a limit, a named vet receives a signal: division, activity, number of farms. No names.
3. The vet decides: nothing, ask, or prepare a warning ([[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]]).
4. The decision and its reason stay in the history.

- A division with fewer than 10 farms is never named. Its figures join a larger area.
- FarmPulse never sends "there is a disease" by itself. Some diseases may have to be reported to an authority: a lawyer and a vet must say which, and by whom.
- Nobody may be available to read signals. Without a named person, the feature stays closed.

**Government view**

- Fixed reports by area and period, with the same limits as comparisons. No money. No way from a figure to a farm.
- Reports are prepared tables. The analyst's account has no access to anything else.
- It opens after a signed agreement. Downloads are logged.
- If an authority asks for the records of one farm, the answer belongs to Aniki and a lawyer, not to this screen.

### 4.16 Second country and second region (M7)

**A second country** is a pack. What must be ready before it opens:

| Need | Who |
| --- | --- |
| Money, dates, units, zones, languages | A farmer and a vet of that country |
| Activity packs: words, vaccine plan, medicines, waiting periods | Same |
| Consent texts, data law, documents | A lawyer of that country |
| SMS, payment, weather suppliers | Aniki |

A pack without its legal texts or its medicine list cannot be opened. A test country with a currency that has decimals is used from M0, to find hidden habits such as "FCFA" in the code.

**A second region** is a complete copy of the platform in another place ([[FarmPulse - DD-001 System Architecture|DD-001]], growth path, step 5).

```mermaid
flowchart TB
  D["Common directory<br/>phone number to region"]
  D --> R1["Region A<br/>API, worker, database, files, backups"]
  D --> R2["Region B<br/>API, worker, database, files, backups"]
  R1 -. "grouped results only" .-> X["Comparisons"]
  R2 -. "grouped results only" .-> X
```

- An organization lives in one region. Its records, photos, backups and logs stay there.
- The common directory holds only a hash of the phone number made with a secret key, and the region.
- A person with organizations in two regions has a session in each.
- Packs and plans are published to all regions.
- Do this only for a law or a customer that requires it. It doubles the work of running the platform.

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| A module built on guesses | Useless to large farms | Nobody uses it | One real customer before each module starts |
| A lot without a source | A document cannot be made | Check when the lot is made | Name the missing fact early |
| A rule for export changes | Documents refused | Reading of the official text, planned | Templates with versions |
| A leaked API key | Someone reads a farm | Unusual use, new address | Scope, end date, replace the key |
| A customer's address does not answer | Late events | Failed jobs | Spaced tries, then by hand |
| Too many sensor readings | Slow database | Size per organization | Limits, summaries, erasure |
| A wrong forecast | Bad decision | Compare forecast and reality | Label, simple method, own facts shown |
| A small group reveals a farm | Breach of trust | Test with small groups | Limits of 4.14 |
| A false disease signal | Panic, falling prices | The vet's decision | A person between the signal and the farmers |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Lots | Steps that are only added · a blockchain · a field on each harvest | Steps. The need is to show who did what, inside one platform. A blockchain does not make a false weight true |
| Own roles | Sets of permissions · fixed roles only | Sets. The code already checks permissions |
| Partners | Grants for each request · open access by partner | Grants. The farmer sees and ends each one |
| Accounting | Files first · links to software first | Files. One format that the accountant approves helps everybody |
| Forecasts | Simple method first · machine learning first | Simple. It can be explained, and there is no data to learn from yet |
| Sensor readings | PostgreSQL with one part per month · a special database | PostgreSQL until the volume proves otherwise |
| Region | A complete copy · one database spread over countries | A copy. Simple to explain to an authority |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | One access function for phones, web, keys, partners and events. See T17, T18 and T24 in the [[FarmPulse - Threat Model]] |
| Privacy | Positions, growers and workers are personal data. Grouped figures follow the same limits everywhere. Several questions in the [[FarmPulse - Data Protection Impact Assessment\|DPIA]] can stop a story |
| Reliability | These modules depend on the base and never the other way round. If one stops, daily records continue |
| Observability | Use per module, so that Aniki sees what is worth improving. Calls and failures per key |
| Cost | Readings, images, documents and events are counted for each organization |
| Accessibility and localization | Hidden on small farms. Documents in the language that the receiver needs |

## 8. Testing and rollout

- The numbers in this document become calculation cases, or tests of their module.
- **Trace test:** a made-up product of 50 farms, followed in both directions, with a correction in the middle.
- **Key test:** every route, with a key that has no rights.
- **Small groups:** 9, 10 and 11 farms, one farm with 30%.
- **Load:** 1,000 people ([[FP-242]]) before the first large customer.

Each module opens for one real user first: one large farm, one exporter, one certified cooperative, one partner. Before a module starts, its section here is rewritten with that user.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Which real large farm, exporter and certified cooperative will help to design M6? | Aniki | Before M6 |
| 2 | Which certification comes first, and may its list be used? | Aniki | M6, [[FP-233]] |
| 3 | What must a contract with a small grower contain, and what is the fair limit for deductions? | Lawyer | M6, [[FP-234]] |
| 4 | Are a public API, credit files and comparisons allowed by the law? | Lawyer | M6, [[FP-235]], [[FP-237]] |
| 5 | Which accounts, journals and dates does an accountant in Cameroon need? | Aniki, with an accountant | M6, [[FP-240]] |
| 6 | Which sensors can be bought and repaired in Cameroon? Which problem comes first? | Aniki | M6, [[FP-241]] |
| 7 | Are 10 farms and 25% enough to hide a farm? | Aniki, with a statistician | M3 for [[FP-197]], M7 for [[FP-244]] |
| 8 | Who reads disease signals, and which diseases must be declared? | Vet, Lawyer | M7, [[FP-246]] |
| 9 | Which second country, and does any law require its data to stay there? | Aniki, Lawyer | M7, [[FP-251]], [[FP-252]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
