---
type: process
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, process]
---
# FarmPulse - Incident Response

| | |
| --- | --- |
| **Status** | Draft; applies from the first pilot farmer |
| **Owner** | Aniki (incident commander by default) |
| **Related** | Runbooks in `Operations/Runbooks` · [[FarmPulse - Postmortem Template]] · [[FarmPulse - SLOs and Error Budgets\|SLOs]] |

## 1. Severity levels

| Severity | Definition | Examples | Response target |
| --- | --- | --- | --- |
| SEV-1 | Records lost, people or animals in danger, or confirmed breach | A record disappeared or counts twice · one farm's data shown to another · **a published pack gives a wrong dose or a waiting period that is too short** · a leaked key was used | Acknowledge 15 min when awake, otherwise on waking |
| SEV-2 | Major degradation or imminent SEV-1 | Nobody can sync · no SMS code arrives on one operator · a wrong profit or live count · backups have failed for a day · a phone lost with many changes not sent | Acknowledge 1 h when awake |
| SEV-3 | Partial outage with workaround | API down for a short time while phones keep working · photos not sent · one farm cannot sync · weather missing | Next working session |
| SEV-4 | Minor | A text not translated, a wrong icon | Backlog |

When in doubt, choose the higher level.

**No 24-hour service is promised.** One person runs FarmPulse. This is acceptable because the phones keep working without the server. A wrong number on the screen is therefore more urgent than a server that is down.

## 2. Roles
Incident commander · communicator · fixer (hats worn in that order when working alone).

When Aniki is not available, nobody replaces them today: see open question 1.

## 3. Lifecycle
Detect → triage (incident note in `Operations/Incidents/FarmPulse - YYYY-MM-DD - title.md`, created with `new_item.py incident`) → mitigate first → communicate → resolve → postmortem (SEV-1/2 or > 20% of an error budget) → follow-up stories.

```mermaid
flowchart LR
  D["Detect<br/>alert or a farmer's call"] --> T["Triage<br/>severity, incident note"]
  T --> P["Protect the records<br/>on the phones"]
  P --> M["Mitigate"]
  M --> C["Tell the farmers"]
  C --> R["Resolve and verify"]
  R --> L["Postmortem<br/>and stories"]
```

**Rules that protect the records, whatever the incident**

1. Never ask a farmer to uninstall the app, clear its data, sign out or change phone while changes are still waiting on it. That phone may hold the only copy
2. Never delete a refused change. Keep it, show it, understand it
3. Never correct a farm's figures directly in the database. Use a normal correction, so that the history shows it
4. Ask the farmer to keep the notebook up to date until the incident is closed

**If a pack is wrong (dose or waiting period):** withdraw the version, publish the corrected one, then call every farmer who used that medicine. Do not wait for their next sync. List the batches already sold, and ask a vet what to tell the buyers.

**If data has leaked**

1. Stop the leak: end the sessions, replace the key, close the access
2. Keep the proof: logs, times, what was read, whose data
3. Tell the people concerned and the authority **without delay**. The law gives no number of hours: Article 22, in the [[FarmPulse - Data Protection Impact Assessment#What the law says|DPIA]]
4. Buyers and workers are people concerned too, even without an account

## 4. Status page
**During the pilot:** no status page. Aniki calls or visits each farmer: they are few.

**Before new farmers can join freely (M3):** a simple page hosted away from the main server, in French and English, updated by Aniki. Where: to decide in [[FP-192]]. The app also shows a short notice when the server answers again.

## 5. Communication templates
Short, no technical word, and always the same four points: what happens, what to do, whether the data is safe, when the next news comes. Say only what has been checked.

**Sync or server problem**

> FR : « Bonjour. FarmPulse n'envoie pas les données en ce moment. Continuez à noter comme d'habitude : tout reste dans votre téléphone. Ne supprimez pas l'application. Je vous redonne des nouvelles à {heure}. »
>
> EN: "Hello. FarmPulse is not sending data at the moment. Keep recording as usual: everything stays on your phone. Do not delete the app. I will give you news at {time}."

**A wrong number was shown**

> FR : « Bonjour. Le {chiffre} affiché pour votre lot {nom} était faux depuis le {date}. Le bon chiffre est {valeur}. L'erreur vient de l'application, pas de vous. L'avez-vous utilisé pour vendre ou pour soigner ? »
>
> EN: "Hello. The {figure} shown for your batch {name} was wrong since {date}. The right figure is {value}. The mistake is in the app, not yours. Did you use it to sell or to treat your birds?"

**Data seen by someone else** (have a lawyer check it before the pilot)

> FR : « Bonjour. Le {date}, {qui ou combien de personnes} a pu voir {quelles données} de votre ferme. C'est arrêté depuis {heure}. Voici ce que nous avons fait : {action}. Voici ce que vous pouvez faire : {conseil}. Vous pouvez m'appeler au {numéro}. »
>
> EN: "Hello. On {date}, {who or how many people} could see {which data} from your farm. It was stopped at {time}. This is what we did: {action}. This is what you can do: {advice}. You can call me at {number}."

**End of an incident**

> FR : « C'est réparé depuis {heure}. Ouvrez l'application avec du réseau et vérifiez que tout est marqué envoyé. Si un chiffre vous étonne, appelez-moi. »
>
> EN: "It has been repaired since {time}. Open the app with a connection and check that everything is marked as sent. If a figure surprises you, call me."

## 6. Runbooks

| Runbook | Alert or symptom |
| --- | --- |
| [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001]] | Changes stay on the phones, sync errors, two different results |
| [[FarmPulse - RB-002 SMS Codes Not Delivered\|RB-002]] | Farmers do not receive the code, SMS cost jumps |
| [[FarmPulse - RB-003 Restore the Database\|RB-003]] | Data lost or damaged on the server, backup missing |
| [[FarmPulse - RB-004 Mobile Money Callbacks Failing\|RB-004]] | Subscription paid but not shown (M3) |

**Missing, to create with `new_item.py runbook` before the pilot:** failed release or API unreachable · leaked key or data breach · wrong pack published · lost phone with changes not sent. Until then, section 3 gives the first steps.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Who can act if Aniki is ill or travelling? At least: one trusted person who knows where the access is kept and can call the farmers | Aniki | M1, [[FP-168]] |
| 2 | How do the pilot farmers prefer to be told: call, SMS or WhatsApp? | Farmer | M1, [[FP-168]] |
| 3 | Who must be told about a breach while the authority does not exist? | Lawyer | M1, before [[FP-168]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
