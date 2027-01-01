---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-007"
---
# FarmPulse - DD-007 Identity, Tenancy and Access

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-001, 003, 005 to 010, 078, 079, 088, 102, 115, 117, 120 and NFR-011 to 015 of the [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - DD-001 System Architecture\|DD-001]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]] · [[FarmPulse - DD-009 Plans, Cooperatives and Channels\|DD-009]] · [[FarmPulse - Threat Model\|Threat Model]] |

## 1. Context and scope

Who are you, which farms may you open, and what may you see there? This document answers the three questions for every person and every program that uses FarmPulse, from the single farmer of M0 to the company with its own sign-in in M6.

It corrects the permission table of February 2026, which contradicted its own text (4.8).

**Elsewhere:** the exchange with the phone ([[FarmPulse - DD-003 Offline Sync|DD-003]]), what money records contain ([[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]), plans and cooperatives ([[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]]), sites, own roles and API keys ([[FarmPulse - DD-010 Large-Farm and Partner Modules|DD-010]]), dangers ([[FarmPulse - Threat Model]]) and the law ([[FarmPulse - Data Protection Impact Assessment|DPIA]]).

## 2. Goals and non-goals

**Goals**

- A farmer alone never sees the words "organization", "role" or "member"
- Money stays hidden from people who may not see it, in the data and not only on the screen
- One organization can never reach another
- Every access by an outsider has a reason, an end and a trace the owner can read

**Non-goals**

- Passwords for farmers
- Opening a farm "as the farmer" for support. February called it impersonation. It is replaced by a read-only access with consent (4.12)
- Rights on each single record. A right covers a kind of record, in a farm or a batch

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-001 Sign in by SMS code | 4.2 |
| FR-003 An expired session never blocks work | 4.3 |
| FR-005 Invitations and roles | 4.6, 4.7 |
| FR-006 Workers never see money | 4.9 |
| FR-007 Several people on one phone | 4.5 |
| FR-008 Agents | 4.11 |
| FR-009 Export and deletion | 4.14 |
| FR-010 Devices | 4.4 |
| FR-078, FR-079 Administration, support with consent, audit log | 4.12, 4.13 |
| FR-088 Grants | 4.10 |
| FR-102 Company sign-in, second factor | 4.15 |
| FR-115 The farm in a web browser | 4.3, 4.7 |
| FR-117 A private activity inside the family farm | 4.9 |
| FR-120 Extra rights for a Manager | 4.7 |
| NFR-011 Separate organizations | 4.16 |
| NFR-012 Codes and tokens hashed and limited | 4.2, 4.3 |
| NFR-013, NFR-014, NFR-015 Audit, consent, deletion | 4.13, 4.14 |

## 4. Design

### 4.1 The model

```mermaid
erDiagram
  PERSON ||--o{ DEVICE : "signs in on"
  DEVICE ||--o{ SESSION : has
  PERSON ||--o{ MEMBERSHIP : holds
  ORGANIZATION ||--o{ MEMBERSHIP : has
  ORGANIZATION ||--o{ FARM : owns
  MEMBERSHIP ||--o{ MEMBERSHIP_SCOPE : "is limited to"
  ORGANIZATION ||--o{ GRANT : gives
  ORGANIZATION ||--o{ SUPPORT_ACCESS : allows
  PERSON ||--o{ CONSENT : decides
```

| Record | Content |
| --- | --- |
| `person` | Name, phone number, language. One per phone number |
| `device` | Phone model, app version, last contact |
| `session` | Hash of the refresh token, start, end |
| `organization` | The owner of the data. Created silently at the first sign-in |
| `membership` | Person, organization, role, start, optional end, access version |
| `membership_scope` | Nothing (the whole organization), or chosen farms, or chosen batches |
| `grant` | Giver, receiver, kinds of records, level of detail, purpose, start, end (M4) |
| `support_access` | Agent, reason, parts, start, end, answer of the owner (M3) |
| `consent` | Person, use, version of the text, answer, date, device. Never changed, only added to |

**One person can have several memberships**, with a different role in each. Paul is Owner of his farm and Worker in his uncle's.

February also wanted workers limited to chosen batches. This is kept: a scope can name batches. It is mostly useful for vets and helpers.

### 4.2 Signing in

```mermaid
sequenceDiagram
  participant P as Phone
  participant A as API
  participant S as SMS
  P->>A: Phone number
  A->>A: Check limits and country code
  A->>S: Send 6 digits
  A-->>P: "If the number is right, a code is coming"
  P->>A: Number, code, device
  A->>A: Compare with the stored hash
  A-->>P: Access token, refresh token
  Note over A: First time: create the person,<br/>the organization and the Owner membership
  A->>P: Notice on the other phones of this person
```

| Limit | Value | Origin |
| --- | --- | --- |
| Life of a code | 10 minutes | February 2026 |
| Wrong tries for a code | 5, then the code is cancelled | Proposal |
| Before a new code | 45 seconds | February design |
| Codes for one number in a day | 5 | Proposal |
| Codes for one device or network address | A limit, to set after the first tests | Proposal |
| SMS spending in a day, for the whole platform | A limit with an alert | Proposal |
| Country codes accepted | Only those of open country packs | Proposal |

- The code is stored as a hash made with a secret key that is not in the database. Six digits alone are too easy to guess from a simple hash.
- The answer is the same for a known and an unknown number.
- A person without a membership in any organization gets their own, named after them. They can rename it or ignore it.

**By which channel:** SMS at first. From M3 the person can ask for the code by WhatsApp, if that channel is open in the country ([[FP-ADR-025 - Message channels chosen by configuration|ADR-025]]). Never by email, because the code proves that the person holds the number. The limits above count all channels together.

**Changing phone number:** a code on the old number and one on the new. If the old number is lost, see open question 2.

### 4.3 Sessions

| Client | Session | End |
| --- | --- | --- |
| Phone app | Access token 24 hours, refresh token 30 days, replaced at each use | 30 days without contact |
| Web application, farm view (M3) | Cookie that scripts cannot read | 15 minutes without activity (test value of [[FP-253]]) |
| Web application, platform console (M3) | A separate cookie, second factor | 30 minutes without activity ([[FP-192]]) |

**An expired session closes nothing on the phone.** The farmer reads and records as before. Only sync waits, and says so.

**A weak network can break the replacement of tokens.** The server replaces the token, and the answer gets lost on 2G. The phone then comes back with the old one and looks like a thief. Rule:

- The old token stays valid, for the same device, until the new one has been used once.
- After that, seeing the old one again means that it was copied. All sessions of that device end, and the person is told.

The proposal is to build this with ASP.NET Core Identity for people and OpenIddict for tokens (licence Apache-2.0, NuGet, read 2027-01-01), as in the July document, instead of writing our own token code. The rule above must be tried with it in [[FP-116]].

### 4.4 Devices (M0)

The person sees their phones, the date of last contact and how many records were waiting then ([[FP-121]]). Removing one:

1. ends its sessions at once;
2. at its next contact, the phone receives the refusal and erases the farm;
3. the audit log keeps the action.

A phone that never comes back online keeps its data. The app says this honestly before the removal. The local database is encrypted ([[FP-ADR-006 - Room as the encrypted database on the phone|ADR-006]]).

### 4.5 Several people on one phone (M3)

- Each person has a **profile**: their own session, their own encrypted database, their own PIN.
- The PIN opens the profile without internet. It protects a random key kept in the phone's secure store. The PIN itself is never the key, because a short PIN can be guessed.
- After 5 wrong PINs the profile is locked until its person receives an SMS code ([[FP-185]]).
- Records waiting to be sent stay with the profile that made them, and leave under that person's name.
- Adding a profile needs internet once.

Before M3, whoever holds the phone sees everything. Pilot farmers must know it.

### 4.6 Invitations (M3)

The owner types a phone number, a role and the farms. The person receives an SMS, signs in with **that** number, and sees the farm. An invitation ends after 7 days (proposal) and can be cancelled.

- An organization always has at least one owner. The last one cannot leave or change role.
- Changing a role or a scope raises the access version. The phone then downloads a fresh copy and erases the old one ([[FarmPulse - DD-003 Offline Sync|DD-003]]).
- When a person is removed, the records that arrive later from their phone wait for the owner, who accepts or refuses them.

### 4.7 Roles and permissions

Roles are named sets of permissions. The code checks permissions such as `deaths.write` or `money.read`, never a role name. Large farms build their own sets in M6 ([[FarmPulse - DD-010 Large-Farm and Partner Modules|DD-010]]).

**Inside a farm**

Letters: **R** read, **W** record, **C** correct anyone's record, **–** nothing, **(1)** see the notes below.

| Right | Owner | Manager | Worker | Agent | Vet | Accountant |
| --- | --- | --- | --- | --- | --- | --- |
| Farms, houses | R W | R W | R | R | R | R |
| Start, split, merge, close a batch | R W C | R W C | R | R W | R | R |
| Deaths, feed given, weights, isolation | R W C | R W C | R W | R W | R | R |
| Treatments and vaccines | R W C | R W C | R W | R W | R, advice | – |
| Medicine settings and waiting period | R W | R W | R | R | R, advice | – |
| Stock in quantities | R W C | R W C | R W | R W | – | R |
| Tasks | R W | R W | R, own | R | – | – |
| **Money**: purchases, expenses, prices, sales, payments, debts, buyers, profit, lowest price, cash boxes | R W C | (1) | **–** | (2) | **–** | R |
| Days worked, without amounts | R W | R W | Own | – | – | R |
| Pay of workers | R W | (1) | **–** | – | – | R |
| Accidents at work | R W | R W | Own | – | – | – |
| Receipts and money exports | R W | (1) | – | (2) | – | R W |
| Plans and budgets with amounts | R W | (1) | – | – | – | R |
| Farm settings, such as the death limit | R W | R W | R | R | – | – |
| Invite and remove Workers | R W | (1) | – | – | – | – |
| Other members, extra rights, grants, support access, consent for the farm | R W | – | – | – | – | – |
| Subscription, full export, deletion | R W | – | – | – | – | – |
| Who did what | R | R, without money | Own | Own | Own | – |
| Web view of the farm (if the plan includes it) | Yes | Yes | No | No | No | Yes |
| Private activity of another member | See 4.9 | – | – | – | – | – |

1. **Extra right of a Manager:** closed at the start. The owner opens it, one by one (see below).
2. **Agent and money:** only if the farmer agrees to it when accepting the agent.

**Extra rights for a Manager** ([[FP-ADR-024 - Fixed rights for a manager, extra rights from the owner|ADR-024]], [[FP-258]]). A Manager starts with the fixed list of the table and sees no amount. The owner can then add:

| Extra right | It opens | It needs |
| --- | --- | --- |
| See money | Costs, prices, sales, payments, debts, profit, cash boxes: to read | – |
| Record money | Purchases, expenses, sales, payments: to add and correct | See money |
| Pay workers | The pay of each worker | See money |
| Export money | Receipts and exports with amounts | See money |
| Budgets | Plans and budgets with amounts | See money |
| Manage workers | Invite and remove people with the role Worker | – |

- It is stored on the membership, for chosen farms. Removing "See money" removes the four rights that need it.
- Any change raises the access version, so the phone downloads a fresh copy and erases what it may not hold any more.
- A Manager cannot pass a right on. Rights that stay with the owner are never in this list.

**A Worker never sees pay, not even their own** (Aniki, 2027-01-01). A worker who asks for it gets it from the owner, for example on a printed pay sheet. The law gives each person access to their own data, so the owner must be able to answer: question 18 of the [[FarmPulse - Data Protection Impact Assessment|DPIA]].

Everyone who records can correct **their own** records (proposal). The first value always stays in the history.

A **Worker** records that animals were put in isolation or died. They see that 400 birds left as sold, because the live count depends on it. They never see to whom or for how much. Whether a worker may record a sale without its price is an open question of [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]].

A **Vet** reads the health records and the facts that explain them: deaths, weights, feed. The vet writes advice. Nothing counts as given until the farmer confirms it ([[FP-191]]). The access can be limited to one batch and has an end date.

**Outside a farm**

| Right | Cooperative manager | Platform administrator | Support agent | Government analyst |
| --- | --- | --- | --- | --- |
| Farm records of someone else | Only through a grant | Never | Only with the owner's consent | Never |
| Money of someone else's farm | Only if the grant names it | Never | Only if the owner includes it | Never |
| Own organization: members, accounts, group operations | R W | – | – | – |
| Find a person or a farm by name or number | Own members | R | R | – |
| Disable or enable an account | – | W, with a reason | – | – |
| Packs, messages, schedules, plans, vouchers | – | R W | R | – |
| Audit log of the platform | – | R, without amounts | Own actions | – |
| Grouped figures | Own programmes | R | – | R, fixed reports |
| Give someone a platform role | – | W, second factor | – | – |

Platform roles are kept apart from farm roles. A farmer who is also an administrator signs in twice, in two areas.

### 4.8 What was wrong in February

| February 2026 | Now | Why |
| --- | --- | --- |
| The table let a worker read expenses, feed purchases and sales | No money for workers | The text of the same document said that they must not see it |
| Super Admin could read and change everything, finances included | No farm money, and no farm record without consent | The same document asked for the farmer's consent |
| Administrators could open the app as a user | Read-only support access, with reason, end and trace | With impersonation, nobody can tell who did what |
| Permanent deletion and bulk changes by administrators | Disable only. Deletion is asked by the owner and follows 4.14 | A mistake would destroy a farm |
| The owner could not see the audit log | The owner sees who read or changed their farm | It is their data, and the law asks for a trace |
| One role for each user | One role for each membership | A farmer may work on another farm |

### 4.9 Money, field by field

**Classing.** Every field of every record is in one of two lists: open or money. The build fails when a field is in neither. A phone without `money.read` receives only the open list.

| Looks harmless, but is money | Rule |
| --- | --- |
| Lowest price, profit, margin, cost per bird | Money |
| Price per bag in the feed stock, **value of feed given** | Money. A worker's phone sends the kilograms. The server calculates the value and sends it only to people who may see money |
| Photo of a receipt, its small picture | Money |
| Name of a buyer, debt | Money |
| Alert "120,000 to collect today" | Money. Alerts and summaries follow the same lists |
| Subscription price | Owner only |

**The private activity of a family member (FR-117, M3).** Aniki's July 2026 architecture wanted a wife to be able to run her own activity in the same farm and keep her money to herself. [[FP-255]] builds it.

- A batch can have a **private holder**: one member of the farm. All its money belongs to the holder alone: purchases, expenses, sales, payments, debts, profit, and the cash box used for it.
- The holder can open it to another person, batch by batch.

| Who | Sees |
| --- | --- |
| Holder | Everything |
| Owner and Manager | That the batch exists and is private. Number of animals, deaths and treatments (proposal, see below). **No money**, and for animals that leave: "left the batch", not "sold" |
| Worker | The same as for any batch, except that animals "left the batch" |
| Accountant | Nothing of its money |
| Support agent | Nothing of its money, even if the owner agrees. Only the holder can agree for it |
| Platform administrator | Nothing, as for every farm |
| Cooperative, lender, buyer | Nothing, unless the holder gives the grant |

- **Totals are honest.** The farm's profit shown to others leaves the private activity out and says "Without 1 private activity". No amount is given. The figures are in [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]].
- **Health stays visible**, because a disease in one house threatens the others. Aniki must check this with a family before building: open question 4.
- **Shared costs** enter a private batch only when both people accept the share. Feed taken from the common store is a fact that the owner can see in kilograms.
- **Private from the start.** The choice is made when the batch is created. A batch whose money others have already seen cannot be made secret afterwards. The holder can open it at any time.
- **When the holder leaves the farm**, they first get an export. The owner keeps the animals' facts and does not receive the money records. What then happens to those records is open question 5.
- If the **owner deletes the farm**, the holder is told and can export during the 30 days.

**It must also hold in sync.** The server applies one rule to each record before sending it to a phone:

```mermaid
flowchart TB
  R["A record to send"] --> O{"Member of the<br/>organization?"}
  O -- no --> X["Not sent"]
  O -- yes --> S{"Inside the scope<br/>(farm, batch)?"}
  S -- no --> X
  S -- yes --> P{"Batch with a<br/>private holder?"}
  P -- yes --> H{"Is it the holder, or<br/>a person they accepted?"}
  H -- yes --> ALL["All fields"]
  H -- no --> OPEN["Open fields only,<br/>'sold' becomes 'left'"]
  P -- no --> M{"May see money?"}
  M -- yes --> ALL
  M -- no --> OPEN
```

- The same function serves the phone, the web view, exports, alerts, search, the public API and grants. There is no second version.
- A record whose money was removed says that something private exists, so that the phone shows the right message and never a wrong total.
- The money tables have a second database rule: rows with a private holder are returned only when the holder's own membership is set for the transaction. A job that forgets this calculates totals **without** the private part. The mistake is then visible and safe.
- Opening or closing access raises the access version of the people concerned.

### 4.10 Grants between organizations (M4)

A **membership** is for a person who works with the farm. A **grant** is for another organization that may read a part of the records, for example a cooperative.

- A grant names the kinds of records, the level (single records, totals per batch, totals per farm), the purpose and the end.
- Amounts are described separately and are never selected in advance.
- A reader passes through one narrow contract. It works read-only, for the giving organization, with only what the grant allows. There is no other path between two organizations.
- Each reading is logged and the farmer sees who read and when.
- When the farmer stops a grant, the next reading is refused. What was already exported cannot be taken back, and the app says so before the farmer accepts.

Details by partner are in [[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]] and [[FarmPulse - DD-010 Large-Farm and Partner Modules|DD-010]].

### 4.11 Agents who record for farmers (M3)

```mermaid
sequenceDiagram
  participant G as Agent
  participant S as Server
  participant F as Farmer
  G->>S: Ask to record for this number
  S->>F: SMS: who asks, for which farm
  F->>S: Accept (app, or code given on the spot)
  S->>G: The farm appears in the agent's list
  G->>S: 4 deaths, for Paul, typed by the agent
  S->>F: SMS: farm, date, what was recorded
  F->>S: Stop the access, at any time
```

- The agent is a **member of the farmer's organization** with the role Agent. The cooperative can propose the agent; only the farmer accepts.
- Each record holds two names: for whom, and who typed.
- The app always shows for which farmer the agent is recording.
- The code given on the spot contains its purpose in the SMS: "to let {name} record for your farm". It is not a sign-in code, and the SMS says never to share a sign-in code.
- **A farmer without any phone** can agree in front of a witness. The app notes who the witness is, and marks the records "no confirmation by SMS". Whether this is valid is a question for the lawyer.
- One SMS for each record is expensive. One message a day for each farmer is proposed.

### 4.12 Support access with consent (M3)

```mermaid
stateDiagram-v2
  [*] --> Asked: support gives a reason
  Asked --> Refused: owner refuses
  Asked --> Expired: no answer
  Asked --> Active: owner accepts
  Active --> Ended: time is over
  Active --> Ended: owner stops it
  Refused --> [*]
  Expired --> [*]
  Ended --> [*]
```

- The request shows the name of the agent, the reason, the parts, the duration, and whether amounts are included.
- The access is read-only. If a record must change, the farmer changes it.
- Each page opened is logged, and the owner sees the list on the privacy page.
- Support never asks for a code. The app says so.

**Before M3 there is no such screen.** Rule for the pilot: Aniki helps on the farmer's own phone, with the farmer. If the server database must be opened to repair something, Aniki first asks the farmer and writes it down ([[FarmPulse - Threat Model]], accepted risks).

### 4.13 Audit log

One log for all modules. It can only be added to, and each entry is written in the same transaction as the action.

| Logged | Not in the log |
| --- | --- |
| Sign-in on a new device, device removed | Codes, tokens |
| Member, role, scope, grant, consent, support access | – |
| Money recorded, corrected, cancelled | Amounts: the entry points to the record |
| Medicine settings, export, deletion, platform actions | – |
| Every reading by someone who is not a member | The content that was read |

It starts in M0 for sign-in, devices, consent and export. The search page comes in M3 ([[FP-195]]). Entries are kept 5 years (February value, NFR-013), to confirm with a lawyer.

### 4.14 Consent, export, deletion (M0)

- **Consent:** one short text for what is needed, then one switch for each optional use, all off. The record keeps the version of the text and the language. How a consent was given is also noted: on the screen, by SMS, or in front of a witness. Other modules ask one function: "may I use this farm's data for this use?"
- **Export:** each module gives its part, a job builds the file, and only the person who asked can download it, for a short time.
- **Deletion:** a fresh SMS code, 30 days to cancel, everything erased by day 90 (NFR-015). The lawyer must confirm the 30 days ([[FarmPulse - Data Protection Impact Assessment|DPIA]], question 7).
- A list of deleted organizations is kept outside the database, with identifiers only. A restored backup is cleaned with it.

### 4.15 Company sign-in and second factor

| Who | Second factor | When |
| --- | --- | --- |
| Platform administrators and support agents | Required | M3 ([[FP-192]]) |
| Administrators of a large company | Required | M6 ([[FP-239]]) |
| Farmers | Optional PIN for a new phone, if Aniki accepts it | M0, open question 1 |

Company sign-in uses **OpenID Connect** first. SAML is added only if a real customer needs it. The company decides who can enter; FarmPulse decides what the role may do. When the company closes an account, the next renewal of the session is refused. Records made offline before that go to the manager for review. One emergency administrator keeps a way in, with a second factor.

### 4.16 The separation of organizations, in the database

[[FP-ADR-008 - PostgreSQL with row-level security per organization|ADR-008]] holds the decision. In practice:

```sql
-- at the start of each transaction, never for the connection
select set_config('app.organization_id', @organizationId, true);
select set_config('app.membership_id', @membershipId, true);

alter table production.movement enable row level security;
alter table production.movement force row level security;

create policy by_organization on production.movement
  using (organization_id = nullif(current_setting('app.organization_id', true), '')::uuid)
  with check (organization_id = nullif(current_setting('app.organization_id', true), '')::uuid);
```

- The third argument `true` limits the value to the transaction. A connection that is used again for another farm starts empty. An empty value gives no row.
- The organization in the address of a request is only a wish. The server compares it with the memberships of the signed-in person, then sets it.
- The list "which organizations am I in?" is the only reading that crosses organizations. It uses its own rule: a person sees their own memberships.
- **Work for the whole platform** goes through the organizations one by one and saves only results: figures, signals, comparisons. No account of the database can read all farms in one query, except the one used for backups.
- Platform administrators read tables of accounts and platform data. They have no route to the tables of farms.

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| The SMS does not arrive | No sign-in on a new phone | Share of codes used, per operator | Second supplier, [[FarmPulse - RB-002 SMS Codes Not Delivered\|RB-002]] |
| Someone takes over the number (SIM swap, recycled number) | They see the farm | Notice on the other phones | End the other session, optional PIN, device list |
| The answer with the new token is lost | None, with the rule of 4.3 | Count of old tokens used | The old token works until the new one is used |
| A removed phone stays offline | It keeps the old data | Last contact in the device list | Encrypted database; the app explains the limit |
| A new field is not classed as money | The build stops | Test | Nothing is sent if it is not listed |
| A query forgets the organization | Empty screen, no leak | Error, test | Row-level security |
| A total forgets a private activity | The total is lower and says so | Calculation cases | The second database rule |
| The owner loses phone and number | No access to the farm | They call | Open question 2 |
| An agent invents records | False history | SMS to the farmer | Two names, stop, cooperative reports |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Way to sign in | SMS code · password · outside service | SMS code: [[FP-ADR-017 - Sign in with a phone number and an SMS code\|ADR-017]] |
| Token engine | OpenIddict with ASP.NET Core Identity · Keycloak · our own code | OpenIddict, proposed. Keycloak is one more server to run. Our own security code is the part where mistakes cost the most |
| Roles | Per membership · per user · rights one by one | Per membership: [[FP-ADR-018 - Roles per organization, with money hidden from workers\|ADR-018]] |
| Private activity | **A private holder on the batch** · a second organization for the family member · a second farm | On the batch. A second organization would separate the animals, the stock and the houses that the family really shares, and the owner would not see a disease there. It stays the right answer for a fully separate business |
| Agents | Member of the farm · grant to the cooperative | Member. The agent is a person who writes, the farmer can name and remove them |
| Help from support | Consent and read-only · impersonation | Consent |
| Web view of the farm | Same rights as the phone, own session · a separate set of web roles | Same rights. Two sets would differ one day |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Two locks for each reading: the application and the database. Fresh code for export, deletion, a new owner and a new number. Tokens in the phone's secure store. Risks T1 to T15 and T23 of the [[FarmPulse - Threat Model]] |
| Privacy | One purpose for each consent. Outsiders leave a trace that the owner can read. Private activities are respected by every output |
| Reliability | Signing in is rare. Nothing in this document is needed to record offline |
| Observability | Codes sent and used per operator, refused sign-ins, old tokens used, grants and support accesses opened. Never a phone number |
| Cost | Each sign-in costs an SMS. Limits for each number and for each day |
| Accessibility and localization | Six large digits, filled automatically on Android when possible. Roles explained in simple words: "can record, does not see money" |

## 8. Testing and rollout

| Test | Proves |
| --- | --- |
| Organizations A and B, every route, every kind of record | NFR-011 ([[FP-119]]) |
| Every role against every permission, from one table that is also this document's source | 4.7 |
| Read the database of a worker's phone after a full sync | FR-006 ([[FP-184]]) |
| Read the owner's phone when a private activity exists: no amount, and a notice in the totals | FR-117 ([[FP-255]]) |
| The same batch on the phone, the web, in an export and through a grant | One rule everywhere |
| Cut the network between the token and the answer | 4.3 |
| Restore an old backup, then look for a deleted farm | NFR-015 |

**Order:** M0 sign-in, devices, farms, separation, consent, export. M3 members, roles, private activity, profiles, agents, vets, web view, console, support, audit page. M4 grants. M6 own roles, API keys, company sign-in. Each permission exists from M0, so that M3 adds people and not a new model.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Is the SMS code enough on a new phone, or is an optional PIN added? Same question in the [[FarmPulse - Threat Model]] | Aniki | M0, [[FP-116]] |
| 2 | How does a farmer who lost both phone and number get the farm back, without helping a thief? | Aniki | M0, [[FP-116]] |
| 3 | Are the six extra rights of a Manager the right ones, and are their names clear? | Aniki, after asking the farmers | M3, [[FP-258]] |
| 4 | In a private activity, may the others see the number of animals, the deaths and the treatments? | Farmer, with the family | M3, [[FP-255]] |
| 5 | Who is responsible for the records of a private activity, and how long are they kept when the holder leaves? | Lawyer | M3, [[FP-255]] |
| 6 | Are 30 days enough before a phone must sign in again? Some farms stay offline for weeks | Aniki, after asking the farmers | M0, [[FP-117]] |
| 7 | May a farmer without a phone agree in front of a witness? | Lawyer | M3, [[FP-186]] |
| 8 | Is the web view read-only at first, as [[FP-253]] proposes? | Aniki | M3, [[FP-253]] |
| 9 | Second factor for administrators: an app with codes or a passkey? | Aniki | M3, [[FP-192]] |
| 10 | Is 5 years right for the audit log? | Lawyer | M0 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers: fixed rights and extra rights for a Manager, pay hidden from workers, sign-in code by another channel |
