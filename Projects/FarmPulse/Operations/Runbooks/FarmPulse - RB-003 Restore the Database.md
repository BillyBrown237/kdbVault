---
type: runbook
project: "[[FarmPulse]]"
id: RB-003
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, runbook]
---
# FarmPulse - RB-003 Restore the Database

| | |
| --- | --- |
| **Severity** | SEV-1 |
| **Process** | [[FarmPulse - Incident Response]] |
| **Targets** | At most 15 minutes of data lost on the server, service back in 4 hours (NFR-007) |
| **Last tested** | Not yet: nothing is built. First exercise in [[FP-104]], then at least every 30 days during the pilot |

> Hosting is not chosen ([[FP-ADR-023 - Hosting for the pilot|ADR-023]]), so no command can be written. Each line marked **To add** must be completed by [[FP-104]].

## When to use
- The database is lost, will not start, or contains damaged data
- Data was deleted or changed by mistake for many farms
- As an exercise

**Do not restore for a single farm.** Its records are also on its phones, and a restore takes every farm back in time. Repair one farm with normal corrections.

## Diagnose
1. What is wrong, since when, and for which farms? Write the time of the last moment that was certainly good
2. Is it the data, or only the server? A server that does not start may only need a restart or a new machine
3. Is the newest backup usable, and how old is it? *To add: where backups are and how to read their date*
4. Could the cause still be active, for example a faulty release or a leaked key? Stop it first, or the restored data will be damaged again

## Mitigate
1. **Close sync**, so that no phone sends to a database that will be replaced. Farmers keep recording. *To add: how*
2. Tell the farmers: "sync problem" message of the [[FarmPulse - Incident Response#5. Communication templates|Incident Response]]
3. **Keep the damaged database.** It may hold the last minutes, and it is the proof
4. Stop the background jobs, so that no old SMS, message or payment request is sent twice
5. Restore to the chosen moment **beside** the old database, never over it. *To add: the steps*
6. Check before opening:
   - The row-level security rules are present, and the application's account cannot bypass them
   - The number of farms and records is close to the last known values
   - Three farms give the expected live count and money owed
   - The photos that the records name still exist
7. **Delete again** the accounts that were deleted after the restored moment. Their list is kept outside the database. *To add: where ([[FP-122]])*
8. Mark payments and messages that were already sent, before restarting the jobs (from M3: ask the Mobile Money provider for each payment of that period)
9. **Replace the server epoch before opening sync**, then connect the API to the restored database. The epoch tells the phones that the server went back in time, so that they send their last 30 days again ([[FarmPulse - DD-003 Offline Sync#4.17 When the server is restored from a backup|DD-003, section 4.17]]). If this step is forgotten, the phones believe that the lost changes are safe, and they disappear silently. *To add: how*
10. Open to one test phone, then one farm, then everyone

## Verify and close
- One phone was seen sending its last 30 days again
- Every phone that has returned shows the same number of confirmed changes as the server
- The time between the accident and the last recovered record is known: it is the real data loss, to compare with 15 minutes
- The time to return is known, to compare with 4 hours
- A new backup has run and is readable
- Farms whose phone has not returned yet are on a list, and someone calls them

## After
Record the timeline in the incident note; postmortem if SEV-1/2; follow-ups become stories. After an exercise, write here the date, the time it took and what was missing.
