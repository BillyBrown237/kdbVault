---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-009"
---
# FarmPulse - DD-009 Plans, Cooperatives and Channels

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-050, 082 to 091, 118, 119, 121 of the [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - DD-001 System Architecture\|DD-001]] · [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]] · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] · [[FarmPulse - DD-010 Large-Farm and Partner Modules\|DD-010]] |

## 1. Context and scope

Three subjects that arrive when other people join the farm:

- **Plans (M3):** what each farm can use, and how it pays
- **Cooperatives (M4):** members, accounts, buying and selling together, support programmes
- **Channels (M0 to M4):** the way each message travels, recording from basic phones and WhatsApp, and what reaches the farmer from outside: prices, offers, advice, answers from an expert

Nothing here has been checked with a cooperative, an operator or an aggregator yet. The design is ready for the discussion, not for the code.

**Elsewhere:** sales and payments ([[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]), grants, agents and roles ([[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]]), jobs and adapters ([[FarmPulse - DD-001 System Architecture|DD-001]]), contracts with companies, credit and insurance ([[FarmPulse - DD-010 Large-Farm and Partner Modules|DD-010]]).

## 2. Goals and non-goals

**Goals**

- A farm pays for what it needs, and never loses its records for lack of money
- A payment counts once, even when messages are lost or repeated
- A cooperative serves its members without seeing more than they accept
- A farmer with a basic phone takes part with the same rules as the others

**Non-goals**

- Holding or moving money that belongs to others ([[FP-ADR-022 - Licensed partners for money moved on behalf of others|ADR-022]])
- Setting prices. Aniki decides them (open question 1)
- Giving a medicine dose or a diagnosis automatically

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-082 Plans, safety never locked, data kept | 4.1, 4.2 |
| FR-083 Mobile Money, voucher, grace period | 4.2, 4.3, 4.4 |
| FR-084 Members and accounts | 4.5, 4.6 |
| FR-085 Group purchases and sales | 4.7 |
| FR-088 Grants | 4.5; model in DD-007 |
| FR-119 Who takes part in a support programme | 4.8 |
| FR-086, FR-087, FR-050 USSD, SMS, WhatsApp | 4.9 |
| FR-089 Marketplace | 4.10 |
| FR-090 Market prices | 4.11 |
| FR-091 Advice and warnings | 4.12 |
| FR-118 Questions to an expert | 4.13 |
| FR-121 Channel of each message | 4.14 |

## 4. Design

### 4.1 Plans and entitlements (M3)

A plan is a list of **entitlements**. An entitlement is a feature that is open or closed, or a limit with a number. Modules ask "may this organization use `stock.medicines`?". No module knows the name of a plan. Changing a plan is a change of settings, not of code.

**First proposal**, from the table of July 2026. Aniki must confirm it (open question 1).

| Capability | Free | Small | Medium | Large | Enterprise |
| --- | --- | --- | --- | --- | --- |
| All farm activities, daily records, offline, profit | One small farm | Yes | Yes | Yes | Yes |
| Alerts, waiting period, weather, outbreak warnings | Yes | Yes | Yes | Yes | Yes |
| Read, export and delete own data | Yes | Yes | Yes | Yes | Yes |
| Be a member of a cooperative | Yes | Yes | Yes | Yes | Yes |
| Planning | – | Simple | Full | Full | Full |
| Workers, tasks, stock of supplies | – | – | Yes | Yes | Yes |
| Web view of the farm (FR-115) | – | – | Yes | Yes | Yes |
| Manage a cooperative | – | – | Yes | Yes | Yes |
| Storage, quality, transport, simple equipment and water | – | – | Basic | Full | Full |
| Several sites, own roles, lots, certification, export, contracts | – | – | – | Yes | Yes |
| Public API, company sign-in, accounting link, sensors | – | – | – | Optional | Yes |
| Agreed service level | – | – | – | – | Yes |

July had no separate Free column. It described a free level with the core records of one small farm. The PRD makes it a plan of its own (FR-082).

**Never closed, whatever the plan:** recording on a running batch, sync, reading and exporting, closing a batch, recording a payment on an existing sale, the death alert, the safe-to-sell date, weather and outbreak warnings. A test reads this list.

- The server decides. The phone keeps the last answer and works with it offline, without a time limit for records.
- **Pilot farms** get everything through a special plan with an end date (proposal).
- Support for a farm outside the plans: the platform administrator can add one entitlement, with a reason and an end.

### 4.2 Life of a subscription

```mermaid
stateDiagram-v2
  [*] --> Free
  Free --> Trial: first try
  Free --> Active: paid
  Trial --> Active: paid
  Trial --> Free: trial is over
  Active --> Active: paid again
  Active --> Grace: end date passed
  Grace --> Active: paid
  Grace --> Suspended: days of grace over
  Suspended --> Active: paid
```

- **Grace:** everything still works, and the app shows until when. The number of days is a setting. 7 is used in the tests, and Aniki decides the real value.
- **Suspended:** the farm works as on the Free plan. Nothing is deleted. If it has more farms than the Free plan allows, the owner can read and export them all, and chooses the one where recording goes on. A batch that is running in another farm may be finished (proposal).
- **A phone that was offline** when the plan ended keeps its records, and the server accepts them all.
- There is **no automatic renewal**. Each payment is a request that the farmer approves. A reminder is sent before the end.

### 4.3 Paying with Mobile Money (M3)

```mermaid
sequenceDiagram
  participant F as Farmer
  participant A as FarmPulse
  participant P as Payment provider
  F->>A: Pay one month, this number
  A->>A: Save the payment: amount, our reference, "waiting"
  A->>P: Ask for the payment, with our reference
  P->>F: Request on the phone
  F->>P: Approves with their own PIN
  P-->>A: Callback "something changed"
  A->>P: What is the state of this reference?
  P-->>A: Paid
  A->>A: Once only: plan extended, receipt
  A-->>F: The plan is active
  Note over A,P: No callback? A job asks again,<br/>less and less often
```

Rules:

- **A callback never proves a payment.** It only makes FarmPulse ask the provider. MTN gives the same advice: answer quickly, process later, do not trust the content blindly, and do not rely on callbacks alone ([MTN MoMo](https://momoapi.mtn.com/content/html_widgets/j2w89.html), read 2027-01-01).
- The reference is made by our server before the request. It is unique, so a repeated message changes nothing.
- The amount and the plan come from our own record, never from the message.
- The app says "waiting for the provider" and does not propose to pay again while the state is unknown.
- **A late success counts.** If the provider says "paid" a day later, the plan is extended from that day.
- Paying ahead adds time at the end of the current period.
- Each day, a job compares our payments with the provider's list. A difference raises an alert ([[FarmPulse - RB-004 Mobile Money Callbacks Failing|RB-004]]).
- A refund is made by a person, in the provider's tool, then recorded.
- FarmPulse never sees the farmer's PIN.

Orange offers a web payment product to merchants in Cameroon ([Orange Developer](https://developer.orange.com/apis/om-webpay), read 2027-01-01). Its public page does not explain how the final state is obtained. Check this before signing. One company that serves both operators would mean one connection instead of two. The adapter hides the difference.

**A rule of Google Play changes the plan of July.** An app from Google Play that sells features or a subscription for use in the app must use Google's own payment system, and may not lead people to another way of paying ([Google Play](https://support.google.com/googleplay/android-developer/answer/9858738), read 2027-01-01). Other ways of paying are open only in a few countries, and Cameroon is not among those named: the European Economic Area, India, South Korea and the United States ([Google Play](https://support.google.com/googleplay/android-developer/answer/10281818), read 2027-01-01). Google announces new service fees and programs for the rest of the world on 30 September 2027 ([Google Play](https://support.google.com/googleplay/android-developer/answer/16954621), read 2027-01-01). That page does not say that paying elsewhere will then be allowed. Proposal until this is settled:

| Where | What happens |
| --- | --- |
| In the app from Google Play | Shows the plan and its end date. No payment button and no link to pay. A sentence such as "go to our website", without a link, is allowed if nothing can be bought in the app |
| On a web page of FarmPulse | The farmer signs in, chooses the plan and the operator, and approves on the phone |
| Through an agent | The farmer pays cash and receives a voucher |
| By USSD (M4) | Renew the plan |

Google allows apps where a person signs in to use something bought elsewhere, if nothing is sold inside the app ([Google Play](https://support.google.com/googleplay/android-developer/answer/10281818), read 2027-01-01). [[FP-199]] and [[FP-200]] describe a payment and a voucher field inside the app. The pages read do not mention voucher codes, so nobody can say yet if such a field is allowed (open question 2). Apple has its own rules, to read before an iPhone release.

### 4.4 Vouchers (M3)

An agent sells a voucher for cash. The farmer types its code.

| Rule | Detail |
| --- | --- |
| Content | Plan, number of days, end date, seller, state: created, given to a seller, used, cancelled |
| Code | Made by a secure random generator, without letters that look alike, stored hashed |
| Use | Once. The days are added at the end of the current period |
| Guessing | After 5 wrong codes, 1 hour of waiting for this farm, and an entry in the log |
| Theft | A whole batch can be cancelled. Farms that already used one keep their days |
| Offline | The code is kept and checked when internet returns. The app does not say "accepted" before |

Who sells the vouchers, and how the cash comes back to FarmPulse, is not decided (open question 3).

### 4.5 Cooperatives and members (M4)

A cooperative is an **organization of its own**, linked to the organizations of its members. It does not own their farms.

```mermaid
flowchart LR
  C["Cooperative"] -- "membership file" --> P["Paul's farm"]
  C -- "membership file" --> M["Marie's farm"]
  C -- "membership file" --> N["Farmer without phone,<br/>added by the cooperative"]
  P -. "grant: live counts" .-> C
  M -. "no grant" .-> C
```

- A member file has a name, a phone number or a village, a member number and dates. No national identity number, until a cooperative shows why it needs one.
- **Joining shares nothing.** The cooperative sees the farm's records only through a grant that the farmer gives. Amounts are private by default ([[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]]).
- States of a membership: invited, active, refused, ended. The past stays in the history.
- A farmer may belong to several cooperatives. The model allows it. Aniki must ask if this is real (open question 4).
- A farmer without a phone is added by the cooperative, with a note of how they agreed.
- Agents of the cooperative record for farmers as members of each farm. The cooperative gets a report of their work: number of farmers, of records and of refusals, not the content.

### 4.6 The account of each member (M4)

An account is a list of dated lines. The balance is calculated, never typed.

| Line | Effect |
| --- | --- |
| Advance: feed, chicks, cash received | The member owes more |
| Share of a sale | The cooperative owes more |
| Repayment or payment, with the way it was paid | Brings the balance to zero |
| Fee | The member owes more |
| Reversal | Cancels a wrong line, which stays visible |

**Example.** Feed advance of 660,000, then a sale share of 509,600. The member owes 150,400.

- The member reads their own account on the phone and can question a line. The line stays, with the question and the answer.
- Statement for a period: opening balance, lines, closing balance, in French or English.
- **Without a smartphone:** the cooperative prints the statement, or the member receives an SMS with a reference and the balance, if they asked for it. Each statement has a number, so that the paper and the system can be compared.
- A balance that looks like savings or a loan may need a licence. The lawyer must answer before this is built (open question 5).

### 4.7 Buying and selling together (M4)

```mermaid
flowchart LR
  subgraph Purchase
    A1["Open"] --> A2["Members order"] --> A3["Ordered"] --> A4["Delivered"] --> A5["Cost shared"]
  end
  subgraph Sale
    B1["Open"] --> B2["Members offer"] --> B3["Delivered<br/>and counted"] --> B4["Sold"] --> B5["Income shared"]
  end
```

**Sharing a cost or an income.** Each share is the total multiplied by the member's quantity, divided by all quantities. Amounts are whole francs. The francs lost in rounding go one by one to the members with the largest remainders. When remainders are equal, the order of the member numbers decides.

| Case | Calculation | Shares |
| --- | --- | --- |
| Feed: 40, 25 and 35 bags, invoice 1,600,000 and transport 50,000 | 1,650,000 × quantity / 100 | 660,000 · 412,500 · 577,500 |
| Sale: 200, 150 and 50 birds at 2,600, fee 2% | quantity × 2,600, less 2% | 509,600 · 382,200 · 127,400, and 20,800 for the cooperative |
| 100,000 shared equally by three | 33,333.33 each | 33,334 · 33,333 · 33,333 |

The shares always add up to the total. These cases belong to the shared calculation cases.

- **The share follows what was delivered**, not what was promised.
- The member confirms before it enters their own farm (proposal). Then the feed enters their stock with its cost, and the birds leave their batch as a sale.
- The safe-to-sell date of each batch is shown when the member offers birds.
- **Payment:** cash or transfer outside the app, recorded in the account. Later through a licensed partner ([[FP-ADR-022 - Licensed partners for money moved on behalf of others|ADR-022]]).
- Who is the seller in law, the cooperative or each member? The answer changes the receipts (open question 5).

### 4.8 Who takes part in a support programme (M4)

Programmes ask cooperatives for figures such as the share of women and young people (FR-119, [[FP-257]]). The July architecture wanted these figures. The danger is to collect personal facts "just in case".

- A **programme** belongs to a cooperative, with its members, its dates and its few questions.
- Each question is **optional**, says why it is asked and who sees the totals, and has its own consent. "I prefer not to answer" changes nothing for the member.
- Answers are stored **apart from the member file**. The cooperative sees totals, not the answer of a person. An agent who asks the question in person hears the answer, and the consent text says so.
- An answer that is withdrawn is erased.
- The report shows how many people did not answer. "18 women out of 30 answers, 10 without answer" is honest. "60% women" alone is not.
- **Small groups are hidden**, with the same rule as all grouped figures: at least 10 people (test value), and no free combination of filters. A hidden group must not be found by subtraction, so the next smallest group is hidden too when needed.
- The export holds totals only.
- Age is asked as a group, such as "under 35", never as a date of birth. The limits come from the programme.
- No question about ethnic group, language, religion or health. The law forbids or limits them ([[FarmPulse - Data Protection Impact Assessment|DPIA]]).

**The lawyer must say** if these questions may be asked at all, with which consent, and if a programme may receive the totals (open question 6). Without an answer, this part is not built.

### 4.9 Basic phones, SMS and WhatsApp (M4)

A channel turns a message into the same command as the app, and uses the same modules, the same checks and the same numbering of changes as sync. It has no farm rule of its own. The record notes its source, for example "basic phone".

```mermaid
flowchart LR
  D["Dial the code"] --> K{"Number<br/>known?"}
  K -- no --> R["How to register"]
  K -- yes --> B["Choose the batch"]
  B --> M{"Menu"}
  M --> M1["Deaths"]
  M --> M2["Feed given"]
  M --> M3["Sale<br/>(not for workers)"]
  M --> M4["My account<br/>(PIN first)"]
  M1 --> C["Repeat and confirm"]
  M2 --> C
  M3 --> C
  C --> S["Saved once.<br/>SMS to confirm"]
```

| Rule | Reason |
| --- | --- |
| Nothing is saved before the confirmation | Sessions are often cut |
| Each session has a number, and the last step counts once | Operators can repeat a message |
| Impossible numbers are refused, with the live count | Same rule as the app |
| PIN before any amount or balance | Anyone can pick up a phone |
| A worker's menu has no sale and no amount | FR-006 |

**SMS**

- SMS costs money for each message, and push messages do not. An alert goes by push first. SMS is for people who asked for it, or who have no smartphone. One SMS alert per week would cost more than everything else for a farm: see the [[FarmPulse - Capacity Plan]].
- Each plan has a number of SMS per month (proposal). Warnings about safety are not counted.
- No amount of money in an SMS alert, except a statement that the person asked for.
- **Writing by SMS is not promised.** Twilio's page says that two-way SMS is not supported in Cameroon ([Twilio](https://www.twilio.com/en-us/guidelines/cm/sms), read 2027-01-01). It would need a local supplier with its own short number.

**USSD:** no supplier for Cameroon is confirmed. It needs a code from the operators and probably a declaration to the regulator. Start the contact during M3 (open question 7).

**WhatsApp:** fixed questions first, no free text. Meta also charges for service messages since 1 October 2026 ([Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages.md), read 2027-01-01). The records pass through a foreign company, so the lawyer's answer comes first.

### 4.10 Marketplace (M4)

```mermaid
stateDiagram-v2
  [*] --> Published
  Published --> Ordered: a buyer asks for a quantity
  Ordered --> Published: refused
  Ordered --> Accepted: farmer accepts
  Accepted --> Sold: birds left, farmer confirms
  Accepted --> Published: cancelled
  Published --> Closed: nothing left, or end date
  Sold --> [*]
  Closed --> [*]
```

- Buyers see the product, the quantity, the price and the area. Not the exact place, the live count, the costs or the phone number. Numbers are exchanged when an order is accepted (proposal).
- An accepted order prepares a **sale**. The live count changes only when the farmer confirms that the birds left ([[FP-ADR-011 - Sales and payments are separate records|ADR-011]]).
- If the delivery date is before the safe-to-sell date, the app warns. The farmer decides and the choice is recorded, as for any sale.
- Buyer and seller pay each other directly. FarmPulse holds nothing.
- A bad offer can be reported and hidden. A dishonest member can be blocked, with a trace.

### 4.11 Market prices (M4)

A price has a product, a market, a unit, a date and a source. It is corrected with a trace, never overwritten.

- The price per kilogram is calculated from the unit of the country pack.
- After 14 days (test value), it is marked as old. Without a price, the app says so and shows no estimate.
- Prices come from a partner through an adapter, or are typed in the console. **No source is known yet** (open question 8).
- A farmer's own sale prices are never used as market prices without consent and grouping.

### 4.12 Advice and warnings (M4)

| | Advice | Warning |
| --- | --- | --- |
| Content | A page about an activity or an age | Something that happens now in a zone |
| Must have | Author, reviewer, date of review | Author, source, zone, start, end |
| On the phone | Kept for offline use | In the alert list |
| Plan | By plan | **Free for everyone, always** |
| If it is wrong | New version | Withdrawn, with the reason. It does not disappear silently |

- Nothing can be published without an author and a date.
- An outbreak warning comes from an authority or a named vet. FarmPulse never announces a disease by itself.
- No dose in the advice (proposal): the page sends the farmer to a vet.
- Weather warnings use the same source as M1, with limits in the country pack.

### 4.13 Asking an expert (M4)

A farmer writes a question, adds a photo, and gets an answer from a person (FR-118, [[FP-256]]).

```mermaid
stateDiagram-v2
  [*] --> Waiting: written offline
  Waiting --> Sent: internet returns
  Sent --> Taken: an expert takes it
  Taken --> Answered
  Taken --> Sent: the expert gives it back
  Sent --> Late: promised time has passed
  Late --> Taken
  Answered --> Sent: the farmer asks again
  Answered --> Closed
  Closed --> [*]
```

- The farmer **chooses what goes with the question**: text, photo, and if they want, the health facts of the batch. Never amounts. The expert sees this and nothing else of the farm. The access ends when the question is closed, and each opening is logged.
- The answer shows the expert's name and qualification. Somebody must check the qualification before the person can answer.
- **The app is honest about time.** It shows the promised delay. When it has passed, it says so and shows how to reach a vet directly. Above the form, a sentence says that it is not for emergencies.
- An answer with a medicine is advice. It creates no treatment: the farmer records what was given, with the waiting period as usual.
- An answer can become a page of advice after a review, without name, farm or place, and only if the farmer accepted.
- No automatic answer by AI. If Aniki wants one later, it needs its own decision.

**Who answers is open**: a vet, a cooperative, an extension service, paid or not (open question 9). The feature is useless without people who answer, so it does not open before at least one is found.

### 4.14 Which channel carries a message

Section 4.9 is about **recording** from a basic phone or WhatsApp. This section is about messages that FarmPulse **sends** (FR-121, [[FP-ADR-025 - Message channels chosen by configuration|ADR-025]]).

**One table, in the country pack.** For each kind of message it holds the channels in order, whether a person may choose, and a limit per person. First proposal for Cameroon, to change freely in the console:

| Message | First | If it fails or is refused | May the person choose? |
| --- | --- | --- | --- |
| Sign-in code | SMS | WhatsApp, when the person taps "Send by WhatsApp" | Yes, on the code screen |
| Invitation to a farm | SMS | The owner shares the link themselves | No |
| An agent recorded for you | SMS | WhatsApp | Yes |
| Death alert, outbreak warning | App | SMS or WhatsApp | Yes |
| Treatment, feed or payment due | App | WhatsApp or email | Yes |
| Summary of the day or the week | App | WhatsApp or email | Yes |
| Export or statement ready | App | Email | Yes |
| Plan paid, plan ends soon | App | WhatsApp, then SMS | Yes |
| Service problem, for administrators | Email | SMS | No |

```mermaid
flowchart LR
  E["A message to send"] --> T["Table of the country"]
  T --> P["Choice of the person"]
  P --> C{"Channel open,<br/>agreed, under<br/>the limit?"}
  C -- no --> N{"Another<br/>channel?"}
  C -- yes --> S["Send"]
  S --> R{"Delivered?"}
  R -- yes --> D["Done"]
  R -- no --> N
  N -- yes --> C
  N -- no --> F["Marked<br/>'not delivered'"]
```

**Who decides what**

| Layer | May do |
| --- | --- |
| Platform administrator | Open or close a channel, set the order for each message, set limits and texts, for each country |
| Plan | Say how many SMS, WhatsApp messages or emails a month are included |
| Person | Choose among the open channels for their own messages, or refuse one |

**Rules**

- **The app is always there.** An alert that leaves by SMS, WhatsApp or email is also in the alert list.
- **One channel at a time.** The next one is tried only when the supplier says that the first one failed, or after a delay set in the table. The same alert is never sent again on a channel that worked.
- **A sign-in code never leaves by email.** It must prove that the person holds the number. The console refuses this setting.
- **Agreement:** WhatsApp and email are off for a person until they accept. Meta asks for this too ([Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), read 2027-01-01). Tapping "Send by WhatsApp" is an agreement for that code only.
- **Email address:** optional, never asked at sign-up, and used only after the person opens a link sent to it.
- **Texts:** each message has one text for each channel and language. A table cannot be published if one is missing. WhatsApp needs a template to write first, and the text of its code message is fixed by Meta.
- **No amount, buyer or profit** in a message, on any channel, unless the person asked for that statement.
- **Emergency:** a channel can be closed at once, for example during a fraud. Messages then use the next one ([[FarmPulse - RB-002 SMS Codes Not Delivered|RB-002]]).
- A change is a new version of the table, with who, when and why. It reaches the server at once and phones at their next sync.

**When:** the table and SMS in M0 ([[FP-116]]), the console page in M3 ([[FP-259]]), WhatsApp and email in M3 ([[FP-260]]), alerts outside the app in M4 ([[FP-211]]).

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| Callback lost | The plan opens late | Payments waiting for more than 30 minutes | The job asks the provider |
| Callback repeated or false | None | Log | Unique reference, state asked from the provider |
| Money taken, plan closed | An angry farmer, rightly | Daily comparison with the provider | Extend the plan, apologize, [[FarmPulse - RB-004 Mobile Money Callbacks Failing\|RB-004]] |
| Voucher codes stolen | Lost income | Use from unexpected places | Cancel the batch |
| The shares do not add up | Quarrel between members | Test on each sharing | Largest remainder rule |
| USSD session cut | Nothing saved | Count of cut sessions | Start again, short menus |
| SMS supplier stopped | No alert by SMS | Delivery results | Second supplier or next channel, alert stays in the app |
| The channel table is wrong | Messages lost, or sent the expensive way | Cost and delivery by channel | Checks before publication, go back to the previous version |
| Wrong price or wrong warning | Bad decision | Reports | Source and date shown, withdrawal visible |
| Nobody answers the questions | The farmer loses time and animals | Age of the oldest question | Honest message, contact of a vet, feature closed if it lasts |
| A small group reveals a person | Loss of trust, breach of the law | Test with small groups | Hide the group and its neighbour |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Limits of plans | Entitlements in settings · rules in the code | Settings. Plans will change often at the start |
| End of a plan | Return to Free · read only · closed | Return to Free. A farmer with a running batch must be able to go on |
| State of a payment | Ask the provider · trust the callback | Ask. A false or lost message changes nothing |
| Where the farmer pays | Web page, agent, USSD · inside the app | Outside the app, because of Google Play. To read again before M3 |
| Cooperative | Organization linked to farms · owner of its members' farms | Linked. The farmer keeps the farm when leaving the cooperative |
| Member account | Lines only · a balance that is changed | Lines. Both sides can check |
| Channels | Thin adapters on the same modules · a separate small system | Same modules, so the same rules |
| Programme figures | Separate optional answers · fields in the member file | Separate. The cooperative needs totals, not a file on each person |
| Questions to an expert | In the app with a follow-up · a phone number or WhatsApp group | In the app, because the batch facts and the answer stay together. A phone number remains the emergency way |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Codes and PINs hashed and limited. Messages from suppliers are checked, then confirmed by asking the supplier. Risks T17, T18, T21 and T22 of the [[FarmPulse - Threat Model]] |
| Privacy | Joining a cooperative shares nothing. Optional answers kept apart. Market offers without exact place. See the [[FarmPulse - Data Protection Impact Assessment\|DPIA]] |
| Reliability | Every payment step can be repeated. Daily records never wait for a plan |
| Observability | Payments by state and age, SMS and USSD by organization with cost, age of questions |
| Cost | SMS, USSD sessions and WhatsApp messages are counted for each organization. A plan's price must cover them |
| Accessibility and localization | Messages short enough for one SMS, in French and English. Statements that can be printed |

## 8. Testing and rollout

- **Payments:** a false provider plays all cases: success, refusal, silence, double message, success after a day.
- **Plans:** each closed feature is tried through the API too. The list of things never closed is tested on every plan, suspended included.
- **Sharing:** the cases of 4.7, and random cases where the sum must equal the total.
- **Channels:** repeated, cut and late messages; a worker's number; an unknown number.
- **Small groups:** programme with 9, 10 and 11 people, and two reports that someone tries to subtract.

**Order:** M3 plans, subscription page, vouchers. Before selling: one real payment with each operator, by Aniki. M4 starts with one real cooperative and its member accounts, then group purchase, SMS and USSD. Marketplace, questions to experts and programme figures open only when there are real buyers, real experts and a legal answer.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Prices, content of each plan, length of trial and grace, number of SMS included, yearly price | Aniki | M3, [[FP-198]] |
| 2 | How do farmers pay, given the rule of Google Play? Is a voucher field in the app allowed? | Aniki, on the official pages | M3, [[FP-199]], [[FP-200]] |
| 3 | Who sells vouchers, for which commission, and how does the cash come back? | Aniki | M3, [[FP-200]] |
| 4 | Can a farmer belong to two cooperatives? Which fees are usual? | Aniki, with a cooperative | M4, [[FP-206]] |
| 5 | May a cooperative keep such balances? Who is the seller in a collective sale? | Lawyer | M4, [[FP-208]], [[FP-209]] |
| 6 | May a cooperative ask for sex and age group, with which consent, and may a programme receive the totals? | Lawyer | M4, [[FP-257]] |
| 7 | Which supplier offers USSD on MTN, Orange and Camtel, at what price, with which authorisation? | Aniki | M4, [[FP-210]] |
| 8 | Where do market prices come from, and may they be reused? | Aniki | M4, [[FP-213]] |
| 9 | Who answers questions, how fast, paid by whom, and who is responsible for a wrong answer? | Aniki, Vet, Lawyer | M4, [[FP-256]] |
| 10 | What are the duties of a marketplace in Cameroon? | Lawyer | M4, [[FP-214]] |
| 11 | Is the first table of channels right (4.14)? Should codes start with WhatsApp once it is open? | Aniki, after comparing cost and delivery | M3, [[FP-259]] |
| 12 | Which company sends the emails, and where does it keep them? | Aniki, lesser-known ones included | M3, [[FP-260]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
