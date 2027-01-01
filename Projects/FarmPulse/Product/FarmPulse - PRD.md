---
type: prd
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, prd]
---
# FarmPulse - PRD

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Scope** | All milestones, M0 to M7. M0 to M2 are precise; M3 to M7 are reviewed again before they start |
| **Upstream** | [[FarmPulse - PRFAQ\|PR/FAQ]] · [[FarmPulse - Farmer Research\|Farmer Research]] |
| **Downstream** | [[FarmPulse - Capability Map\|Capability Map]] · Design docs, starting with [[FarmPulse - DD-001 System Architecture\|DD-001]] · [[FarmPulse - Roadmap\|Roadmap]] · [[FarmPulse - Backlog]] |

Words in this document have the meaning given in the [[FarmPulse - Glossary]]. Statements marked **(assumption)** have not been confirmed by a farmer.

## 1. Problem

A farmer who raises broilers has to remember many things at once: how many birds are alive, what they ate, which medicine they got, who bought how many at which price, and who still has to pay.

One farmer has described his work so far: Aniki's father, who raises broilers and pigs ([[FarmPulse - Farmer Research]], 2027-01-01). His answers show why this is hard:

- Birds leave a batch in many ways. Some buyers take 400, others 150, some birds are eaten at home, and some die.
- Each price is negotiated. He mentions 1,500 for one bird and 4,000 for another.
- Some buyers pay in cash, others only after they have resold the birds.
- Deaths every day, from about 5 a day, mean that something is slowly killing the birds.
- Sick birds are separated, treated, then put back. Their medicine is a cost of the same batch.
- He will record every day, but he may miss one.

Without good records, three questions have no sure answer: how many birds should be there, what the batch really earned, and when something is going wrong.

**(assumption)** Other farmers have the same problems and mostly rely on memory and notebooks. The February 2026 documents said so too, but no record of that research was found. Their market size and mortality figures have no source, so this document does not use them.

**Why now:** a farmer and his friends are ready to test, and Aniki's view is that one developer working with AI can now do the work of a team. Apps for poultry farmers already exist; the [[FarmPulse - PRFAQ]] says what is different here.

## 2. Goals and non-goals
### Goals
1. **G1: a count that is always right.** The farmer can see how many animals should be there, and how that number was reached.
2. **G2: the real result.** Each batch shows its profit, the cash received and the money owed, side by side.
3. **G3: fewer avoidable losses.** No vaccine is forgotten, steady deaths are noticed, and no treated animal is sold too early by mistake.
4. **G4: two minutes a day, without internet.** Daily work never waits for a connection, and a missed day can be filled in later.
5. **G5: every farm activity, one product.** A new activity or a new country is added with packs and settings, not with new code.
6. **G6: the farmer stays in control.** Workers, cooperatives, partners and the platform see only what the farmer allows.
7. **G7: nobody is left out.** Basic phones, shared phones, local languages and farmers who do not read are part of the plan, in M3, M4 and M7.

### Non-goals
- **An accounting product.** FarmPulse keeps money records that are never overwritten, and exports them to accounting software (FR-103).
- **Holding or moving other people's money.** Payouts and market payments go through licensed partners ([[FP-ADR-022 - Licensed partners for money moved on behalf of others|ADR-022]]).
- **Replacing the vet.** The app reminds, counts and warns. It does not diagnose, and it never takes a medicine, a dose or a waiting period from AI.
- **Following each broiler one by one.** Broilers are counted as a batch. Single records are for breeding animals.
- **Dropping scope.** Nothing is cut. Each capability has a milestone ([[FP-ADR-001 - Full scope delivered in ordered milestones|ADR-001]]), except the undecided ideas listed at the end of the [[FarmPulse - Capability Map]].

## 3. Users

| Persona | Who | Needs | Constraints |
| --- | --- | --- | --- |
| **P1 The farmer-owner** (primary) | Aniki's father: raises broilers and pigs, sells to several buyers, records every day on his own phone | Know the live count, the real profit, who owes money, and what to do today | Little time, sometimes no internet, may miss a day. His phone model is not known yet |
| **P2 Farm worker** | Feeds the animals and sees deaths first | Record deaths and feed in a few taps, see today's tasks | May read little, may share a phone, must not see money |
| **P3 Pig breeder** | Keeps sows and boars, and often fattening pigs too | Know when a sow will farrow and which sows earn money | Long cycles; one forgotten date is costly |
| **P4 Cooperative manager or agent** | Organizes purchases, sales and accounts for members, or records for farmers who have no phone | Reliable member records, shared with consent | Many farmers, each with their own privacy |
| **P5 Large-farm manager** | Runs several sites with teams | Roles, stocks, equipment, proof of origin | Needs company sign-in and links with other software |
| **P6 Partner** | Vet, lender, insurer, buyer, certifier or public analyst | Trustworthy records for one purpose | Sees only what a farmer has shared; an analyst sees only aggregated figures |
| **P7 Platform administrator** | Runs FarmPulse, Aniki at first | Help users and keep packs up to date | No access to a farm's figures without the owner's consent |

**P1 decides.** If a screen does not work for Aniki's father on his own phone, it is not finished. P2 and P3 come next.

## 4. Key user journeys

| ID | Journey | Persona | Milestone |
| --- | --- | --- | --- |
| J1 | **First batch set up.** Sign in, create the farm, enter a batch of 1,000 chicks with its cost, accept or change the vaccine plan | P1 | M1 |
| J2 | **A normal day in two minutes.** Open the app, see today's work, record deaths and feed, close it, all without internet | P1, P2 | M1 |
| J3 | **Sick birds and medicine.** Move birds to isolation, record the treatment, put the healed ones back, see the safe-to-sell date | P1 | M1 |
| J4 | **Selling in parts, some on credit.** Record each sale and payment, see who owes what and the lowest price that covers costs | P1 | M1 |
| J5 | **Closing a batch and reading the profit.** Record the last exits, close, read the summary, compare with an earlier batch | P1 | M1 |
| J6 | **A day missed, a week offline, a new phone.** Fill in an earlier day, sync after a week, get the farm back on another phone | P1 | M1 |
| J7 | **A sow from mating to weaning.** Record heat and mating, get the expected farrowing date, record the litter, wean it into a batch | P3 | M2 |
| J8 | **Helping hands.** Invite a worker, let an agent record, share health records with a vet, without showing money | P1, P2, P4, P6 | M3 |
| J9 | **The cooperative season.** Members join and consent, buy together, sell together, and each reads their own account | P1, P4 | M4 |
| J10 | **A large farm proves where its product comes from.** Follow a lot from the plot to the shipment and give the buyer the proof | P5, P6 | M6 |

## 5. Functional requirements

Priority is MoSCoW **within the milestone**: a Should of M1 is planned in M1, after its Musts. Each requirement is covered by at least one story in the [[FarmPulse - Backlog]]. The calculation rules are explained in [[FarmPulse - DD-004 Broiler Batches|DD-004]] and [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]].

### 5.1 Accounts and farms (M0)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-001 | A person signs up and signs in with a phone number and a 6-digit code that is valid for 10 minutes. The code comes by SMS, or by WhatsApp once that channel is open (FR-121). There is no password. Only this step needs internet | Must |
| FR-002 | Every text of the app, including alerts, help and documents, exists in French and English. French is the default. The user can change the language at any time, even offline | Must |
| FR-003 | An expired session never blocks reading or recording on the phone. It only pauses sync until the person signs in again, and nothing recorded meanwhile is lost | Must |
| FR-004 | An owner creates several farms, each with a name, a place, its activities and an optional size, and switches between them. Every screen shows which farm is open | Must |
| FR-009 | An owner can export all their data at any time and can delete their account. Deletion can be cancelled during the 30 days of grace (NFR-015) | Must |
| FR-010 | A person sees the devices signed in to their account and can remove one. A removed device can no longer exchange data with the server, and the farm data on it is erased when it next connects | Should |

### 5.2 Production engine, packs and settings (M0)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-011 | One production engine describes every farm activity with the same parts: production unit, production cycle, activity and movement. An activity pack gives each farm activity its words, fields, rules and defaults | Must |
| FR-012 | A country pack sets the languages, currency, units, date format, zones, seasons, activities offered, payment methods and document rules of a country. Cameroon is the first | Must |
| FR-013 | Settings apply in layers, from the platform down to the farm, and the one closest to the farm wins. The owner can change the farm settings, for example the limit of the death alert | Must |
| FR-014 | An organization can add its own activities and fields without a new version of the app. They appear in its records and exports | Should |
| FR-015 | Packs are published as numbered versions that never change afterwards. The phone keeps the versions it needs, so they work offline, and a new version never changes past records | Must |

### 5.3 Work without internet (M0)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-059 | All daily work, reading and recording, works without internet for an unlimited time. The data on the phone is encrypted | Must |
| FR-060 | Sync starts by itself when internet is available. The user always sees what is saved on the phone only and what has reached the server | Must |
| FR-061 | When the server cannot apply a change or two changes contradict each other, the user sees it and decides. No change is ever dropped in silence | Should |
| FR-063 | After signing in on a new phone, the user gets back every farm and record that had been synced | Must |

Photos (FR-062) come in M1, see 5.8.

### 5.4 Broiler batches (M1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-016 | The owner starts a batch with the arrival date, the number placed and the purchase cost, and optionally the source, a name, the house and the average weight at arrival. A name is proposed | Must |
| FR-017 | The live count is calculated from movements and never typed. The screen shows how it was reached, and shows isolated animals apart, for example "980 live, 12 isolated". A physical recount creates a correction movement with a reason | Must |
| FR-018 | The farmer moves sick animals to an isolation group inside the batch, then records that they returned or died. Isolated animals stay in the live count, and all their costs stay with the batch | Must |
| FR-019 | The farmer records the deaths of a day with a number, and optionally a cause and a note. A number higher than the live count is refused | Must |
| FR-020 | The owner splits a batch, or merges batches of the same kind of animal. The costs recorded so far follow the animals in proportion; a merge adds the costs. The history of every batch stays readable | Should |
| FR-021 | A record can be given an earlier event date, never before the animals arrived and never in the future. The entry date is kept too. Counts, costs, ages and alerts follow the event date. An entry that would make the count negative on any day is refused | Must |
| FR-022 | After a day without an entry about deaths, even if feed was recorded, the app asks "No deaths, or not recorded?" and keeps the answer. A missed day is shown as missing, never as zero deaths | Must |
| FR-023 | A wrong record can be undone or corrected. The correction voids the old record and adds a new one. Both stay visible, with who did it and when | Must |
| FR-024 | The farmer records the weight of a sample of birds and sees the average weight and the average daily gain | Should |
| FR-025 | A batch can be closed when no live animal remains, even without any sale. Pending reminders are cancelled after a confirmation. A summary shows the exits, death rate, costs, sales, profit, cash and money owed. Payments are still accepted after closing. The owner can reopen the batch, and this is logged | Must |
| FR-026 | The owner compares finished batches of the same kind: duration, death rate, feed conversion, cost per animal, average sale price, profit and margin | Should |

### 5.5 Feed and expenses (M1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-027 | The farmer records a feed purchase with type, quantity in bags or kg, cost, date and optional supplier. The weight of a bag is a setting | Must |
| FR-028 | The farmer records the feed given to a batch, by type, in bags or kg. Its cost is the weighted average cost per kg of that feed type on the farm at the event date, and is stored with the record | Must |
| FR-029 | The app shows the feed left by type and for how many days it lasts at the recent pace. It warns when the days left fall below a limit set by the farm | Must |
| FR-030 | The app shows the feed conversion and the feed cost of a batch. Without enough weights it shows "not enough weights", never a guess | Should |
| FR-043 | The farmer records any other expense with category, amount, date and optional note and receipt photo, for one batch or for the whole farm. An expense can repeat every month by itself | Must |
| FR-046 | The owner can share farm costs that belong to no batch between the batches. This is optional, and the share is shown apart in the cost of each batch | Should |

### 5.6 Health and reminders (M1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-032 | Each batch gets a vaccine and treatment plan by age, from a template or written by the owner, who can change any line. A treatment can happen once, every day or every few days | Must |
| FR-033 | Reminders are scheduled on the phone and arrive without internet, before the due date and on the day. A treatment not marked as done is shown as overdue | Must |
| FR-034 | The farmer records a treatment given to the batch or only to the isolated animals: medicine, date, and optional dose, cost and note. It can complete a planned treatment or be unplanned | Must |
| FR-035 | Each medicine has a waiting period per species, which can be changed. The value used is copied into the treatment. The app shows the safe-to-sell date of the batch and warns when a sale, home use or birds given away are recorded before it. The farmer may continue, and this is recorded | Must |
| FR-036 | The app warns when deaths reach a limit on several consecutive days. The limit and the number of days are settings; the proposed defaults are 5 deaths a day for 2 days, for a batch of 1,000. Deaths in isolation count. A missed day neither counts nor resets the run, and a backdated entry checks it again | Must |
| FR-037 | The medicine list shows, for each waiting period, where the value comes from: the product label, a vet or the farmer. The owner can add medicines. No value ever comes from AI | Must |

### 5.7 Sales, payments and profit (M1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-039 | The farmer records as many sales per batch as needed, each with its date, buyer, quantity, price per animal (or per unit that the activity allows, such as kg, litre or tray) or total price, and optional weight. The animals sold leave the live count | Must |
| FR-040 | The app keeps the list of buyers and shows, for each, the sales, the payments and the money owed. It also shows the total owed to the farm, and what is late when a due date was given | Must |
| FR-041 | The farmer records one or several payments for a sale, in cash, Mobile Money or another way. A sale can have a due date, and an unpaid rest can be written off. A sale is paid, partly paid, unpaid or written off | Must |
| FR-042 | The farmer records animals eaten at home, given away or lost. They leave the live count, bring no income, and count neither as sales nor as deaths | Must |
| FR-044 | The app shows the cost, sales, profit and margin of a batch, always with the cash received and the money owed beside them. Money written off reduces the profit | Must |
| FR-045 | The app shows the lowest price per animal that covers the costs so far, rounded up, and 0 when they are already covered. The screen says that future costs are not included | Should |
| FR-047 | The farmer can share a receipt for a sale or a payment, and export records as CSV and PDF | Should |
| FR-048 | The owner reads reports by farm, batch and period (deaths, feed, expenses by category, sales, cost per animal, and cost per kg when weights exist) and can search the records | Should |

### 5.8 Home screen, alerts and help (M1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-049 | The first screen shows today's work: treatments due or overdue, days to fill in, alerts, and the running batches with their age and live count. Deaths, feed and an expense can be recorded from it. It works offline | Must |
| FR-050 | Alerts stay in one list until they are dealt with, and remain readable afterwards. Each user chooses which kinds of alert they receive. Turning the death alert off needs a confirmation. From M4 an alert can also arrive by SMS, WhatsApp or email | Must |
| FR-051 | The app shows a simple weather forecast for the place of the farm, with the time of the last update when offline | Could |
| FR-062 | A photo can be added to a record. The record syncs without waiting for the photo, and the photo is sent separately | Should |
| FR-114 | A new user gets a short guide that can be skipped, a sample farm whose data never mixes with real records, and help that can be read offline | Should |

### 5.9 Pigs (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-052 | Fattening pigs are followed as a batch, like broilers, with a start weight | Must |
| FR-053 | A sow, a boar or another single animal has its own record: tag or name, origin, birth, weights, treatments, costs and exit. It can be found by its tag, typed or scanned | Must |
| FR-054 | The farmer records heats and matings (boar or insemination). The app calculates the expected farrowing date from a gestation length set in the pig pack, and reminds the farmer before it | Must |
| FR-055 | The farmer records a farrowing (born alive, stillborn), the litter linked to its sow, piglets fostered to another sow, and the weaning | Must |
| FR-056 | Animals can move between a batch, a litter and a single record. Their share of the costs follows them, and no animal is counted twice | Must |
| FR-057 | The owner compares sows: number of litters, piglets born alive and weaned, and the cost and income of each sow | Should |
| FR-058 | The app shows the parents and the offspring of an animal | Should |

Aniki's father wants to record "everything" about a sow. The exact list stays open until [[FP-176]] is done.

### 5.10 Farm team and daily work (M3)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-005 | An owner invites a person by phone number, with a role, for one or several farms. The owner can change the role or end the access at any time | Must |
| FR-006 | Workers never see costs, prices, sales amounts, payments, profit or pay, not even their own: not on a screen, not in an export, and not in the data sent to their phone | Must |
| FR-007 | Several people can use one phone, each with their own profile and PIN. Each sees only what their role allows, and each record carries their name | Should |
| FR-008 | An agent can record for a farmer who agreed to it. The record names both the agent and the farmer, and the farmer gets an SMS confirmation | Should |
| FR-038 | The owner can share the health records of a farm with a vet, who reads them and can add to them. The vet sees no money, and the owner can stop sharing at any time | Should |
| FR-064 | The owner or manager plans tasks, gives them to people with a due date, and sees what is done. Planned treatments appear among the tasks | Must |
| FR-065 | The owner or a manager records the work done by permanent, seasonal and contract workers. The owner, or a manager with the right to do so, calculates their pay and records it as a farm cost | Should |
| FR-066 | The manager records accidents at work and training received | Could |
| FR-067 | The owner receives a daily summary of what was recorded, by whom, and what is missing | Should |
| FR-115 | Owners, managers and accountants can open their farm in a web browser, with the rights of their role, when their plan includes it | Should |
| FR-117 | A family member can have their own activity inside the farm, with money that only they see. Farm totals shown to others leave it out and say so | Should |
| FR-120 | A manager starts with a fixed list of rights and sees no money. The owner can add rights one by one, such as seeing money, recording it or paying workers, and can remove them at any time | Must |

### 5.11 Supplies, planning and land (M3)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-031 | The farm follows its stock of medicines and other supplies, with the supplier's batch number and the expiry date, and is warned about low stock and products that expire soon | Must |
| FR-068 | The owner plans a batch or a season with expected dates, activities, supplies, costs and income, then compares the plan with what happened | Must |
| FR-069 | The owner describes farms and plots with a boundary, or a point and a declared area, and records how the land is held and the results of soil tests | Should |
| FR-116 | The farm follows the balance of each cash box and Mobile Money account from the recorded payments, expenses and transfers. Nothing is read from the operator | Should |

### 5.12 Platform and plans (M3)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-078 | A platform administrator finds users and farms in the web console, and can disable or enable an account, without seeing any farm's money | Must |
| FR-079 | Actions on money, access and deletion are written to an audit log that can be searched. A support agent opens a farm's records only with the owner's consent, and each access is logged | Must |
| FR-080 | Platform administrators see figures about the whole platform without personal data, and can export them anonymized | Should |
| FR-081 | Platform administrators manage packs, message templates and default schedules in the web console, without a new version of the app | Should |
| FR-121 | Each kind of message, such as a sign-in code, an invitation or an alert, has its own channels in order: app, SMS, WhatsApp or email. Platform administrators change them for each country without a new version of the app, and a person chooses among the open channels for their own alerts | Must |
| FR-082 | The plan of an organization opens features and sets limits: a free plan, then Small, Medium, Large and Enterprise. Safety information (death alert, safe-to-sell date, weather and outbreak warnings) is never locked. Data stays readable and exportable when a plan ends | Must |
| FR-083 | A farm pays its subscription with MTN Mobile Money, Orange Money or a voucher. A late payment starts a grace period before paid features close | Must |

### 5.13 Cooperatives, channels and market (M4)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-084 | A cooperative manages its members and keeps an account for each one, which the member can read | Must |
| FR-085 | A cooperative groups the orders of its members into one purchase, and their products into one sale, then shares the cost or the income between them. Payouts go through a licensed partner | Must |
| FR-086 | A farmer without a smartphone records the main daily facts by USSD, and receives alerts, prices and confirmations by SMS | Must |
| FR-087 | A farmer can record the main daily facts through WhatsApp | Could |
| FR-088 | A farmer shares chosen records with a named receiver (grant) by choosing the kind of data and the level of detail, and can stop at any time. Every use of a grant is logged | Must |
| FR-089 | A farmer publishes an offer on the marketplace and receives orders. An accepted order becomes a sale | Should |
| FR-090 | The app shows market prices with the place, the date and the source of each price | Should |
| FR-091 | The app gives farming advice, weather warnings and outbreak warnings, each with its source. Warnings are free for everyone | Should |
| FR-118 | A farmer sends a question with a photo to an expert and receives an answer with the expert's name and qualification | Should |
| FR-119 | A cooperative counts who takes part in a support programme, such as the share of women and young people, from optional answers given with consent. Small groups are hidden | Could |

### 5.14 Other farm activities (M5)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-070 | Layers are followed with their daily eggs, grades and laying rate, and hatcheries with eggs set and chicks hatched | Must |
| FR-071 | Cattle, sheep and goats are followed as a herd or one by one, with births, weights, milk, treatments and sales | Must |
| FR-072 | Fish are followed by pond, cage or tank, with stocking, sample weights, feed, water quality and partial harvests | Must |
| FR-073 | Field crops, vegetables and nurseries are followed by plot and season, from land preparation to harvest, in local units and in kg | Must |
| FR-074 | Tree crops such as cocoa, coffee and oil palm are followed by block and campaign, and woodlots and forest products over several years | Must |
| FR-075 | Bees, mushrooms and small livestock such as snails and grasscutters are followed with their own activity packs | Should |
| FR-076 | A processing run turns recorded inputs into products, with its recipe, yield, losses and cost, and keeps the link between input and product | Must |
| FR-077 | A mixed farm sees its profit by cycle, by activity and for the whole farm | Must |

### 5.15 Large farms and partners (M6)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-092 | The farm follows its machines, tools and buildings, their maintenance, their use and their fuel | Should |
| FR-093 | The farm records water sources, irrigation schedules and the water used | Should |
| FR-094 | The farm follows produce in stores, silos and cold rooms, with storage conditions, losses, grades and quality tests | Must |
| FR-095 | The farm follows a shipment with its carrier, delivery note, content, and temperature when it matters | Should |
| FR-096 | A company manages contracts and out-growers: what each one must deliver, what was delivered, and what is deducted for inputs supplied | Must |
| FR-097 | A lot can be traced from the production unit, through processing and storage, to the shipment, and the app produces the export documents it needs | Must |
| FR-098 | The farm gathers the proof asked by a certification scheme and sees what is missing before an audit | Should |
| FR-099 | A farmer can apply for credit, insurance or a subsidy through a partner, using records they agree to share | Should |
| FR-100 | The farm records sustainable practices and the data needed to estimate carbon | Could |
| FR-101 | Other systems reach the data of an organization through a public API, with keys limited to what they need, and receive signed events (webhooks) | Must |
| FR-102 | A company signs in with its own identity provider, and administrators need a second factor (MFA) | Must |
| FR-103 | Money records can be exported to accounting software in a form it can read | Should |
| FR-104 | Sensor readings and satellite images can be attached to a production unit | Could |
| FR-105 | A large farm runs several sites and defines its own roles, which can be limited to a site | Must |

### 5.16 Insight, voice and new countries (M7)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-106 | Each activity shows its own indicators, defined in its activity pack and calculated by one engine | Must |
| FR-107 | A farmer compares their results with similar farms. No farm can be recognized, and nothing is shown when the group is too small | Should |
| FR-108 | The app forecasts feed needs, cash and the best sale date, and answers "what if" questions about prices and costs. Forecasts are labelled as estimates | Should |
| FR-109 | The platform spots unusual health signals across farms and passes them on for checking by a person. It never announces a disease by itself | Could |
| FR-110 | A government analyst reads aggregated figures only, with no way to reach a single farm | Should |
| FR-111 | A second country opens with its own country pack, and its data can be kept in another region | Must |
| FR-112 | Instructions can be heard, and the app can be used in local languages, starting with Fulfulde, Bamileke and Ewondo | Must |
| FR-113 | A farmer can record the main daily facts by voice, and confirms them before they are saved | Could |

## 6. Non-functional requirements

The **reference phone** is a low-end phone as defined in NFR-018. Its exact model is chosen for [[FP-167]].

| ID | Category | Requirement | Verified by |
| --- | --- | --- | --- |
| NFR-001 | Performance | The app opens in under 3 s on the reference phone | Timed on the phone, [[FP-167]] |
| NFR-002 | Performance | A list shows in under 1 s on the reference phone | Timed on the phone, [[FP-167]] |
| NFR-003 | Performance | 95% of API requests are answered in under 300 ms | Traces from M0 (NFR-022), measured on the pilot in [[FP-167]], then the load test of [[FP-242]] |
| NFR-004 | Sync | 7 days of offline data sync in under 30 s. The payload is 75 KB or less for a normal week, so that it also works on 2G, and never above 1 MB without photos | Sync test with a prepared week, [[FP-126]] |
| NFR-005 | Capacity | A farm with more than 10,000 records stays within NFR-001 and NFR-002 | Simulated farm, [[FP-130]] and [[FP-167]] |
| NFR-006 | Availability | The API is available 99.5% of each month | Monitoring, [[FP-104]] and the [[FarmPulse - SLOs and Error Budgets\|SLOs]] |
| NFR-007 | Recovery | After a disaster, at most 15 minutes of server data is lost (RPO) and service is back within 4 hours (RTO) | Restore drill, [[FP-104]] |
| NFR-008 | Stability | Fewer than 1% of app sessions crash | Crash reports, [[FP-105]] and [[FP-168]] |
| NFR-009 | Data safety | No record is ever lost, however long the phone stays offline. One accepted exception: records that a lost phone never sent, when its owner removes it after a warning (FR-010) | Simulated phones, [[FP-130]], then the pilot, [[FP-169]] |
| NFR-010 | Security | The database on the phone is encrypted, and every connection uses TLS 1.2 or later | File inspection on both platforms, [[FP-123]] and [[FP-124]] |
| NFR-011 | Security | One organization can never reach another's data. Row-level security in the database and checks in the application both enforce it | Automated tests on every change, [[FP-119]] |
| NFR-012 | Security | SMS codes and tokens are stored hashed, expire, and are limited in number of tries and requests | Security tests, [[FP-116]] and [[FP-192]] |
| NFR-013 | Audit | Actions on money, access and deletion are logged and kept for 5 years (February value, to confirm with a lawyer) | Audit log tests, [[FP-195]] |
| NFR-014 | Privacy | Consent is asked, recorded and can be withdrawn, and people can use their rights under Cameroon Law 2024/017 | [[FP-120]], the [[FarmPulse - Data Protection Impact Assessment\|DPIA]] and a lawyer's review |
| NFR-015 | Privacy | A deleted account has 30 days of grace, and its data is erased by day 90 | Deletion test with a moved clock, [[FP-122]] |
| NFR-016 | Accessibility | Touch targets are at least 48 dp, body text at least 16 sp, and contrast meets WCAG AA | Design system checks, [[FP-106]] |
| NFR-017 | Languages | No text is fixed in the code, and French and English are both complete | Automatic check that fails the build, [[FP-107]] |
| NFR-018 | Devices | The app runs on Android 8 and later with 1 GB of memory, and installs in under 40 MB (still to prove with Compose) | [[FP-102]] and [[FP-167]] |
| NFR-019 | Network | The app stays usable on a 2G connection, including sign-in and sync | Test on a slowed network, [[FP-126]] |
| NFR-020 | Correctness | The phone (Kotlin) and the server (C#) give identical results on every shared calculation case | Shared cases run on every change, [[FP-115]] |
| NFR-021 | Expandability | A new activity or a new country needs no application code for what the engine already supports | Three packs in [[FP-114]], a second country in [[FP-251]] |
| NFR-022 | Observability | Traces, metrics and logs show errors, slow requests and sync delay, and contain no personal data | [[FP-105]] and a review of the logs |
| NFR-023 | Cost | The running cost of each organization is visible | Report in the web console, [[FP-197]] |
| NFR-024 | Capacity | 1,000 people can use the platform at the same time within NFR-003 | Load test, [[FP-242]] |
| NFR-025 | Battery | The app uses less than 5% of the battery in a day | Measured on the reference phone, [[FP-167]] |
| NFR-026 | Maintainability | A module can use another only through its public contract, and the build fails otherwise | Architecture tests, [[FP-101]] and [[FP-103]] |

## 7. Success metrics

The percentages come from the February 2026 documents. They had no evidence behind them, so they are **targets to validate**: the pilot gives the first real values, and Aniki then keeps or changes them. During the pilot, read counts and not percentages, because there are only a few farmers.

| Type | Metric | Definition | Source |
| --- | --- | --- | --- |
| **North star** | Batches with a result the farmer can trust | Batches closed in the month where the exits explain every animal, the purchase and feed costs are recorded, and every sale has a price and a payment state. Target to validate: 90% of closed batches | Server figures, checked with farmers in [[FP-169]] |
| Input | Days covered | Days of a running batch that have an entry or the answer "no deaths". Target to validate: 80% | Server figures |
| Input | Reminders done | Planned vaccines and treatments marked as done. Target to validate: 80% | Server figures |
| Input | Feed recorded | Running batches with feed recorded at least once a week. Target to validate: 70% | Server figures |
| Input | Batches closed | Batches closed once no live animal remains. Target to validate: 60% | Server figures |
| Input | Weights recorded | Closed broiler batches with enough weights for a feed conversion. Target to validate: 50% | Server figures |
| Input | Farmers still recording | Farmers who recorded something 30 days after they signed up. Target to validate: 70% | Server figures |
| Input | Sign-up finished (from M3) | People who install the app and finish signing up. Target to validate: 80% | App store figures and server figures |
| Input | Helpers added (from M3) | Owners who invited at least one person. Target to validate: 30% | Server figures |
| Guardrail | Records lost | Records a farmer made that cannot be found again. Must be 0 (NFR-009) | Pilot reports and sync checks |
| Guardrail | Sync delay | Offline records that reach the server within 24 hours after the phone is back online. Target to validate: 95% | Server figures |
| Guardrail | Useful death alerts | Death alerts that the farmer calls useful. No target before the pilot | Conversations during [[FP-169]] |
| Guardrail | Stability | Crashes (NFR-008) and API availability (NFR-006) | [[FarmPulse - SLOs and Error Budgets\|SLOs]] |

**February targets that are not kept**

| Target | Why |
| --- | --- |
| 2 or more batches per user per month | Impossible for most farmers: a broiler batch lasts 6 to 8 weeks |
| 5,000 downloads in 6 months | Nothing supports the number, and a download does not show use |
| 3 logins a week | A session stays open and work is offline. "Days covered" replaces it |
| 80% fewer missed medicines, 15% fewer deaths | No starting point was measured. Once farmers have several batches, compare each farmer with their own earlier ones |
| 80% of feed purchases recorded | Purchases that were not recorded cannot be counted |
| 70% of expenses have a category | The form already asks for a category |
| 90% of push messages delivered | Reminders are scheduled on the phone |
| Store rating of 4.5, NPS above 40, 80% positive answers, support tickets under 5% | They mean nothing with a handful of testers. Decide on them before the public opening |

## 8. Release scope

| Milestone | Delivers | Journeys |
| --- | --- | --- |
| M0 Foundations | Sign-in, farms, the production engine with its packs and settings, the encrypted phone database, sync | None alone; J6 starts here |
| M1 Broilers | Batches, feed, expenses, health, sales, payments, profit, home screen. Pilot with Aniki's father and his friends | J1 to J6 |
| M2 Pigs | Fattening batches, sows and boars, litters | J7, and J1 to J6 for fattening pigs |
| M3 Farm team and business | Roles, tasks, pay, agents, vets, supplies, planning, land, money accounts, web console, web view for farms, message channels, plans and payments | J8 |
| M4 Cooperatives and channels | Cooperatives, grants, USSD, SMS, WhatsApp, marketplace, prices, advice, questions to an expert | J9 |
| M5 Other farm activities | Layers, ruminants, fish, crops, trees, bees, processing, whole-farm profit | J1 to J6, repeated for each activity |
| M6 Large farms and partners | Sites, equipment, water, storage, transport, traceability, contracts, credit, public API | J10 |
| M7 Insight, voice and new countries | Indicators, comparisons, forecasts, audio, local languages, voice, a second country | J2 by voice and in a local language |

Order, exit criteria and size are in the [[FarmPulse - Roadmap]].

## 9. Assumptions, constraints, dependencies
- **Constraints:**
  - One developer working with AI.
  - .NET 11 and Kotlin Multiplatform, chosen by Aniki ([[FP-ADR-002 - Modular monolith on .NET 11|ADR-002]], [[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first|ADR-003]]).
  - The [[Engineering Standards]], including the allowed licences.
  - Low-end Android phones and weak networks.
  - Cameroon Law 2024/017 on personal data. Its transition period ended on 23 June 2026 ([source, read on 2027-01-01](https://droitmediasfinance.com/index.php/actualites/droit-tech-fintech/1297-cameroun-la-loi-sur-la-protection-des-donnees-a-caractere-personnel-entre-en-vigueur-ce-23-juin-2026)). What it means for FarmPulse is in the [[FarmPulse - Data Protection Impact Assessment|DPIA]].
- **Dependencies:**
  - M0: a supplier that delivers SMS codes in Cameroon, and a hosting provider ([[FP-ADR-023 - Hosting for the pilot|ADR-023]]).
  - M1: a vet who checks the default vaccine plan and waiting periods, a lawyer's advice before farmers outside the family join, and a weather source.
  - M3: a Mobile Money partner for MTN and Orange.
  - M3: a WhatsApp business account and an email supplier (FR-121).
  - M4: a USSD code, a source of market prices, and a first cooperative.
  - M6: partners for credit, insurance and payouts.
- **Assumptions to validate:**
  - Farmers will record every day for a whole batch. Aniki's father says he will; the pilot shows it ([[FP-169]]).
  - The rules drawn from one farmer also suit his friends ([[FP-166]]).
  - The death alert warns early enough without tiring the farmer ([[FP-ADR-013 - Death alert after consecutive days over a limit|ADR-013]]).
  - The app stays small and fast on a low-end phone with Compose ([[FP-167]]).
  - One engine can describe broilers, pigs and fish without special code ([[FP-114]]).
  - Some farms will pay for a plan. Nobody has been asked yet.

## Open questions

Questions about farming rules are also listed in the [[FarmPulse - Farmer Research]]. They appear here when they change a requirement.

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Which phones do Aniki's father and his friends use (model, Android version, memory)? | Aniki | M0 |
| 2 | Is a 30-day session long enough for a farmer who stays offline for a long time (FR-003)? | Aniki | M0 |
| 3 | Is 5 deaths a day also the right limit for 200 or 3,000 birds, and how many deaths in one single day are alarming (FR-036)? | Farmer | M1 |
| 4 | How many kg is a usual bag of feed (FR-027)? | Farmer | M1 |
| 5 | When more feed is given than the recorded stock, should the app refuse or only warn (FR-028)? | Farmer | M1 |
| 6 | After how many days left should the low-feed warning appear (FR-029)? February proposed 7 | Farmer | M1 |
| 7 | Once healed birds are back, can the farmer still tell which ones were treated (FR-035)? | Farmer | M1 |
| 8 | Do some buyers never pay, and what happens then (FR-041)? | Farmer | M1 |
| 9 | Which vaccine plan and which waiting periods can be offered as defaults for broilers (FR-032, FR-037)? | Vet | M1 |
| 10 | Is an authorisation needed before the pilot, and are the periods of 5 years, 30 days and 90 days acceptable (NFR-013 to NFR-015)? | Lawyer | M1 |
| 11 | What exactly should be recorded about a sow (FR-053 to FR-055)? | Farmer | M2 |
| 12 | What gestation length and which other pig defaults are right (FR-054)? About 114 days is proposed | Vet | M2 |
| 13 | Are pigs sold by the head, by the kg, or both (FR-039, FR-052)? | Farmer | M2 |
| 14 | What does each plan contain and cost, and where does the free plan stop (FR-082)? | Aniki | M3 |
| 15 | Which plans open the web view of the farm, and is it read-only at first (FR-115)? | Aniki | M3 |
| 16 | Which cooperative is the first (FR-084)? | Aniki | M4 |
| 17 | Which country is the second (FR-111)? | Aniki | M7 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers: FR-120 and FR-121 added; FR-001, 006, 035, 050 and 065 changed |
