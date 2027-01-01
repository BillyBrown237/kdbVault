---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-003"
---
# FarmPulse - DD-003 Offline Sync

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-060, FR-061, FR-062, FR-063, NFR-004, NFR-005, NFR-009, NFR-019 in [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FP-ADR-007 - Sync by change log and movements, never totals\|FP-ADR-007]] · [[FP-ADR-016 - Two dates on every record\|FP-ADR-016]] · [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008]] · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] |

## 1. Context and scope

A farmer records deaths inside a chicken house where there is often no signal. So every record is born on the phone, and the server hears about it later: a minute later, or three weeks later. This document describes how records travel from the phone to the server and back, without losing one and without counting one twice.

**What changed since the 2026 documents.** The February design sent whole records, let the last one win, and used the phone's clock as the sync position. Two people who recorded deaths on the same day could erase each other, and a wrong clock could hide records for ever. The July design replaced this with a change log, movements and a position given by the server. FarmPulse keeps July's design ([[FP-ADR-007 - Sync by change log and movements, never totals|FP-ADR-007]]). This document adds the details needed to build it. The details are proposals until Aniki approves this document.

**In scope:** the change log, the push and pull contracts, the server sequence, conflicts, backdated records, photos, a new phone, pack delivery, clock errors, limits, and the simulator that tests all this.

**Elsewhere:** who may see which field ([[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]]), the rules of each record ([[FarmPulse - DD-004 Broiler Batches|DD-004]], [[FarmPulse - DD-005 Pig Breeding and Litters|DD-005]], [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]), the phone database and the screens ([[FarmPulse - DD-008 Mobile App and User Experience|DD-008]]), the server modules ([[FarmPulse - DD-001 System Architecture|DD-001]]), HTTP conventions ([[FarmPulse - API Style Guide|API Style Guide]]).

**Two words used only here.** An *operation* is one thing the farmer did: record 3 deaths, sell 400 birds, correct a record. A *change* is one line of the change log. An operation holds one or more changes that succeed or fail together.

## 2. Goals and non-goals
**Goals**
- A record saved on the phone is never lost by sync, whatever the network, the server or the app does.
- A change sent twice, or ten times, counts once.
- All phones and the server end with the same figures, whatever the order in which they met.
- A worker's phone never receives a money field.
- A week of normal work syncs in under 30 seconds on a slow network.
- What the app cannot decide is shown to a person, and nothing is dropped in silence.

**Non-goals**
- Live collaboration. Seeing a colleague's record a few minutes or days later is fine.
- Direct exchange between two phones without the server.
- Automatic detection that two people recorded the same dead birds. The app gives a hint and a person decides.
- Offline changes to members, roles, consent or subscription. Those screens need the internet.

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-003, NFR-009 | Saving needs only the phone. An expired session pauses sync and nothing else (section 4.13) |
| FR-006 | The server removes money before it answers a pull, so a worker's phone never holds it (section 4.5) |
| FR-008 | Each operation names its author and, for an agent, the farmer it was recorded for |
| FR-015 | Packs have their own versions and are downloaded apart from records (section 4.12) |
| FR-021, FR-022 | Event date and entry date travel together; sync order uses neither (section 4.8) |
| FR-023 | A correction is a void plus a new record; both stay in the history |
| FR-060 | Push and pull run by themselves, and every record shows its state (sections 4.2 and 4.14) |
| FR-061 | Flagged, held and rejected operations go to a review list (section 4.9) |
| FR-062 | Photos have their own queue and never delay records (section 4.10) |
| FR-063 | A new phone receives a copy of the farm as it is now, then the changes since (section 4.11) |
| NFR-004, NFR-019 | Small compressed requests with a budget for 2G (section 4.14) |
| NFR-007 | Phones refill the last minutes lost by a restored server (section 4.17) |
| NFR-005 | The position in the log is an index, so a pull costs the size of what is new, not of the farm |
| NFR-011 | Every sync table carries the organization and is covered by row-level security |

## 4. Design

### 4.1 Overview

```mermaid
flowchart LR
  subgraph Phone
    UI[Screen] -->|one local transaction| REC[(Records)]
    UI -->|same transaction| LOG[(Change log)]
    ENG[Sync engine] --- LOG
    ENG --- REC
    PQ[(Photo queue)]
  end
  subgraph Server
    API[Sync module] --> OWN[Module that owns the record]
    OWN --> DB[(Records, one schema per module)]
    API --> CH[(Changes, numbered per organization)]
    API --> REV[(Review list)]
  end
  LOG -->|push| API
  CH -->|pull, filtered by access| ENG
  PQ -->|photo parts| FS[(File storage)]
  CDN[(Published packs)] -->|versioned files| Phone
```

Saving writes the record and its line in the change log **in one database transaction**. Either both exist or neither does. This is the base of the promise "no lost record".

**Stored on the phone**

| Table | Holds |
| --- | --- |
| Records (one table per kind) | The current state, plus the sequence of the last server change applied to each field |
| `change_log` | Every operation made on this phone: IDs, author, event date, entry date, changes, state, last answer of the server. Operations already sent are kept for 30 more days (section 4.17) |
| `sync_state` | Per organization: cursor, access version, last successful sync, difference between the phone clock and the server clock |
| `photo_queue` | Photos waiting, with their progress |
| `review_items` | What needs a person |

**Stored on the server**, in the schema of the Sync module

| Table | Key | Holds |
| --- | --- | --- |
| `organization_sequence` | organization | The last number given |
| `changes` | organization + sequence; change ID unique within the organization | The full log: record, action, fields, author, device, both dates, time received, format version |
| `operation_results` | organization + operation ID | The answer given, so that the same answer is given again |
| `review_items` | organization + ID | Flagged and held operations, and who settled them |

The server log is also the history that the farmer and the audit read. It is kept as long as the farm's data is kept.

### 4.2 Life of an operation on the phone

```mermaid
stateDiagram-v2
  [*] --> Waiting: saved
  Waiting --> Sending: network and valid session
  Sending --> Waiting: no answer, sent again with the same IDs
  Sending --> Synced: applied
  Sending --> Attention: flagged, held or rejected
  Waiting --> Attention: depends on an operation that was not applied
  Attention --> Waiting: corrected or sent again by the user
  Attention --> Synced: settled
  Synced --> [*]
```

The screen shows only what matters to the farmer ([[FP-127]]): *to send*, *sending*, *all sent*, *to check*. A record counts in the figures of the phone from the moment it is saved, until the server answers that it is held or rejected. Such a record stays visible, marked "not counted".

Operations are sent in the order they were made. One phone belongs to one sequence of work, so a batch is always created before its first deaths.

### 4.3 One address, two parts: send and receive

`POST /v1/organizations/{organizationId}/sync`

One request sends the waiting operations (push) and returns what is new for this member (pull). On 2G, each extra request costs a long wait, so a normal sync is one request. To receive more pages, or only to look for news, the phone sends an empty list of operations.

Request: one person records 3 deaths on 12/04/2027 (IDs shortened).

```json
{
  "deviceId": "0196-d1",
  "deviceTime": "2027-04-12T17:05:10Z",
  "cursor": "opaque text",
  "limit": 500,
  "operations": [
    {
      "operationId": "0196-a7",
      "onBehalfOfId": null,
      "eventDate": "2027-04-12",
      "enteredAt": "2027-04-12T17:04:58Z",
      "changes": [
        {
          "changeId": "0196-c9",
          "recordType": "movement",
          "recordId": "0196-r4",
          "action": "create",
          "formatVersion": 1,
          "fields": { "cycleId": "0196-b7", "kind": "death", "quantity": 3 }
        }
      ]
    }
  ]
}
```

- **The author comes from the session, never from the message.** On a shared phone, each profile pushes with its own session. `onBehalfOfId` is used by an agent (M3) and is checked on the server.
- **Actions** are `create`, `set` (only the fields that changed) and `void`. Nothing is deleted.
- **A correction** is one operation with a `void` of the old record and a `create` of the new one, which names the record it replaces.
- **A sale** is one operation: the movement that lowers the count, the sale itself, and the payment if there is one.
- The answer is `200` as soon as the request can be read. An operation that fails does not stop the others. Each one has its own result:

| Result | Meaning | What the phone does |
| --- | --- | --- |
| `applied` | Done, with its sequence numbers. Final | Marks it *Sent* |
| `flagged` | Done and counted, but something is impossible or doubtful | Marks it *Sent* and *To check* |
| `held` | Stored, not counted, until a person decides | Marks it *To check* |
| `rejected` | Not applied, with an error code | Marks it *To check*, explains, offers to correct |
| `waiting` | Not tried, because a record it depends on has not reached the server, from this phone or from another one | Keeps it, sends it again at the next sync |
| `error` | Unexpected failure of the server for this operation only | Keeps it, sends it again later |

`applied`, `flagged` and `held` are stored on the server, so the phone stops sending them. If it sends a `rejected` or `error` operation again, the server examines it again.

### 4.4 Server sequence

For each operation, the server:

1. opens one database transaction and sets the organization for row-level security;
2. locks the organization's row in `organization_sequence`;
3. looks for the operation ID. If it was already applied, it returns the stored answer and stops;
4. checks the author's access, and converts an old format version to the current one;
5. asks the owning module to check and write the records, with the same rules as the phone ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp|FP-ADR-021]]);
6. gives the next numbers to the changes, writes them in the log, and saves the events for background work ([[FP-ADR-019 - Background work through a database outbox|FP-ADR-019]]);
7. commits.

**Why the lock comes first.** A normal database sequence gives numbers before the transactions finish. Number 105 can become visible while 104 is still being written. A phone that pulls at that moment would move its cursor to 105 and never see 104. With the lock, numbers become visible in order and without gaps. The lock also makes two phones of the same farm take turns, so the check "are there enough birds?" sees the other phone's record. Only one organization waits, never the others.

**Every writer uses the same path.** A change made in the web console, by a background job, by USSD or through the public API takes a number from the same counter. Otherwise phones would never learn about it.

### 4.5 The answer, and who may see what

```json
{
  "results": [{ "operationId": "0196-a7", "result": "applied", "sequences": [1841] }],
  "changes": [],
  "nextCursor": "opaque text",
  "hasMore": false,
  "serverTime": "2027-04-12T17:05:12Z",
  "serverEpoch": "7f3a",
  "packsVersion": "cm-2027-04-02"
}
```

- The operations are handled first, then the server reads the log after the cursor, applies the access rules of this member **as they are now**, and returns what remains. Farms the member does not belong to are left out. Money fields are removed. A change with no visible field left is not sent.
- **`nextCursor` is the last number read, not the last number sent.** Otherwise a worker on a farm with many sales would read the same hidden changes again each time.
- A page never cuts an operation in two, so a phone never shows half a sale.
- A change made by the same phone comes back as a short confirmation without its fields, unless the server changed something.
- **Money is checked for each record, not only by role.** A private activity of a family member (FR-117, M3) sends its counts to the farm and its amounts only to the people chosen by its owner.
- The live count needs no money. A worker receives the movement "400 left, sold" and never the buyer, the price or the sale record.
- The cursor is an opaque text. It contains the organization, the sequence, the member's **access version** and the **server epoch** (section 4.17).

**When access changes** (a new role, an extra right, one more farm), the server raises the access version. The next request still handles the operations, but returns `reset: "access_changed"` instead of changes. The phone downloads a fresh copy of what the member may now see (section 4.11), and deletes the old copy. Its waiting operations are kept and shown on top of the fresh copy. One rule serves both directions: a promoted worker receives the older money records, and a former manager no longer has them on the phone.

### 4.6 One sync, from start to end

```mermaid
sequenceDiagram
  participant P as Phone
  participant S as Sync module
  participant M as Owning module
  participant D as PostgreSQL
  P->>S: waiting operations, oldest first, and cursor 1840
  loop each operation
    S->>D: begin, lock the organization's counter
    S->>M: check and write
    M->>D: records
    S->>D: numbered changes, commit
  end
  S->>D: read the log after 1840, filter for this member
  S-->>P: one result per operation, changes 1841 to 1852, next cursor
  P->>P: save results, changes and cursor in one transaction
  P->>P: calculate again what is touched: count, alerts, reminders
  opt more pages
    P->>S: no operation, cursor 1852
    S-->>P: next changes
  end
```

The answer can be lost after the server has saved. The phone then sends the same IDs again:

```mermaid
sequenceDiagram
  participant P as Phone
  participant S as Server
  P->>S: operation A7
  S->>S: applied, number 1841
  S--xP: answer lost, no signal
  P->>S: operation A7 again, an hour later
  S->>S: A7 already applied
  S-->>P: applied, number 1841
```

**Applying a page on the phone.** Changes are applied in sequence order. Applying the same change twice has no effect. For a field that has a change still waiting on this phone, the phone keeps showing its own value and stores the server's value under it. When its own change is applied, it has the highest number, so every phone ends with the same value.

### 4.7 Conflict policy

| Kind of record | When two people act | Example |
| --- | --- | --- |
| Movements: deaths, birds sold, home use, given away, lost, moved, isolated, returned, recount | Both count | One phone has 3 deaths, the other 2. The day shows 5, with both names |
| Feed and stock | Movements only. The stock is never sent as a figure | 2 bags given on one phone, 1 on the other: 3 bags left the stock |
| Money: sales, payments, expenses, purchases | Both are kept. Never edited, only voided and replaced | Two payments of 100,000 on the same sale are two payments. If they exceed the price, the sale is flagged |
| Names and other attributes | Field by field. The last one received by the server wins; both values stay in the history, and nobody is asked | One renames the batch, the other changes its building: both are kept |
| Settings and the plan of treatments | Same as attributes | |
| Records that can exist only once: "no deaths" for a day, the salary of a month | The ID is made from what it describes, so both phones create the same record. The second changes nothing, or merges field by field | Two phones confirm the May salary: one expense |
| Weights and notes | Both are kept | Two sample weighings on the same day |
| "No deaths today" and a death on the same day | The death wins. The mark stays in the history | |
| The same planned treatment marked as given twice | Both are kept, flagged | "Given twice, or recorded twice?" |
| The same record corrected on two phones | The first correction received counts. The second is **held** | 5 deaths corrected to 3 on one phone and to 4 on the other. Adding both would give 7, which nobody meant |
| One undoes a record that the other corrects or pays | The first received counts. The second is held, or flagged if it is money received | A payment for a sale that someone else undid |
| Splits, merges, transfers | Applied in server order. The cost that follows the animals is calculated again by the server | [[FP-ADR-012 - Costs follow the animals on split, merge and transfer\|FP-ADR-012]] |
| A record for a batch that was closed meanwhile | Accepted, and the batch is flagged if animals are left or missing | |
| Any result with fewer than zero animals on any day | Both count, flagged | 410 live; one phone sells 410, the other records 2 deaths |
| Members, roles, consent, subscription | Made online only, so no conflict | |

**The same dead birds recorded twice.** The app cannot know that two people counted the same birds, so both records count. The protection is on the form: it shows what is already recorded for that day before the person types ([[FP-133]]). A correction fixes the rest.

### 4.8 Backdated records

- The event date says when it happened. The entry date says when it was typed. The server adds the time it received the record. Only the sequence decides the order of sync, so a record about last Tuesday reaches every phone like any other.
- When a page brings a record with an earlier event date, the phone and the server calculate again everything that depends on that date, from that date on: the count of each day, feed cost, the death alert, the safe-to-sell date, the reminders. The rules are in [[FarmPulse - DD-004 Broiler Batches|DD-004]] and [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]].
- A late record can switch on an alert about a past day. The alert says so: "On 9 and 10 April, 6 birds died each day."
- An alert has no random ID. It is identified by its batch, its rule and its first day, so two phones that calculate it show one alert, not two.

### 4.9 Flagged, held and rejected operations

The review list ([[FP-128]]) shows each case in plain words, with who recorded what and when, and two or three large choices.

| Case | Code | Choices offered |
| --- | --- | --- |
| More exits than animals | `count.below_zero` | See the records of these days, correct one, or record a recount |
| Two corrections of the same record | `record.corrected_twice` | Keep the first, keep the second, enter another value |
| Same treatment given twice | `treatment.recorded_twice` | It was given twice, or undo one |
| Payment for an undone sale | `payment.sale_voided` | Restore the sale, move the payment to another sale, undo the payment |
| Event date in the future | `record.event_date_in_future` | Correct the date |
| Not allowed any more | `access.denied` | Ask the owner. The record stays visible on the phone |
| Record sent by a person who has left the farm | `access.membership_ended` | The owner accepts or refuses it |

Settling a case is itself an operation, so the decision reaches all phones and stays in the history. Until it is settled, the batch shows "to check". A flagged case never blocks recording or selling.

### 4.10 Photos

1. The phone shrinks the photo (proposed: longest side 1,280 pixels, at most 300 KB; [[FP-164]] tests it with real receipts), removes the location stored in the file, encrypts it, and puts it in `photo_queue`.
2. The record syncs at once with the photo's ID, size and fingerprint. Other phones show "photo on its way".
3. The photo goes up in parts of 256 KB. After a cut it continues from the last part received. By default it waits for Wi-Fi; the farmer can allow mobile data.
4. The server checks the fingerprint, the type and the size, rebuilds the image, and marks the photo as complete.
5. Other phones download a small version when someone opens the record, and the large one only on demand.

A photo of a receipt is money information and follows the same access rule. How parts are stored depends on the hosting ([[FP-ADR-023 - Hosting for the pilot|FP-ADR-023]]) and is settled in [[FP-164]].

### 4.11 A new phone

```mermaid
sequenceDiagram
  participant N as New phone
  participant S as Server
  N->>S: sign in with phone number and SMS code
  S-->>N: session, list of organizations
  N->>S: snapshot, first page
  S-->>N: start sequence 1852, records 1 to 500
  loop until the last page
    N->>S: next page
    S-->>N: records as they are now
  end
  N->>S: changes after 1852
  S-->>N: what changed during the download
  N->>N: open the farm
```

- `GET /v1/organizations/{organizationId}/sync/snapshot` returns the records as they are now, filtered like any answer. Running batches come first, so the farmer can work before the rest arrives.
- The farm may change during the download. The start sequence is taken **before** the first page, and the phone then pulls everything after it. A record seen twice has no effect.
- The download continues where it stopped after a cut.
- **The limit:** records that the old phone never sent are not on the server and cannot come back. So the app shows how many records wait and since when, and warns when the oldest has waited too long (proposed: 3 days).
- The old phone keeps working until the farmer removes it ([[FP-121]]). Before the removal, the app shows when that phone last synced and how many records it still held then: later records exist only on that phone.
- Phone-maker backups are not used: the database key stays in the old phone's secure storage, so a copied file could not be opened ([[FarmPulse - DD-008 Mobile App and User Experience|DD-008]]).

### 4.12 Packs and settings

- Activity packs and country packs are published files with a version. They never change once published ([[FarmPulse - DD-002 Production Engine and Packs|DD-002]]).
- The app is installed with the Cameroon pack and the packs of its milestone, so it works before its first sync.
- Each answer carries `packsVersion`. If it is new to the phone, the phone downloads the list, then only the packs that changed, and checks before use that FarmPulse published them (signature) and that they arrived complete (fingerprint).
- A pack that this version of the app cannot read is ignored. The phone keeps the last good one and suggests an update.
- Farm settings are normal records and sync field by field.

### 4.13 Sessions, members and devices

- The access token lasts 24 hours and the refresh token 30 days ([[FP-ADR-017 - Sign in with a phone number and an SMS code|FP-ADR-017]]). When both have expired, sync pauses. Recording goes on, and a quiet message says "Sign in to send your 14 records".
- After a new code, the same person's waiting operations are sent. If another person signs in on this phone, the first person's operations stay on the phone under their name and are never sent under someone else's.
- **Signing out** with waiting operations is allowed after a clear warning, and does not delete them.
- **A member who was removed** may have recorded things before they knew. Their operations are `held` for the owner, because the phone's clock cannot prove when they were typed. Once they have arrived, the farm's data is deleted from their phone ([[FP-183]], M3).
- **A device removed by the owner** (lost or stolen) can neither send nor receive. At its next contact, it deletes the farm's data, including what was never sent. This is why the removal screen warns first.

### 4.14 When sync runs, and how much it sends

| Trigger | Android | iPhone |
| --- | --- | --- |
| The app opens, or the network returns while it is open | Yes | Yes |
| A record is saved with a network | After 10 seconds, to group several records | Same |
| The user taps "Send now" on the sync page | Yes | Yes |
| The app is closed | WorkManager, when there is a network | Background refresh, at a time the system chooses |
| Something changed on the server | A silent push message, as a hint only | Same |

Background sync is a bonus, never a promise. Android may cut the network of an app that is rarely opened, and allows one short work session a day after 8 days without use ([App Standby Buckets](https://developer.android.com/topic/performance/appstandby), read on 2027-01-01). On iPhone, the system decides the time and gives up to 30 seconds ([Apple](https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app), read on 2027-01-01). Opening the app always syncs.

| Limit (proposed) | Value |
| --- | --- |
| Operations in one request | 200 operations or 64 KB compressed, whichever comes first |
| Changes in one answer | 500 changes or 64 KB compressed |
| Largest request accepted | 1 MB after decompression, otherwise `413`; the phone then sends half |
| Retry after a failure | 30 seconds, doubled up to 1 hour, with a random part so that phones do not all return together |
| Format | JSON, compressed with gzip |

**Budget for a week.** The two limits of NFR-004 do not fit together on 2G: at 20 kbit/s, the speed assumed in the [[FarmPulse - Capacity Plan|Capacity Plan]], 30 seconds carry 75 KB. So 1 MB stays the largest size allowed, and **75 KB is the target for a normal week**. Estimate: 5 batches, 4 operations a day each, 7 days, so 140 operations of about 600 bytes: 84 KB, or roughly 20 KB once compressed. Both figures must be replaced by measurements in [[FP-126]] and during the pilot.

### 4.15 Wrong clocks

Phones with a flat battery can come back with the wrong year. Nothing in sync depends on the phone's clock, but the event date proposed on the screen does.

- Every answer carries `serverTime`. The phone stores the difference with its own clock and uses it to propose the right day.
- Without internet, the app is suspicious when the clock is earlier than the last record or than the day the app was built. It asks: "Your phone says 1 January 2015. What is today's date?"
- The server refuses an event date later than tomorrow in the farm's time zone. One day of tolerance covers a phone that runs a little fast around midnight.
- IDs contain the phone's time, but only to keep them grouped in the database. A wrong clock does not make two IDs equal.
- A very wrong clock can also make the secure connection fail, because certificates look expired. The app then says "Check the date of your phone" instead of "No internet".

### 4.16 Old versions of the app

A phone can stay offline for months with an old app. **The server never refuses an operation because its format is old**: it converts it on arrival. A published format is therefore never removed, only added to. In the other direction, an old app that receives a kind of record it does not know stores it untouched, and suggests an update.

### 4.17 When the server is restored from a backup

After a disaster, the server may have lost its last 15 minutes (NFR-007). The phones believe that the records of those minutes are safe. Without a special rule, they would disappear in silence.

- Each database has a **server epoch**, a random text. The restore procedure replaces it before sync is opened again ([[FarmPulse - RB-003 Restore the Database|RB-003]]).
- A phone that arrives with another epoch receives `reset: "server_restored"`.
- The phone then sends again every operation of its last 30 days. Those the server still has are recognized by their ID and change nothing. The others are applied.
- Finally it downloads a fresh copy (section 4.11), because the numbers given after the restored moment are used again for other changes.
- The records of a phone that never returns are lost for those minutes, unless another phone made them. Changes made in the web console or by other channels have no such copy.

### 4.18 Proof that nothing is missing

With each sync, the phone reports two things:

- how many operations it has created since it was installed, and how many have a final answer. The server compares with its own count (DUR-1 in the [[FarmPulse - SLOs and Error Budgets|SLOs]]);
- a check value for each running batch, made from its counts, and its money when the member may see it. The server calculates the same value at the same sequence (DUR-2).

A difference opens an alert with [[FarmPulse - RB-001 Sync Backlog Growing|RB-001]], and the phone downloads a fresh copy. It never deletes operations that wait.

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| The app is killed while saving | The record is there or not, never half | Simulator | Record and log line in one transaction; the "saved" message appears only after it |
| The answer is lost | None | Repeated operation IDs on the server | The same IDs are sent again; the stored answer is returned |
| The network drops while changes arrive | The sync continues later | Cursor unchanged | A page and its cursor are saved together |
| The server is down for hours | New records stay "On this phone" | Uptime check | Recording continues; retries with a random part avoid a rush when it returns |
| One operation makes the server fail each time | That record stays "To check", the others pass | Count of `error` results; [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001]] | One transaction per operation; an alert after several tries |
| Two phones sell the same birds | The count is shown "to check" | `count.below_zero` | Flagged, both records kept, a person decides |
| A change is skipped by the cursor | Two phones show different figures without a warning | Check values of section 4.18 | Numbers given under a lock; on a difference, the phone downloads a fresh copy |
| The server is restored to an earlier moment | One longer sync | `reset` in the answer | The phone sends its last 30 days again (section 4.17) |
| The member's role changes | One longer sync | `reset` in the answer | Fresh copy, old one deleted |
| A money field reaches a worker | Private figures seen | Test on every pull request | The server filters by an explicit list of allowed fields; an unlisted field is not sent |
| The phone is lost with waiting records | Those records are lost | The count of waiting records on the screen | Warning after 3 days; sync after each save |
| The session expired during a long offline period | Sync pauses | `401` | Recording continues; sign in again |
| The clock is wrong | The proposed date is wrong | Difference with `serverTime` | Question to the user; future dates refused |
| The phone has no space left | The record cannot be saved | Write error | A clear message; photos already sent are removed first |
| The database on the phone is damaged or its key is lost | The phone must be restored | Error when opening | Fresh copy from the server; records not sent are lost |
| A faulty pack is published | New batches use wrong defaults | Check before publication | Packs never change: a new version replaces it, and running batches keep theirs |
| Photos never leave | Records are complete, photos are missing | Age of the oldest photo waiting | Separate queue; the farmer can allow mobile data |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| How data travels | Whole records, last one wins · **Change log with movements** · A ready-made sync engine | Change log ([[FP-ADR-007 - Sync by change log and movements, never totals\|FP-ADR-007]]). Whole records lose deaths. A ready-made engine writes to the database directly and would bypass the farm rules and the money filter |
| Position in the log | Device timestamp · Server timestamp · **Sequence per organization** | A sequence. Clocks are wrong, and two changes can have the same time |
| Order of the numbers | Database sequence, with a safety delay before reading · **Counter locked per organization** | Locked counter: simple to prove, and one farm writes little. A delay only makes the fault rarer |
| Impossible counts after sync | Refuse the second one · **Accept and flag** | Accept and flag. Both events really happened; refusing one hides a fact |
| Access change | Calculate what to add and remove · **Download a fresh copy** | Fresh copy. Rare event, one tested path, and no forgotten money field |
| Format | **JSON with gzip** · A binary format | JSON: easy to read when something fails, and the size fits the budget. To measure again during the pilot |
| One address or two | **One address that sends and receives** (July) · Two addresses (February) | One: fewer waits on 2G. Repeating the whole request is safe, because every operation has its ID |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Every call needs a session, a member and a device that is not removed. Row-level security on all sync tables. Limits on size and on the number of calls. Threats: [[FarmPulse - Threat Model]] |
| Privacy | The log holds personal data such as buyers' names. Account deletion must also clean the log, the review list and the photos ([[FarmPulse - Data Protection Impact Assessment]]) |
| Reliability | The phone works without the server. An operation leaves the waiting list only after an answer that says it is stored |
| Observability | Measures without personal data: age of the oldest waiting operation, results by type, number of flagged operations, size and duration of a sync, delay between entry and reception. Runbook [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001]] |
| Cost | Small requests. Photos are the large part of the traffic and wait for Wi-Fi by default |
| Accessibility and localization | Sync is shown with a word and an icon, never with a color alone. The server sends codes; the phone writes the sentence in French or English |

## 8. Testing and rollout

**The sync simulator** ([[FP-130]]) runs the real sync engine of the phone, without screens, as several virtual phones against the real API and a real PostgreSQL in a container. It plays random histories: save, correct, undo, sell, go offline, change role, change phone.

| Trouble it creates | Rule that must hold at the end |
| --- | --- |
| Lost answers, cut connections, repeated and delayed requests | No operation is applied twice |
| The app stops between any two steps | Every operation still in a log has a final result or is waiting. None has disappeared |
| Phones sync in any order | All phones with the same access show the same records and figures as the server |
| Clocks wrong by minutes or by years | The order of sync does not change; no event date in the future |
| Two people act on the same record | The live count equals the sum of the movements that count |
| A role changes in the middle | No money field is in a worker's database |
| The server is restored to an earlier moment | Every operation still on a phone is back on the server, once |
| An old app, an old format | Its operations are accepted |

Each run starts from a number that can be replayed. A history that fails is kept and becomes a permanent test. A short run is part of every pull request, a long one runs each night ([[FarmPulse - Test Strategy]]). Encryption is tested apart, on real devices ([[FP-123]]).

**Order of work.** Change log ([[FP-125]]), exchange ([[FP-126]]), simulator ([[FP-130]]), visible state ([[FP-127]]), new phone ([[FP-129]]), review list ([[FP-128]]). Photos come in M1 ([[FP-164]]). Sync is used from M0 by every feature, so it is the part that must be right first.

**Before the pilot:** one week in airplane mode on a low-end phone, then a sync measured on a 2G network.

**Going back.** The server can return to the previous version because formats are only added. The app keeps the log of waiting operations during an update, whatever the version.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Is a 30-day session long enough for farmers who stay offline for weeks? | Aniki | M0 |
| 2 | After how many days without sync should the app warn? 3 days is proposed | Aniki | M0 |
| 3 | Are photos of 1,280 pixels clear enough to read a receipt and to show a sick bird? | Farmer | M1 |
| 4 | What real speed do phones get at the pilot farms? It replaces the assumption of 20 kbit/s | Aniki | M1 |
| 5 | Should records from a removed member wait for the owner, as proposed? | Aniki | M3 |
| 6 | How long must the change log be kept after an account is closed? The audit keeps some actions for 5 years (February value) | Lawyer | M1 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
