---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-006"
---
# FarmPulse - DD-006 Sales, Payments and Profit

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-039 to FR-048, FR-116 and NFR-020, and the totals rule of FR-117, in [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - Farmer Research\|Farmer Research]] · [[FarmPulse - DD-004 Broiler Batches\|DD-004]] · [[FarmPulse - DD-005 Pig Breeding and Litters\|DD-005]] · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] |

## 1. Context and scope

A farmer does not sell a batch in one day. Aniki's father calls buyers: one takes 400 birds, another 150, at prices they negotiate. Some pay cash, some pay after selling the birds again. Some birds are eaten at home ([[FarmPulse - Farmer Research|Farmer Research]], answer 3).

The February documents had one sale with one total and nothing about payment. This design separates three questions that farmers mix when they have only a notebook:

1. Did this batch **earn** money? That is profit.
2. Is the money **in my hands**? That is cash received.
3. **Who** still owes me, and since when? That is money owed.

The same rules serve broilers, pigs and every later activity. Costs that come from feed, treatments and moves are explained in [[FarmPulse - DD-004 Broiler Batches|DD-004]]; this document says how they are added up.

FarmPulse records money. It does not move it: Mobile Money is only a label on a payment here. Subscriptions paid to FarmPulse are in [[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]].

## 2. Goals and non-goals
**Goals**
- Many sales per batch, each with its buyer, quantity, unit and price.
- Payments in parts, with a due date, and accepted after the batch is closed.
- Profit, cash received and money owed are always shown together, so none is mistaken for another.
- The same records give the same figures on the phone and on the server, to the franc.
- No amount is ever overwritten or deleted.

**Non-goals**
- An accounting product: no double entry, no balance sheet, no tax declaration. Figures can be exported to accounting software in M6 ([[FP-240]]).
- Legal invoices. What a legal invoice needs in Cameroon is an open question.
- Collecting payments for the farmer, or reading an operator's or a bank's account. Money moved on behalf of others goes through licensed partners ([[FP-ADR-022 - Licensed partners for money moved on behalf of others|ADR-022]]).

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-039 Sales per buyer | 4.4 |
| FR-040 Buyers and money owed | 4.5 |
| FR-041 Payments, parts, due date, write-off | 4.6, [[FP-ADR-011 - Sales and payments are separate records\|ADR-011]] |
| FR-042 Home use, given away, lost | 4.7 |
| FR-043 Expenses, recurring, photo | 4.8 |
| FR-044 Profit, cash, owed | 4.10 |
| FR-045 Lowest price that covers costs | 4.11 |
| FR-046 Share farm costs between batches | 4.9 |
| FR-047 Receipts, CSV and PDF export | 4.15 |
| FR-048 Reports and search | 4.16 |
| FR-116 Money accounts (M3) | 4.13 |
| FR-117 A family member's own activity (M3) | 4.14; the rights are in [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] |
| NFR-020 Same results on phone and server | 4.2 and the calculation cases in 4.18 |

## 4. Design

### 4.1 Records

```mermaid
erDiagram
  PRODUCTION_CYCLE ||--o{ SALE : "is sold by"
  BUYER |o--o{ SALE : buys
  SALE ||--o{ PAYMENT : "is paid by"
  SALE ||--o{ WRITE_OFF : "may end with"
  SALE ||--o| MOVEMENT : "removes animals"
  PRODUCTION_CYCLE ||--o{ EXPENSE : costs
  FARM ||--o{ EXPENSE : "has farm costs"
  EXPENSE ||--o{ COST_SHARE : "is shared as"
  COST_SHARE }o--|| PRODUCTION_CYCLE : "charged to"
  EXPENSE_PLAN ||--o{ EXPENSE : proposes
  PRODUCTION_CYCLE ||--o{ MONEY_LINE : "adds up"
  FARM ||--|{ MONEY_ACCOUNT : keeps
  MONEY_ACCOUNT ||--o{ PAYMENT : receives
  MONEY_ACCOUNT ||--o{ EXPENSE : pays
  MONEY_ACCOUNT ||--o{ ACCOUNT_TRANSFER : "sends or receives"
  MONEY_ACCOUNT ||--o{ ACCOUNT_CORRECTION : "is corrected by"
```

| Record | Main fields beyond the common ones |
| --- | --- |
| `buyer` | name, phone (optional), note, hidden or not. One farm's buyers are never shown to another farm |
| `sale` | cycle, buyer (optional), event date, product (live animals in M1 and M2), **quantity and unit**, number of animals that leave, **total amount**, how the price was typed (per unit or total), total weight (optional), due date (optional), made before the safe-to-sell date or not |
| `payment` | sale, event date, amount, method (cash, Mobile Money, other), reference (optional), payment group when one payment covers several sales, account |
| `write_off` | sale, event date, amount, reason |
| `expense` | cycle **or** farm, category, amount, event date, note, photo, the treatment or work it comes from, account |
| `expense_plan` | a repeated expense: category, amount, day of the month, start, end |
| `cost_share` | farm expense, cycle, amount |
| `money_line` | cycle or farm, kind, amount, event date, source record, and the line it cancels |
| `money_account` | farm, name, kind (cash box, Mobile Money, bank, other), opening balance and its date, hidden or not |
| `account_transfer`, `account_correction` | from, to, amount, event date; or account, difference, reason |

Purchases of animals and of feed also name the account that paid.

**Money lines** are the single list from which every profit figure is added. Each record above, each feed value and each cost moved with animals writes its line. Lines are only added. The kinds are:

| Kind | Side | Written by |
| --- | --- | --- |
| `purchase` | Cost | Arrival of animals |
| `feed` | Cost | Feed given ([[FarmPulse - DD-004 Broiler Batches#4.11 Feed\|DD-004 §4.11]]) |
| `medicine` | Cost | Treatment |
| `expense` | Cost | Other expenses of the batch |
| `farm_share` | Cost | Cost share |
| `moved_in`, `moved_out` | Cost, + and - | Split, merge, transfer |
| `sale` | Income | Sale |
| `write_off` | Reduces income | Write-off |
| `payment` | Cash only | Payment |

Account transfers and account corrections write **no** money line. They cannot change a profit.

### 4.2 Numbers and rounding

These rules hold in Kotlin and in C#. Most differences between two languages come from here.

- **Money** is a whole number in the smallest unit of the currency, with the currency code. The franc has no smaller unit in use, so 1 means 1 FCFA.
- **Weight** is a whole number of grams. Screens show kilograms.
- No amount, weight or rate is calculated with floating-point numbers.
- **One rounding rule:** to the nearest whole number, and an exact half goes up (12,500.5 becomes 12,501). It is applied to three stored amounts only: the value of a feed record, the cost that moves with animals, and the total of a sale priced by weight or by a part of a unit. After that, only displayed figures are rounded.
- Sums are made with stored whole numbers and never rounded again.
- The **lowest price** is always rounded up, to a whole franc.
- **Shared amounts** always add up to the original: each share is rounded down, then the remaining francs go one by one to the largest remainders. Equal remainders follow the order of the batch identifiers.
- Percentages are shown with 1 decimal, feed conversion with 2, grams per day with 1. A negative figure is rounded like the positive one, then gets its sign.
- Multiplications are made before divisions, with numbers large enough not to overflow (case CC-B25 in [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]]).
- A division by zero shows nothing, or the sentence given in the rule, never 0%.

The web console never calculates. It shows what the API sends.

### 4.3 What happens when a sale is recorded

```mermaid
sequenceDiagram
  actor F as Farmer
  participant P as Phone
  participant S as Server
  F->>P: Buyer, quantity, price, date
  P->>P: Enough live animals on that day and after?
  P->>P: Before the safe-to-sell date of this product?
  P-->>F: Warning if yes. The farmer stops or continues
  F->>P: Paid now? All, a part, or nothing with a due date
  P->>P: Save sale, movement, money lines and payment together
  P-->>F: Profit so far, cash received, money owed, animals left
  P->>S: Later, when there is a network
  S->>S: Check again, number the changes, keep all
```

The sale, the animals that leave and the first payment are saved together or not at all.

### 4.4 Sales

**Quantity, unit and price.** A sale has a quantity, a unit, and a price per unit or a total.

| Activity | Units its pack allows | Arrives |
| --- | --- | --- |
| Broilers, pigs | **Head** (default), or kilogram when the animals are weighed | M1, M2 |
| Later activities | Kilogram, litre, tray, piece, and local measures of the country pack | M5 |

- The farmer types a **price per unit** or a **total**. The total is what counts. When only a total is typed, the price per unit shown is total / quantity, rounded.
- **Live animals sold by the kilogram** need both the weight and the **number of animals**, because the live count must go down. The total is weight x price per kilogram.
- The unit and, for a local measure, its kilograms are copied into the sale. Changing a setting later does not change it.
- A product such as eggs or milk leaves the produce stock and does not change the live count (M5, [[FP-216]], [[FP-218]]).

**Other rules**

- A price of 0 is refused: that is *given away*.
- The number of animals cannot exceed the live count on the sale date or on any later day ([[FarmPulse - DD-004 Broiler Batches#4.4 Live count|DD-004 §4.4]]).
- The weight is optional for a sale by head, and needed for feed conversion.
- **The waiting period is checked for the product sold.** Meat, eggs and milk have separate dates for the same medicine. M1 and M2 sell live animals and use the meat date only. Fish use degree-days instead of days, which is new code in [[FP-219]] ([[FarmPulse - DD-002 Production Engine and Packs#4.11 What a pack cannot do|DD-002 §4.11]]).
- A sale without a buyer name is allowed when it is fully paid. A sale with money owed needs a buyer.
- The buyer's last price is shown as a help. It is never filled in by itself.
- Selling a single sow is the same record with a quantity of 1.

### 4.5 Buyers and money owed

- A buyer needs only a name. The phone number helps to call or send a receipt.
- The screen *Who owes me* lists buyers by amount, with the oldest unpaid sale and its age in days.
- Two records for the same person can be joined. Their sales are then shown together, and the join can be undone.
- Buyers' names and numbers are personal data of people who do not use the app. They are treated in the [[FarmPulse - Data Protection Impact Assessment|DPIA]].

### 4.6 Payments and write-off

```text
rest = total of the sale - payments - written off
```

| State | Condition |
| --- | --- |
| **Unpaid** | No payment, nothing written off |
| **Partly paid** | Some payment or write-off, and the rest is above 0 |
| **Paid** | The rest is 0 and nothing is written off |
| **Written off** | The rest is 0 and a part, or all, was written off |

*Overdue* is not a state. It is a mark on an unpaid or partly paid sale whose due date has passed.

- States are calculated, never typed.
- A payment above the rest is refused at entry. The app proposes to use the difference for another sale of the same buyer.
- **One payment for several sales:** the app divides it, oldest sale first. The farmer can change the division. The parts keep a common group so the receipt shows one payment.
- **Two phones record the same payment.** Both are kept and both count, the sale is marked *to check* and shows "paid 220,000 too much". Money owed is shown as 0, not negative. Undoing one of them solves it.
- **Write-off** asks for an amount and a reason. It lowers profit, not sales.
- **The buyer pays after all.** The payment is recorded normally. The app cancels the same amount of the write-off with a reversing line, so profit goes back up.
- Payments and write-offs are accepted on closed batches.

### 4.7 Animals that leave without income

| Exit | Meaning | Effect |
| --- | --- | --- |
| Home use | Eaten by the family | No income. Warning before the safe-to-sell date |
| Given away | Gift, payment in kind | No income. Same warning, because these animals may be eaten too |
| Lost | Stolen, escaped, disappeared | No income |

None of them is a death or a sale. Their cost stays in the batch and is carried by the others. The summary shows how many left in each way.

### 4.8 Expenses

- An expense belongs to **one batch** or to **the farm**. The first categories come from the February list: veterinary, medicine, labour, transport, energy and water, maintenance, other. A farm can add some.
- Feed is not typed as an expense. It is a purchase that enters the stock, and becomes a cost when it is given.
- A medicine cost typed on a treatment writes the expense itself. It must not be typed twice.
- A photo of the receipt is optional and travels separately ([[FP-164]]).
- **Repeated expenses.** A plan proposes the expense on its date. It counts only when the farmer confirms it, because the amount may have changed. Each proposal has a key made of the plan and the month, so two phones that confirm the same salary create one expense, not two.

### 4.9 Sharing farm costs between batches

Optional. A farm expense can stay with the farm or be divided between batches.

| Method | Use | Formula |
| --- | --- | --- |
| **Animal-days** (default when all batches have the same species) | Salary, rent, energy | amount x animal-days of the batch / animal-days of all chosen batches |
| **Percentages** typed by the farmer | Farms with chickens and pigs, where counting heads means nothing | amount x percentage |

- Animal-days = the sum of the live count at the end of each day, over the period the expense covers.
- The farmer chooses the batches. Closed batches that were active during the period are proposed too.
- A share on a closed batch changes its profit. The batch shows "changed since closing" and the difference.
- Profit is shown **before and after** farm costs, because the share is a convention, not a fact.

### 4.10 Profit, cash and money owed

| Figure | Formula |
| --- | --- |
| Cost of the batch | purchase + feed given + medicine + other expenses + share of farm costs + cost moved in - cost moved out |
| Sales | sum of sale totals |
| **Profit** | sales - cost - written off |
| Margin | profit / sales. Not shown without sales |
| **Cash received** | sum of payments |
| **Money owed** | sales - payments - written off |

- The three bold figures always appear together.
- While a batch is active, the title is *Profit so far*, with the number of animals left. At the start it is negative for every batch, and the screen says that this is normal.
- **Farm profit over a period** = sales - feed given - other costs of batches - farm expenses not shared - written off - feed lost, all by event date. Feed still in the store is shown beside it with its value. It is not a cost yet.
- Cost per animal placed = cost / (placed + moved in - moved out). It is used to compare batches.
- Single animals, litters and pig batches are added in the same way ([[FarmPulse - DD-005 Pig Breeding and Litters|DD-005]]).

### 4.11 Lowest price that covers costs

```text
lowest price = (costs so far - sales so far + written off) / animals left, rounded up
```

- It is a price **per animal**. When the farmer sells by the kilogram, the app also shows it divided by the last average weight, as an estimate.
- It is 0, with the text "costs are already covered", when the result would be 0 or less.
- It is not shown when no animal is left.
- The screen always says: **"This does not include feed and other costs still to come."**
- Money owed counts as sold. If the farmer doubts a buyer, writing off the debt raises the lowest price.
- It is a limit for negotiating, not a recommended price.

### 4.12 Corrections

Money is append-only. A mistake is never edited:

1. The wrong record is voided. Reversing lines with the same amounts and the same event date cancel its lines.
2. A new record takes its place and names it.
3. **Payments follow the corrected sale.** They are not typed again.
4. If the corrected total is lower than what was paid, the sale shows "paid too much" and the farmer decides.

- Undoing a sale that has payments is refused until the payments are undone or moved to another sale.
- A price agreed again after the sale, for example because birds died in transport, is a correction of the sale. A debt that will never be paid is a write-off. The app asks which one it is.
- Who corrected, when and why stays in the history, and the change is in the audit log (NFR-013).

### 4.13 Money accounts (M3)

A farm can follow several places where its money is: a cash box, an MTN Mobile Money account, an Orange Money account, a bank account. Story [[FP-254]].

```text
balance = opening balance
        + payments received + transfers in
        - expenses and purchases paid - transfers out
        + or - corrections after a count
        (records dated on or after the opening date, voided records ignored)
```

- The balance is calculated, never typed. Nothing is read from the operator or the bank, and the screen says so: "calculated from your records".
- **The opening balance** has a date. Records dated before it do not change the balance, because the money counted that day already includes them.
- **A transfer** between two accounts is neither income nor cost. It never changes a profit. A fee taken by the operator is a separate expense.
- **A count that differs** creates a correction with a reason. The amount changes the balance only. The farm report lists it as *unexplained*. If the farmer remembers the missing expense, they record that expense instead.
- A balance can become negative. The app then says that a record is probably missing. It does not refuse.
- Write-offs, feed given and cost shares never touch an account: no money changes hands.
- **Before M3** the account is not asked. Each farm has one default account, and every older record belongs to it. The farmer can then give it an opening balance and a name, and add other accounts.
- Balances are money. Who may see them follows [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]].

### 4.14 A family member's own activity (M3)

Inside a family farm, one person can own an activity, for example a spouse's pig batch, with **money that only they see** (FR-117, [[FP-255]]). The rights are in [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]]. For figures, the rules are:

- Counts, health records and feed in kilograms stay visible to the farm. Amounts do not.
- **Farm totals shown to anyone else leave the private activity out, and say so:** "Without 1 private activity". A total that silently misses something would be a false total.
- The owner of the activity sees it in full, and its figures are also left out of the farm totals of other people's exports and reports.
- A share of a farm cost charged to the private activity is visible on both sides, because both must agree on it.
- Feed taken from the common store is valued for the private activity. The others see that the store went down, in kilograms.

### 4.15 Receipts and exports

- **Receipt:** made on the phone without internet, as a PDF or an image to share. It shows the farm, buyer, date, quantity and unit, price, total, paid, rest and due date. Its reference is a short code made from the identifier of the sale, because two offline phones cannot share one running number.
- It carries the words "Receipt, not a tax invoice".
- **Export:** CSV and PDF, for one batch or a period: sales, payments, money owed, expenses, feed, movements, treatments. Corrected records are included with their state. The CSV uses the separator and number format of the country pack so that a spreadsheet opens it correctly.
- Exports follow the rights of the person: without the right to see money, no amount is in the file.

### 4.16 Reports and search

- **Farm report** for a period: sales, costs by category, profit, cash received, money owed, animals in and out, feed bought, given and left.
- **Batch report:** the closing summary of [[FarmPulse - DD-004 Broiler Batches#4.15 Closing, reopening and comparing|DD-004 §4.15]].
- **Search** by buyer, batch, category, date, amount and note, on the phone.
- Reports use event dates. A record entered late changes an old report, and the report shows the date of its last change.

### 4.17 Edge cases

| Case | Behaviour |
| --- | --- |
| Buyer takes birds, pays after selling them | Sale today with a due date, payment later. The farmer is reminded on the due date |
| Payment before the birds are taken | Not supported in the first version: a payment needs a sale. Open question 1 |
| Buyer brings birds back | The sale is corrected to the quantity kept. The birds return to the live count |
| Exchange of animals for feed or work | A sale with the agreed value and a payment "other", plus the expense |
| A batch sold at a loss | Profit is negative and shown in words as well as in colour |
| Everything died | Profit = - cost. Margin and lowest price are not shown |
| The same expense typed twice | The app shows similar expenses of the same day and amount before saving. It does not refuse |
| A worker records a sale without seeing money | Quantity and buyer only. The sale has no price, is marked *price missing*, and waits for the Owner. Open question 9 |
| Split after sales | Birds sold and birds moved carry the same cost ([[FarmPulse - DD-004 Broiler Batches#4.9 Split, merge and move\|DD-004 §4.9]]). Sales stay with the batch that made them. The two profits add up to the profit without the split |
| A backdated payment older than the opening balance | It counts as cash received for the batch. It does not change the account |
| Currency of another country | One currency per farm, from the country pack. No conversion before M7 |

### 4.18 Calculation cases

Results produced by a script on 2027-01-01. **All prices are illustrative, not market prices.** Broiler cases are in [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]], pig cases in [[FarmPulse - DD-005 Pig Breeding and Litters#4.13 Calculation cases|DD-005 §4.13]].

**CC-M01 Worked example.** 1,000 chicks for 600,000. Feed given 3,400 kg at 320 = 1,088,000. Medicine 45,000. Other 120,000. 30 die, 10 eaten at home. Prices per head.

| Step | Cost | Sales | Profit so far | Cash received | Money owed | Animals left | Lowest price |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Before any sale | 1,853,000 | 0 | -1,853,000 | 0 | 0 | 960 | 1,931 |
| Sale A: 400 at 2,500, paid | 1,853,000 | 1,000,000 | -853,000 | 1,000,000 | 0 | 560 | 1,524 |
| Sale B: 150 at 2,800, 200,000 paid | 1,853,000 | 1,420,000 | -433,000 | 1,200,000 | 220,000 | 410 | **1,057** |
| Sale C: 410 at 2,300, paid | 1,853,000 | **2,363,000** | **510,000** | **2,143,000** | **220,000** | 0 | not shown |

Margin 21.6%. Death rate 3.0%.

| Case | Given | Expected |
| --- | --- | --- |
| CC-M02 Credit paid after closing | CC-M01, batch closed, then buyer B pays 220,000 | Profit stays **510,000**. Cash 2,363,000. Owed 0. Sale B: paid. The batch stays closed |
| CC-M03 Write-off | CC-M01, buyer B pays 100,000, then 120,000 is written off | Profit 390,000, margin 16.5%, cash 2,243,000, owed 0. Sale B: written off |
| CC-M04 Paid after a write-off | CC-M03, then buyer B pays 50,000 | Written off 70,000, profit 440,000, margin 18.6%, cash 2,293,000, owed 0 |
| CC-M05 Total price | 7 birds for 20,000 | Price per bird shown 2,857. Sales rise by 20,000 |
| CC-M06 Corrected sale | After sale B in CC-M01, its quantity is corrected from 150 to 145 at 2,800 | Sale B 406,000, 200,000 paid, 206,000 owed. 415 left. Lowest price 1,078 |
| CC-M07 Costs covered | Cost 1,853,000, sales 1,900,000, 100 left | Lowest price 0, "costs are already covered" |
| CC-M08 Write-off and lowest price | After sale B in CC-M01, 120,000 of it is written off | Lowest price 1,349 |
| CC-M09 One payment, three sales | Buyer owes 150,000, 220,000 and 300,000, oldest first. Pays 500,000 | 150,000, 220,000 and 130,000. Owed 170,000 on the last sale |
| CC-M10 Payment recorded twice | CC-M01, two phones record the same 220,000 from buyer B | Cash 2,583,000, owed 0, "paid 220,000 too much", sale *to check*. After undoing one: cash 2,363,000 |
| CC-M11 Overdue | Sale B, due date 10/04 | On 10/04: partly paid. On 11/04: partly paid and overdue |
| CC-M12 Feed not yet given | 4,000 kg bought for 1,280,000, 3,400 kg given | Feed cost of the batch 1,088,000. 600 kg worth 192,000 in the store |
| CC-M13 Batch lost | 1,000 chicks for 600,000, feed given 96,000, medicine 20,000, all die | Profit -716,000. Margin and lowest price not shown. The batch can be closed |
| CC-M14 Farm cost by animal-days | 60,000 for 30 days. Batch A: 1,000 birds for 30 days. Batch B: 500 birds for 12 days | 30,000 and 6,000 animal-days. A 50,000, B 10,000 |
| CC-M15 Farm cost with deaths | 60,000 for 30 days. Batch A: 1,000 birds, 10 die on day 11. Batch B: 200 birds | A: 10 x 1,000 + 20 x 990 = 29,800. B: 6,000. A 49,944, B 10,056 |
| CC-M16 Three equal shares | 100,000 between three batches with equal animal-days | 33,334, 33,333, 33,333 in the order of identifiers |
| CC-M17 Farm cost after closing | CC-M01 closed, then a share of 50,000 arrives | Profit 460,000, margin 19.5%, "changed since closing: -50,000" |
| CC-M18 Same records, any order | The records of CC-M01 entered in random order | Identical figures |
| CC-M19 Sold by weight | 6 pigs weigh 570 kg together, 1,300 per kg | Total 741,000. 6 animals leave. Shown as 123,500 per head |
| CC-M20 Weight and an exact half | 1 pig of 95.25 kg at 1,250 per kg | 119,062.5 becomes 119,063 |
| CC-M21 Two accounts and a transfer (M3) | On 01/04: cash box 50,000, MTN account 0. Then cash sale paid 1,000,000, Mobile Money payment 200,000, medicine 45,000 and feed 320,000 paid in cash, 600,000 moved from the cash box to MTN | Cash box **85,000**, MTN **800,000**, together 885,000. The transfer changes no profit |
| CC-M22 Counting the cash box (M3) | CC-M21, the farmer counts 80,000 in the cash box | Correction -5,000 with a reason. Balance 80,000. Profit unchanged |
| CC-M23 Payment before the opening date (M3) | CC-M21, a cash payment of 30,000 dated 28/03 is entered | Cash received of its batch +30,000. Cash box still 85,000 |
| CC-M24 Split after sales | CC-M01 after sale B. 205 of the 410 birds move to a new batch with 391,613 of cost (CC-B15). Each batch then sells its 205 birds at 2,300 | Before the last sales: lowest price 202 in the first batch, 1,911 in the new one. At the end: profit 430,113 + 79,887 = **510,000**, as without the split |

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| Profit read as cash | The farmer spends money they do not have | Pilot interviews | The three figures always together, in plain words |
| The lowest price is taken as a good price | Birds sold with no profit | Pilot interviews | Name and sentence of 4.11 |
| An expense is forgotten | Profit too high | Batch without feed, medicine or transport | The closing screen lists the empty categories and asks |
| Payment recorded twice | Cash too high | Payments above the total | *To check*, one tap to undo |
| A calculated balance is believed instead of the operator's | The farmer plans with money that is not there | Corrections after counts | "Calculated from your records", and a proposal to count from time to time |
| A buyer's debt disappears | The farmer loses money | Payments and sales counted again at sync | Append-only lines, history, no deletion |
| Phone and server disagree by one franc | Loss of trust | Comparison at sync | Shared cases, one rounding rule |
| Money reaches a worker's phone | Private figures exposed | Access tests | Filtered on the server before sending ([[FP-ADR-018 - Roles per organization, with money hidden from workers\|ADR-018]]) |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Sales and payments | Separate records · paid or unpaid mark on the sale · one customer account only | Separate ([[FP-ADR-011 - Sales and payments are separate records\|ADR-011]]) |
| Money lines | One list of signed lines, reversing entries · double-entry accounting · totals on the batch | One list. Double entry needs accounts that a farmer does not use, and FarmPulse is not an accounting product. Totals cannot be proven or merged |
| When money owed counts as profit | At the sale · at the payment | At the sale, with the amount owed beside it. Otherwise a good batch sold on credit looks like a loss |
| Written-off money | Lowers profit, sales unchanged · lowers sales | Lowers profit. The farmer sees what was sold and what was lost by not being paid |
| Sharing farm costs | Animal-days or typed percentages · equal parts · always by sales | Animal-days follow size and time. Percentages cover mixed farms. Sharing by sales would punish the batch that sold well |
| Repeated expenses | Proposed, then confirmed · created automatically, as in February | Proposed. Automatic creation on two offline phones doubles the salary, and amounts change |
| Account balance | Calculated from records, corrected by a count · typed by the farmer · read from the operator | Calculated, like the live count. A typed balance cannot be explained or merged. Reading it would need agreements with each operator and the farmer's permission |
| Number of a receipt | Code from the sale's identifier · running number | Code. A running number needs a network |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Money is hidden from Workers by default and never sent to their phones. Corrections, write-offs, transfers and exports are logged |
| Privacy | Names and phone numbers of buyers stay inside the organization, are included in exports and deletion, and never appear in logs. Account numbers are not asked |
| Reliability | Everything here works without internet. Payments on closed batches too |
| Observability | Counts only: sales to check, payments above totals, differences between phone and server, never amounts linked to a farm |
| Cost | Receipts and exports are made on the phone. The server makes PDF files only for the web console |
| Accessibility and localization | Amounts as `1 250 FCFA`, dates DD/MM/YYYY, words as well as colours for profit, loss and overdue |

## 8. Testing and rollout

- The cases of 4.18 run in Kotlin and C# in every build ([[FP-115]]).
- **Sum test:** for random batches, splits and merges, the total of all batches equals the total of all records.
- **Cancel test:** voiding every record of a batch brings every figure back to zero.
- The first closed batch of the pilot is compared with the farmer's own notebook ([[FP-169]]).
- Order of delivery: sale ([[FP-154]]), exits without income ([[FP-155]]), payments ([[FP-156]]), profit ([[FP-157]]), lowest price ([[FP-158]]), receipts ([[FP-159]]), reports ([[FP-160]]). Accounts ([[FP-254]]) and the private activity ([[FP-255]]) follow in M3.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Do some buyers pay before taking the birds? | Farmer | M1 |
| 2 | Do some buyers never pay, and what does he do then? | Farmer | M1 |
| 3 | Is the gap between 1,500 and 4,000 for one bird due to size, or only to negotiation? | Farmer | M1 |
| 4 | Does he ever sell birds or pigs by the kilogram, and are they then weighed one by one or together? | Farmer | M1, M2 |
| 5 | Does he earn money from something else in the batch, such as manure or empty bags? Should it count in the profit of the batch? | Farmer | M1 |
| 6 | Does he buy chicks or feed on credit? Then he also has money he owes | Farmer | M1 |
| 7 | Should a receipt tell the buyer that the birds were sold before the safe-to-sell date? | Aniki, Vet | M1 |
| 8 | What must a receipt or an invoice contain by law in Cameroon, and from which size of farm? | Lawyer | M3 |
| 9 | Should a worker be able to record a sale without a price, or no sale at all? | Aniki, Farmer | M3 |
| 10 | Should the farm's Owner see that a private activity exists, and its counts, as assumed in 4.14? | Aniki, Farmer | M3 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
