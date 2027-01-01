---
type: runbook
project: "[[FarmPulse]]"
id: RB-001
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, runbook]
---
# FarmPulse - RB-001 Sync Backlog Growing

| | |
| --- | --- |
| **Severity** | SEV-2 if many farms; SEV-3 for one farm; SEV-1 as soon as a record is lost or doubled |
| **Process** | [[FarmPulse - Incident Response]] |
| **Design** | [[FarmPulse - DD-003 Offline Sync\|DD-003]] |
| **Last tested** | Not yet: nothing is built |

> Commands and dashboards do not exist yet. Each line marked **To add** must be completed by the story named there, before the pilot.

## When to use
- SLO-1 or SLO-2 alert, or a check value that differs between a phone and the server (DUR-2)
- The number of changes waiting in the server's job table keeps rising
- A farmer says "it is not sent", or sees different numbers on two phones

Not an incident: a farm that simply has no network. Its phone keeps everything.

## Diagnose
1. **One farm or many?** Count the farms with errors in the last hour. *To add: the view by farm ([[FP-105]])*
2. **On the phone or on the server?** Changes that never arrive point to the connection, the session or the app version. Changes that arrive but are not applied point to the server
3. **For one farm, ask the farmer:** how many changes are shown as waiting, since when, and what message appears. The screen comes from [[FP-127]]
4. **For many farms, check in this order:**
   1. Is the API answering from outside?
   2. Did a release or a new pack go out shortly before?
   3. Is the database full, slow or blocked? *To add: where to look ([[FP-104]], [[FP-105]])*
   4. Is the job worker running? How old is its oldest job? *To add ([[FP-105]])*
5. **Is one change blocking all the others?** Look for the same change refused again and again
6. **Are changes refused?** Read the reason. A wrong rule on the server is our error, not the farmer's
7. **Are the numbers different?** Compare the list of movements on both sides, not the totals

## Mitigate
1. Protect the phones first: the farmer does not uninstall, clear data, sign out or change phone
2. A recent release is the likely cause: go back to the previous one. *To add: the steps ([[FP-104]])*
3. A wrong pack or setting: withdraw that version ([[FP-112]])
4. One change blocks the rest: set it aside with its reason so that the others pass. **Never delete it.** It is shown to the user and corrected later ([[FP-128]])
5. The server is overloaded: make the phones wait longer between attempts. Do not raise limits without looking at the database
6. An expired session: the farmer signs in again. If the code does not arrive, use [[FarmPulse - RB-002 SMS Codes Not Delivered|RB-002]]
7. The database itself is damaged: stop here and use [[FarmPulse - RB-003 Restore the Database|RB-003]]
8. If it will last more than a few hours, send the "sync problem" message of the [[FarmPulse - Incident Response#5. Communication templates|Incident Response]]

## Verify and close
- The oldest waiting change is less than 15 minutes old on phones that have a connection
- For each affected farm: changes created on the phone = changes confirmed by the server, and each one counts once
- The live count, the cost and the money owed are the same on both sides
- Changes that were set aside are resolved one by one, with the farmer

## After
Record the timeline in the incident note; postmortem if SEV-1/2; follow-ups become stories. Add the case to the simulated phones of [[FP-130]], so that it cannot return unseen.
