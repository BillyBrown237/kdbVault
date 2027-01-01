---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-004"
---
# FarmPulse - DD-004 Broiler Batches

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-016 to FR-030 and FR-032 to FR-037 in [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - Farmer Research\|Farmer Research]] · [[FarmPulse - DD-002 Production Engine and Packs\|DD-002]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]] · [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008]] |

## 1. Context and scope

This is the first thing a farmer uses: a batch of chicks from arrival to the last bird. The rules come from Aniki's father, a broiler farmer ([[FarmPulse - Farmer Research|Farmer Research]]), and replace the February 2026 rules where they differ:

| Subject | February 2026 | This design |
| --- | --- | --- |
| Birds still alive | A number stored and edited | Calculated from movements |
| Sick birds | Split into a new batch | Isolation group inside the batch |
| Death rate | Sold birds counted as dead | Deaths only |
| Split | New batch starts at zero cost | Cost follows the birds |
| Death alert | More than 2 or 2.5 times the average | Limit reached on several days in a row |
| Waiting period after medicine | Missing | Set per medicine |
| Closing | Needs a sale | Allowed when no live bird remains |

Included: counts, deaths, isolation, backdating, corrections, split and merge, weights, feed, health plan, treatments, waiting period, death alert, closing. Sales, payments and profit are in [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]. Screens are in [[FarmPulse - DD-008 Mobile App and User Experience|DD-008]].

## 2. Goals and non-goals
**Goals**
- The live count is right on every day of the batch, even when records arrive late or from two phones.
- A normal day is recorded in two minutes, without internet.
- A missed day can be filled in later, and the app never mistakes it for a day without deaths.
- Deaths that keep coming are noticed without a false alarm in every healthy batch.
- Nobody sells a treated bird too early **without knowing it**.

**Non-goals**
- Following each broiler one by one.
- Diagnosing a disease, or proposing a medicine or a dose.
- Medicine stock. In M1 a medicine is a cost; its stock comes in M3 ([[FP-202]]).

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-016 Start a batch | 4.3 |
| FR-017 Live count from movements | 4.4, [[FP-ADR-010 - Animal counts come from movements\|ADR-010]] |
| FR-018 Isolation group | 4.6, [[FP-ADR-009 - Isolation group instead of a split for sick animals\|ADR-009]] |
| FR-019 Record deaths, FR-022 missed day | 4.5 |
| FR-020 Split and merge with costs | 4.9, [[FP-ADR-012 - Costs follow the animals on split, merge and transfer\|ADR-012]] |
| FR-021 Backdated records | 4.7, [[FP-ADR-016 - Two dates on every record\|ADR-016]] |
| FR-023 Correct or undo | 4.8 |
| FR-024 Weights and growth | 4.10 |
| FR-025, FR-026 Close, summarize, reopen, compare | 4.15 |
| FR-027 to FR-030 Feed | 4.11, 4.10 |
| FR-032, FR-033 Plan and reminders | 4.12, [[FP-ADR-014 - Reminders are scheduled on the phone\|ADR-014]] |
| FR-034, FR-035, FR-037 Treatments, waiting period, medicine list | 4.12, 4.13, [[FP-ADR-015 - Waiting period set per medicine and applied to the whole batch\|ADR-015]] |
| FR-036 Death alert | 4.14, [[FP-ADR-013 - Death alert after consecutive days over a limit\|ADR-013]] |

## 4. Design

### 4.1 The life of a batch

```mermaid
stateDiagram-v2
  [*] --> Active : chicks arrive
  Active --> Active : deaths, feed, treatments, sales, split, merge
  Active --> Closed : no live bird remains and the farmer closes
  Closed --> Active : reopened, with a reason
  Closed --> Closed : payments still accepted
```

There are two states only. A planned batch is a production plan (M3, [[FP-203]]), not a batch. A batch emptied by a merge is closed with the reason *merged*.

### 4.2 Records used

The tables are those of [[FarmPulse - DD-002 Production Engine and Packs#4.2 The one model|DD-002 §4.2]]. For a broiler batch:

| Record | Main fields beyond the common ones |
| --- | --- |
| Batch (`production_cycle`) | name, unit, pack version, arrival date, hatchery or seller, strain, death limit if set for this batch, status, closed on, closing reason |
| Group (`cycle_group`) | `main` or `isolation`, name, opened on, closed on |
| Movement | kind, quantity, from group, to group, cause, reason, sale or transfer it belongs to, whether it was made before the safe-to-sell date |
| Daily check | batch, day, answer "no deaths" |
| Feed given | batch, group (optional), feed type, kilograms, bags and kilograms per bag as typed |
| Stock movement (feed) | feed type, kilograms in or out, purchase price, reason |
| Weighing | number weighed, total weight or each weight |
| Medicine | name, active ingredient, waiting days per species and product, **source** of that number, by whom |
| Plan item | name, day of age, product, repeat, source |
| Treatment and its doses | medicine or vaccine, target (batch or one group), first and last day, dose note as text, **waiting days used**, cost |
| Transfer | from batch, to batch, quantity, average weight if known, cost that moved |

### 4.3 Start a batch

- Needed: arrival date, number of chicks received, total price paid (0 is allowed). Everything else is optional and can be added later.
- The default name is the species and the arrival date. The farmer can change it.
- **Number received** is what the farmer counted at arrival. Chicks found dead in the boxes are recorded as deaths on the arrival day, so the price paid still belongs to the batch.
- Chicks that arrive later for the same batch are a second arrival with its own price. The age is counted from the first arrival.
- **Age and plan dates:** date of plan day *n* = arrival date + (*n* - arrival day number). The arrival day number is 1 by default, so "day 14" is 13 days after arrival. Some vaccine cards may count from 0, so it is a setting and an open question.
- When the batch starts, the app shows the death limit for this number of birds and lets the farmer change it.

### 4.4 Live count

```text
live count on day d = placed + moved in
                    - deaths - sold - home use - given away - lost - moved out
                    + or - recount corrections
                    (event date on or before d, voided records ignored)
```

- The same sum is made for each group. Isolated birds are alive and included, and are shown apart: "980 live, 12 isolated".
- All movements of a day are added together. The count is checked at the **end of each day**.
- **Check at entry.** A new record is refused when it would make the count of the batch, or of one group, negative on any day from its event date until today. The message names the day and the number missing.
- **Check after sync.** Two phones can each be right alone and impossible together. Both records are kept, the batch is marked *to check*, and the app shows the day and the difference. A person decides ([[FarmPulse - DD-003 Offline Sync|DD-003]]).
- **Recount.** The farmer counts the birds, types what they saw and a reason. The app records the difference. It first asks whether the missing birds died, were eaten, sold or lost, because a recount hides the cause. A recount changes neither the costs nor the death rate.

```text
death rate = deaths / (placed + moved in - moved out)
```

When a batch was emptied by a merge or a move, nearly all its animals are in *moved out* and the formula gives a meaningless result (20 deaths, 1,000 placed, 980 moved out: 100%). In that case the app shows the number of deaths and no rate.

### 4.5 Deaths, "no deaths" and missed days

Each day of a live batch is in one of three states:

| State | When | Effect |
| --- | --- | --- |
| Deaths recorded | At least one death record for the day | Sum of the records, in all groups |
| No deaths | Someone tapped "no deaths" | 0 |
| **Missed day** | Neither. Feed recorded on that day does not answer the question about deaths | Not 0: unknown |

- The daily entry has the number of deaths in front, with 0 as a real answer. Saving 0 writes a "no deaths" check.
- At the next opening the app asks for each missed day, oldest first: **"5 March: no deaths, or not recorded?"** The farmer answers "no deaths", types a number, or "I don't know", which keeps the day as missed and stops the question.
- Today is not a missed day before it ends.
- Two people recording deaths for the same day add up, because each record has its own identifier. The screen shows both lines, so a double entry is easy to see and undo.
- "No deaths" from one person and 2 deaths from another: the deaths count.
- Cause is optional. The list comes from the pack.

### 4.6 Isolation

```mermaid
flowchart LR
  M["Main group"] -- "isolate 20" --> I["Isolation group"]
  I -- "return 12" --> M
  I -- "3 die" --> D["Deaths of the batch"]
  I -- "can also be sold or eaten, with a warning" --> X["Exit"]
```

- Isolation never creates a batch. All costs stay with the batch, including medicine given only to the isolated birds.
- One isolation group is enough for most farms. A second one can be opened when birds are sick for another reason, because their treatments differ.
- Deaths in isolation count in the batch's deaths and in the death alert.
- When the last bird leaves, the group is closed. It can be opened again.
- A batch can be closed only when its isolation groups are empty.

### 4.7 Records for an earlier day

- Every entry screen has a date, set to today. The farmer can choose any day from the arrival date until today. A future date, or a date before the arrival, is refused.
- "Today" is the day in the farm's time zone.
- Everything is calculated from the **event date**. Adding a record for last week gives exactly the same figures as if it had been typed last week. **Results never depend on the order of typing.** This is also what lets two phones agree.
- A backdated record can change: the count of the days after it, the death alert, feed values, the cost that moved in a split, and the safe-to-sell date.
- The history shows both dates when they differ: "3 deaths on 10/04, entered on 14/04".
- A day with a backdated record is no longer a missed day.

### 4.8 Corrections

- **Correct:** the old record is voided and a new one is added that names it. **Undo:** the old record is voided only. Voiding asks for an optional reason.
- A voided record stays visible in the history, crossed out, with who, when and why.
- The checks of 4.4 apply to the result: an arrival cannot be undone when birds were sold from it.
- A sale with payments keeps its payments when it is corrected ([[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]).
- **Two people correct the same record offline.** Counting both new records would double it. Only the correction the server received first counts. The second is kept, shown *to check*, and can be chosen instead.
- Undoing the same record twice has the effect of undoing it once.

### 4.9 Split, merge and move

```mermaid
sequenceDiagram
  actor F as Farmer
  participant A as Phone
  participant B as Batch A
  participant N as Batch B
  F->>A: Move 196 birds from A to B, date, average weight (optional)
  A->>A: Is the count of A enough on that day and after?
  A->>B: Move out 196
  A->>N: Move in 196 (B is new, or an open batch of the same species)
  A->>N: Share of the cost of A
  A->>N: Waiting period of A, if one is running
  A-->>F: A: 784 live. B: 196 live
```

```text
cost that moves = animals moved / (live before the move + already sold, eaten at home or given away)
                  x costs still in the batch
```

Every bird raised carries the same cost, also those already sold. Deaths and losses are spread over the birds that were raised.

- *Costs still in the batch* = purchase, feed given, medicine, other expenses, shared farm costs and cost moved in, dated on or before the day of the move, less the cost already moved out.
- *Live before the move* = live count at the end of that day plus the animals of this move and of the later moves of that day. Deaths of the same day are therefore counted before the move.
- *Already sold, eaten at home or given away* = the exits of this kind dated on or before the day of the move. A bird sold that day is counted there instead of among the live birds, so the result is the same whether the sale or the move came first.
- Sales stay with the batch that made them. After a split, the lowest price of each batch therefore covers its own costs and sales only (case CC-M24 in [[FarmPulse - DD-006 Sales, Payments and Profit#4.18 Calculation cases|DD-006 §4.18]]).
- Several moves on one day are taken in the order of their identifiers.
- The share is rounded to whole francs and the rest stays in the first batch, so nothing is lost.
- A backdated cost changes the share, because results do not depend on the order of typing.
- On a phone that may not see money, the move shows no cost. The server calculates it.

**What follows the birds**

| | Split or move | Merge |
| --- | --- | --- |
| Cost | Share | All of it, except the share of birds already sold, eaten at home or given away, which stays in the closed batch with their sales |
| Arrival date and age | Copied | The older batch's date is used for the plan, and the app shows both |
| Waiting period | Copied | The latest date of the two applies to all |
| Death limit | Proposed again for the new size | Proposed again |
| History of deaths, feed, treatments | Stays with the first batch, linked from the new one | Stays with the closed batch, linked |
| Weight | The typed average weight, for growth and feed conversion | Same |

- Merge needs the same species and two active batches. The emptied batch is closed as *merged*.
- Two phones that split the same batch offline: both moves are kept. If there are not enough birds, the batch is marked *to check*.

**Why not the live birds only?** That was the first proposal. After selling 550 birds of the worked example, moving 205 of the 410 left would have taken 926,500, half of all costs: 4,520 for each bird moved, and 1,211 for each of the 765 others. With the rule above, every bird carries 1,910. The reasons are in [[FP-ADR-012 - Costs follow the animals on split, merge and transfer|ADR-012]].

### 4.10 Weights, growth and feed conversion

- **Sample weighing:** number of birds and total weight, or each weight. Average = total / number.
- **Average daily gain** = (average end weight - average start weight) / days between the two.
- **Feed conversion (FCR)** = feed given in kg / weight gained in kg.
- **Weight gained** = live weight of birds sold or eaten at home, plus weight moved out, less weight at arrival, less weight moved in.
- The weight at arrival covers all birds placed, including those that died later.
- Every sale and home use can have an average weight. If the farmer has none, the app proposes the last weighing **with its date**; the farmer accepts it or leaves it empty. An accepted value is marked as an estimate.
- If one sale, home use, arrival or move has no weight, the app shows **"not enough weights"** instead of a number.
- While the batch is growing, *feed conversion so far* uses the last weighing: feed given until that day / (live birds x average weight, plus weight already out, less weight in). It is labelled "so far".
- No growth curve is shown as "normal" before a source is chosen (open question 11).

### 4.11 Feed

**Purchase.** Feed type, bags and kilograms per bag, or kilograms, total price, seller. The feed goes to the **farm's** stock, not to a batch. The kilograms per bag come from a setting, are shown at entry, and are copied into the record.

**Given.** Batch, feed type, kilograms or bags. It leaves the farm's stock and becomes a cost of the batch.

**Value of feed given** = kilograms x average cost per kg of that feed type in the farm's stock on the event date.

```text
average cost = value of the stock / kilograms in stock
a purchase   adds its kilograms and its price
feed given   removes its kilograms and the same share of the value
on one day   purchases are counted before feed given
```

- The value is rounded to whole francs and stored with the record by the server. A phone that may see money shows the same calculation until then. Other phones show kilograms only.
- When a purchase is added or corrected for an earlier date, the values after it are calculated again. The old value stays in history.
- **More feed given than in stock.** Daily work is never blocked. The record is saved, the missing kilograms are valued at the last known average, and the app says "a purchase is missing". When the purchase is entered with its real date, the values become exact. With no purchase at all, the value is 0 and the cost is marked incomplete.
- **Lost, spoiled or recounted feed** leaves the stock at the average cost and becomes a farm expense, not a cost of a batch.

**Feed left, in days** = kilograms in stock / average kilograms given per day, rounded down. The average uses the last 7 days and divides by the days that have a feed record. The warning appears below the limit in the settings (7 days, from the February document).

### 4.12 Vaccine plan, treatments and medicines

- A batch starts with a copy of the plan: the one in the pack once a vet has approved it, or the farmer's own. Items can be added, moved, skipped with a reason, or removed.
- The phone reminds the farmer in the morning, from 08:00, the day before and on the day, and shows the item as overdue after 24 hours (February times, kept as defaults). Reminders are grouped in one message a day, and no exact minute is promised ([[FP-ADR-014 - Reminders are scheduled on the phone|ADR-014]]). Details in [[FarmPulse - DD-008 Mobile App and User Experience|DD-008]].
- **Done** creates a treatment with the real date. A reminder is never marked done by itself.
- A **treatment** targets the whole batch or one isolation group. It has one or more doses, each with its date.
- The dose is a free note, "as written by the vet or on the label". The app never proposes a dose.
- The cost of a medicine is typed on the treatment and becomes one expense of the batch. The app says so, to avoid typing it twice.
- The **medicine list** belongs to the farm. Each medicine has waiting days for a species and a product (meat in M1), with the source of the number: label, vet, or farmer. A list shipped later by FarmPulse follows the same rule: no source, no value.

### 4.13 Waiting period and safe-to-sell date

```text
date of one treatment = last dose + waiting days copied into the treatment
safe-to-sell date     = the latest of these dates, among treatments that concern the birds
```

On the safe-to-sell date itself, selling no longer gives a warning.

- **Which treatments concern which birds**

| Situation | Birds still in isolation | Rest of the batch |
| --- | --- | --- |
| Whole batch treated | Concerned | Concerned |
| Only the isolation group treated | Concerned | **Not** concerned |
| A bird comes back from that group while its date is not reached | | **Concerned from that day**, because the birds can no longer be told apart |
| Birds come back after the date | | Not concerned |

- If a course is not finished, the last dose is the latest dose given **or still planned**. When the farmer stops the course, the last dose given counts.
- **Waiting days not known is not zero.** The app says "waiting period not known: read the label or ask a vet" and treats every sale as made before the safe date, until a number is typed.
- Zero is accepted when the farmer types it, with its source.
- Changing a medicine later does not change past treatments. A wrong value is fixed by correcting the treatment.
- **The warning** appears when recording a sale, home use or birds given away before the date. It names the medicine and the date. The farmer may continue. The record then keeps "before the safe-to-sell date", who confirmed and when.
- If a treatment is entered or synced after a sale that it concerns, the sale is marked "before the safe-to-sell date, noticed later" and the Owner is told.

### 4.14 Death alert

Rule ([[FP-ADR-013 - Death alert after consecutive days over a limit|ADR-013]]): the alert opens when deaths reach the limit on N days in a row. Defaults: 5 deaths, 2 days, for a batch of 1,000.

1. Take the days of the batch in order, without the missed days.
2. A day with deaths at or above the limit adds 1 to the run. Any other day sets the run to 0.
3. When the run reaches N, the alert opens. While the run goes on, the same alert is updated, with at most one notification a day.
4. A day below the limit ends the run and the alert becomes past.
5. An alert is known by its batch, its rule and the first day of its run. Two phones that calculate the same alert therefore show one ([[FarmPulse - DD-003 Offline Sync|DD-003]]).

- Deaths of all groups are added, isolation included.
- **A missed day neither counts nor resets.** The alert message names the missed days inside the run.
- Any new, backdated or voided death recalculates the whole batch. If a run no longer exists, its alert is closed as "records corrected" and stays in the history. A run found in the past and already over is shown in the batch history without a sound.
- The alert says what was seen and proposes calling a vet. It names no disease.
- **Turning it off.** A person can turn the death alert off for themselves, after a confirmation ([[FP-162]]). Deaths, the death rate and the calculation of the run do not change. When the alert is turned on again, a run that is still open is shown at once.
- **One very bad day.** A second limit for a single day exists and is switched off until a farmer or a vet gives a number.
- **Batch size matters.** In the simulation described in ADR-013, 5 deaths a day is right for 1,000 birds, but gives a false alert in 97% of healthy batches of 3,000, and can hardly ever be reached by 200 birds. Until the farmer has answered open question 1, the app asks for the limit when the number of birds is not close to 1,000.

### 4.15 Closing, reopening and comparing

**Close.** Possible when the live count is 0 in every group, even without any sale. If birds remain, the app asks what happened to them. If reminders are pending, it lists them and cancels them after a confirmation. Money owed does not prevent closing.

**Summary.** Dates and days, birds placed, deaths and rate, sold, eaten at home, given away, lost, moved, missed days, costs by type, sales, profit, margin, cash received, money owed, feed conversion, daily gain, treatments. The figures on the closing day are kept as a copy.

**After closing**

| Event | What happens |
| --- | --- |
| A payment or a write-off | Accepted. Cash, money owed and, for a write-off, profit change |
| A record made offline before that phone knew the batch was closed | Accepted, the summary changes, and the Owner sees "changed since closing" with the difference |
| A feed price, or a shared farm cost, recorded late | The cost changes, shown the same way |
| Any other new record | The batch must be reopened |

**Reopen.** Owner or Manager, with a reason. It leaves an entry in the audit log.

**Compare.** Closed batches side by side: days, death rate, feed conversion, cost and profit per bird placed, average sale price. A batch with missed days or missing weights says so beside its figures. Batches made by a split are marked.

### 4.16 Edge cases

| Case | Behaviour |
| --- | --- |
| The phone's date is wrong | The event date is compared with the server's date at sync. A future date is marked *to check* ([[FarmPulse - DD-003 Offline Sync\|DD-003]]) |
| All birds die or are lost | The batch closes with no sale. Profit is minus the cost, margin is not shown |
| Birds taken back from a buyer | The sale is corrected to the quantity really sold |
| Selling more birds than the main group holds, while birds are isolated | The app asks whether isolated birds are part of the sale, and applies their safe-to-sell date |
| Two people return the same birds from isolation | The isolation group becomes negative after sync: *to check* |
| Deaths typed for the wrong batch | Undo in one batch, add in the other. Both histories show it |
| A batch of 0 days: chicks sold on arrival | Allowed. Daily gain is not shown |
| Merge of batches with different ages | Allowed after a warning. Plan dates follow the older batch |
| Feed given to two batches at once | The app divides the kilograms by live count and shows the two lines before saving |
| A treatment in the feed or water | Recorded as a treatment of the whole batch. Medicated feed is open question 12 |

### 4.17 Calculation cases

These cases become shared test data for Kotlin and C# ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp|ADR-021]]). Every result was produced by a script on 2027-01-01. **Prices, weights and waiting days are illustrative. They are not market prices or veterinary advice.** Rounding rules are in [[FarmPulse - DD-006 Sales, Payments and Profit#4.2 Numbers and rounding|DD-006 §4.2]]. Money cases are CC-M01 and following in the same document.

**Counts and rates**

| Case | Given | Expected |
| --- | --- | --- |
| CC-B01 Worked example, counts | 1,000 placed, 30 die, 10 eaten at home, 400 and 150 sold | Live 410. Death rate 3.0%. Not 59.0%, which the February formula would give |
| CC-B02 Backdated death | 1,000 placed on 01/03. Deaths: 4 on 03/03, 2 on 20/03. 400 sold on 12/04. On 14/04 the farmer enters 3 deaths dated 10/04 | Before the entry: 994 on 10/04, 594 on 12/04. After: 994 on 09/04, **991** on 10/04, **591** on 12/04 and 14/04. Death rate 0.9% |
| CC-B03 Impossible backdated death | 100 placed on 01/03. 95 sold on 12/04, 5 eaten on 13/04. Entry of 3 deaths dated 01/04 | Counts would be 97 on 01/04, 2 on 12/04, **-3 on 13/04**. Refused: "3 birds too many from 13/04" |
| CC-B04 Same records from two phones | As CC-B03, but the deaths arrive by sync | Both kept. Count -3, batch marked *to check* from 13/04 |
| CC-B05 Isolation | 1,000 placed on 01/03. 20 isolated on 10/03. 3 die in isolation on 12/03. 12 return on 14/03. Medicine 15,000 for the isolated birds | Live **997**, of which 5 isolated. Deaths of the batch 3. Batch cost rises by 15,000 |
| CC-B06 Death rate after a split | 1,000 placed, 20 deaths, 196 moved out | Before the move 2.0%. After: 20 / 804 = 2.5%. New batch 0.0% |
| CC-B07 Batch emptied by a merge | 1,000 placed, 20 deaths, 980 moved out | No rate shown, "20 deaths" |

**Waiting period** (waiting days typed by the tester)

| Case | Given | Expected |
| --- | --- | --- |
| CC-B08 Return inside the waiting period | Isolation group treated, last dose 12/03, 7 waiting days. 12 birds return on 14/03 | Group safe on 19/03. Sale from the main group on 13/03: no warning. From 14/03 the whole batch is safe on **19/03**: sale on 18/03 warns, sale on 19/03 does not |
| CC-B09 Return after it | Same treatment, birds return on 20/03 | The main group is never restricted |
| CC-B10 Two medicines | Whole batch. First: last dose 10/03, 10 days. Second: last dose 12/03, 3 days | Safe on **20/03**, the latest of 20/03 and 15/03 |
| CC-B11 Unknown waiting days | Last dose 12/03, waiting days empty | No date shown. Every sale warns |
| CC-B12 Split inside it | Whole batch, last dose 01/04, 10 days. 196 birds moved to a new batch on 05/04 | Both batches safe on **11/04** |

**Death alert** (limit 5, 2 days in a row; each list is day 1, day 2, and so on)

| Case | Deaths per day | Expected |
| --- | --- | --- |
| CC-B13a | 5, 6 | Alert on day 2 |
| CC-B13b Run broken by a missed day | 6, missed, 5 | Alert on day 3, run of 2, "day 2 not recorded" |
| CC-B13c | Same, then day 2 is entered as 1 death | The alert closes: "records corrected" |
| CC-B13d | 6, no deaths, 6 | No alert |
| CC-B13e | 6, 4, 6 | No alert |
| CC-B13f Isolation counts | 3 in the main group and 2 in isolation, then 5 | Alert on day 2 |
| CC-B13g One bad day | 12, 2 | No alert while the one-day limit is off |
| CC-B13h Correction | 6, 4, then day 2 corrected to 5 | Alert on day 2 |
| CC-B13i Two runs | 5, 6, 7, 1, 5, 5 | One alert on day 2, still open on day 3, past on day 4. A second alert on day 6 |

**Cost of a move**

| Case | Given | Expected |
| --- | --- | --- |
| CC-B14 Split | 980 live, costs 500,000, 196 moved | **100,000** moves. First batch: 784 live, 400,000 |
| CC-B15 Split after sales | Worked example: 410 live, 550 sold, 10 eaten at home, costs 1,853,000. 205 moved | 205 / 970: **391,613** moves, 1,461,387 stays |
| CC-B16 Merge, none sold | 200 birds with 250,000 join 300 birds with 450,000 | 500 live, 700,000 |
| CC-B17 Rounding | 7 live, costs 100,000, 3 moved | 42,857 moves, 57,143 stays |
| CC-B18 Exact half | 8 live, costs 100,004, 1 moved | 12,500.5 becomes **12,501**, 87,503 stays |
| CC-B19 Backdated cost before a split | CC-B14, then an expense of 49,000 dated before the move is added | 549,000 x 196 / 980 = 109,800 moves, 439,200 stays |
| CC-B34 Second move | CC-B15, then 100 of the 205 birds left are moved | 100 / (205 + 560) x 1,461,387 = 191,031. 1,270,356 stays. Moving 305 birds at once gives the same total: 582,644 |
| CC-B35 Merge of a batch partly sold | 200 live, 100 sold, costs 300,000, all 200 join another batch | 200,000 moves. 100,000 stays in the closed batch with the 100 birds sold |

**Feed**

| Case | Given | Expected |
| --- | --- | --- |
| CC-B20 Average cost | Bought: 1,000 kg for 320,000 on 01/03, 1,500 kg for 510,000 on 10/03. Given: 600 kg on 05/03, 900 kg on 12/03 | 192,000, then 302,211. Left: 1,000 kg worth 335,789 |
| CC-B21 Late purchase | CC-B20, then 500 kg for 150,000 is entered with the date 03/03 | 188,000, then 297,000. Left: 1,500 kg worth 495,000 |
| CC-B22 More given than in stock | Bought 50 kg for 16,000 on 01/03. Given 80 kg on 02/03 | 25,600, marked estimated. Stock -30 kg, "a purchase is missing" |
| CC-B23 The next purchase | CC-B22, then 500 kg for 165,000 on 04/03, 100 kg given on 05/03 | 33,064. Left: 370 kg worth 122,336 |
| CC-B24 No purchase known | Given 50 kg on 02/03. Then a purchase of 500 kg for 160,000 is entered with the date 01/03 | First 0, cost marked incomplete. Then 16,000 |
| CC-B25 Very large farm | Stock 12,000,000 kg worth 3,840,000,000. Given 5,000,000 kg | 1,600,000,000. In grams, the multiplication is larger than a 64-bit whole number can hold: this case must not overflow |
| CC-B26 Days left | 470 kg in stock. 480 kg given in the last 7 days, on 6 recorded days | 80 kg a day, 5 days left, warning |

**Growth and dates**

| Case | Given | Expected |
| --- | --- | --- |
| CC-B27 Worked example, FCR | 1,000 chicks at 0.04 kg, 3,400 kg of feed, 960 sold and 10 eaten at 2.0 kg | Weight gained 1,900 kg. FCR **1.79** |
| CC-B28 Daily gain | 0.04 kg to 2.0 kg in 42 days | 46.7 g a day |
| CC-B29 Sample | 20 birds weigh 31.4 kg together | Average 1.570 kg |
| CC-B30 FCR so far | 980 live at 1.2 kg, 1,000 placed at 0.04 kg, 1,700 kg of feed, no exits but deaths | Weight gained 1,136 kg. 1.50, "so far" |
| CC-B31 FCR with a split | 1,000 placed at 0.04 kg, 196 moved out at 1.0 kg, 784 sold at 2.0 kg, no weight for the 20 deaths, feed 3,700 kg. New batch: 196 sold at 2.0 kg, feed 380 kg | First batch: 3,700 / 1,724 = 2.15. New batch: 380 / 196 = 1.94 |
| CC-B32 Missing weight | CC-B27, one sale without weight | "Not enough weights" |
| CC-B33 Plan date | Arrival 01/03/2027, plan day 14 | 14/03/2027 when arrival is day 1. 15/03/2027 when arrival is day 0 |

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| The farmer forgets several days | Gaps in deaths and feed | Missed days counted on the home screen | The question of 4.5, backdating |
| Two phones record the same deaths twice | Count too low | Two entries for one day shown together | Undo one of them |
| A treatment is on one phone, the sale on another | A treated bird is sold without a warning | Check again at sync | Sale marked "noticed later", Owner told |
| Waiting days typed wrongly | False safety | The source is asked and shown beside the date | Value copied in the treatment, correction possible, medicine list checked by a vet |
| Wrong death limit for the batch size | Constant alerts, or none | Alerts per batch in the pilot | Limit proposed at the start, adjusted during the pilot ([[FP-169]]) |
| Feed purchase never entered | Cost too low | Negative stock | "A purchase is missing" on the batch and in the summary |
| Kotlin and C# give different results | The figure changes after sync | Shared cases in the build, comparison at sync | The build fails before release |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Live count | Sum of movements · stored total edited in place | Sum ([[FP-ADR-010 - Animal counts come from movements\|ADR-010]]) |
| Sick birds | Isolation group · split | Isolation group ([[FP-ADR-009 - Isolation group instead of a split for sick animals\|ADR-009]]) |
| Death alert | Limit on days in a row · multiple of the 7-day average · percentage of the batch | Limit on days in a row ([[FP-ADR-013 - Death alert after consecutive days over a limit\|ADR-013]]) |
| Waiting period after a return | Whole batch · only the treated birds, with a mark | Whole batch ([[FP-ADR-015 - Waiting period set per medicine and applied to the whole batch\|ADR-015]]) |
| Feed cost | Average cost of the farm's stock · price of the oldest bag first · price typed for each batch | Average. One number per feed type, easy to explain, and no need to know which bag was opened |
| More feed given than in stock | Save and warn · refuse, as in February | Save and warn. Refusing would stop the daily record because of a forgotten purchase |
| Late records and stored values | Calculate again from event dates · freeze the value at entry | Calculate again. Two phones must reach the same figures whatever the order of arrival |
| Minimum for closing | No live bird · at least one sale, as in February | No live bird. A batch can be lost entirely and still has to be closed |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | A Worker can record deaths, feed given, isolation and doses. Starting, splitting, closing and correcting other people's records need Owner or Manager ([[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]]) |
| Privacy | Purchase prices, feed values and moved costs are never sent to a phone whose user may not see money |
| Reliability | All of section 4 works without internet. Nothing waits for the server except the final stored feed value, which the phone shows by itself meanwhile |
| Observability | Counts without personal data: batches to check, refused entries by reason, alerts per batch, missed days per batch, differences between phone and server figures |
| Cost | The calculations run on the phone. The server repeats them only when records change |
| Accessibility and localization | Numbers first, one question per screen, French and English. State is never shown by colour alone |

## 8. Testing and rollout

- The calculation cases above run in Kotlin and C# in every build ([[FP-115]]).
- **Order test:** the records of a whole batch are shuffled and entered in random order. The final figures must be identical.
- **Two-phone test:** the simulated phones of [[FP-130]] record the same batch.
- Before building the alert, the isolation and the waiting period, the rules are read to the farmer with examples in [[FP-166]].
- The pilot follows one real batch from start to end ([[FP-169]]). Paper records are kept beside the app for that batch and compared each week.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Is 5 deaths a day the limit for 1,000 birds only? What would it be for 200 or 3,000? | Farmer | M1 |
| 2 | How many deaths in one single day are worrying, even if it happens once? Does it differ in the first week? | Farmer, Vet | M1 |
| 3 | After birds come back from isolation, can the farmer still tell which ones were treated? | Farmer | M1 |
| 4 | How many kilograms is a usual bag of feed? | Farmer | M1 |
| 5 | Is the day of arrival day 1 or day 0 on the vaccine card? | Farmer | M1 |
| 6 | Which vaccine plan may be shipped, and who approves it? | Vet | M1 |
| 7 | Which medicines does he use, and what does each label say about the waiting period? | Farmer, Vet | M1 |
| 8 | After several missed days, does he remember the deaths of each day, or only the total? | Farmer | M1 |
| 9 | Does he ever split a batch after a first sale? If yes, does the rule "birds sold and birds moved cost the same" match how he sees it? | Farmer | M1 |
| 10 | How does he weigh birds, how many, and how often? | Farmer | M1 |
| 11 | Which growth reference could be shown beside his weights, and under which permission? | Vet, Aniki | M7 |
| 12 | Do the feeds he buys contain medicines that need a waiting period? | Vet | M1 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
