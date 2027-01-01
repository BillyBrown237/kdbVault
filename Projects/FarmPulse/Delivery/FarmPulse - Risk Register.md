---
type: risk-register
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, risk-register]
---
# FarmPulse - Risk Register

| | |
| --- | --- |
| **Status** | Draft; the scores are first judgements by Claude, for Aniki to correct |
| **Owner** | Aniki |
| **Review** | Monthly and at each milestone exit |
| **Scale** | Likelihood and impact 1–5; score = L × I; ≥ 15 critical |

29 risks, of which 7 are critical. They merge the February 2026 documents, the July 2026 architecture and the decisions of 2027-01-01. Attacks and misuse are detailed in the [[FarmPulse - Threat Model]], and harm to people in the [[FarmPulse - Data Protection Impact Assessment|DPIA]].

| ID | Risk | L | I | Score | Mitigation | Early warning | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **Very large scope for one developer.** 778 points; the [[FarmPulse - Roadmap\|Roadmap]] estimates 87 to 304 weeks depending on the hours per week | 5 | 4 | **20** | Nothing is dropped, but the order is strict. Each milestone ships something a farmer uses. Must stories first. The pilot comes before M2. Measure the first ten stories and recalculate | More than 3 hours per point on the first ten stories; M1 stories wait for "just one more" general feature | Open |
| R2 | **Data protection law.** A prior authorisation is required, the authority may not exist, hosting abroad needs its own authorisation, and consent is almost the only basis | 4 | 4 | **16** | Lawyer before the pilot; questions of the [[FarmPulse - Data Protection Impact Assessment#7. Conclusion\|DPIA]]; keep hosting movable ([[FP-ADR-023 - Hosting for the pilot\|ADR-023]]); invented data until then | No written answer when M0 is half done | Open |
| R3 | **One person holds everything.** Tired, ill, or stuck, and the project stops; nobody else can help the farmers | 4 | 4 | **16** | Weekly rest day and a time limit when stuck (February guide); documents; automated deployment; one trusted person knows where the access is ([[FP-104]]) | No finished story for two weeks; the same problem for more than a day | Open |
| R4 | **One farmer is the only source.** His rules may not fit other sizes, breeds or regions | 4 | 4 | **16** | Rules are settings; farmers who do not know Aniki join the pilot; a vet checks health rules; more interviews in the [[FarmPulse - Farmer Research]] | Two pilot farmers change the same default value | Open |
| R5 | **Packs written by AI contain a wrong dose or waiting period.** Animals die, or people eat treated meat | 3 | 5 | **15** | No value without a label or a vet; empty rather than guessed; the source is shown to the farmer; each new activity is checked by someone who practises it; a version can be withdrawn | A value without a source in a pack under review; a farmer or vet contradicts a value | Open |
| R6 | **A record is lost or counted twice during sync** | 3 | 5 | **15** | Change log and movements ([[FP-ADR-007 - Sync by change log and movements, never totals\|ADR-007]]); simulated phones ([[FP-130]]); DUR-1 of the [[FarmPulse - SLOs and Error Budgets\|SLOs]]; notebook kept during the pilot | Created and confirmed changes differ on one phone | Open |
| R7 | **Farmers go back to the notebook** | 3 | 5 | **15** | Two minutes a day (J2); works without a network; sample farm and guide ([[FP-163]]); watch real use in the [[FarmPulse - Launch Plan\|pilot]] | Share of days recorded falls below 80% | Open |
| R8 | **The phone is the only copy before the first sync.** Lost, broken or reset, and the work is gone | 3 | 4 | 12 | Show what is not sent yet ([[FP-127]]); warn after a few days without sync; sync at the first connection; help messages never advise to reinstall | A phone without sync for more than 3 days | Open |
| R9 | **Two implementations of the calculations, Kotlin and C#, drift apart.** The farmer sees two profits | 3 | 4 | 12 | Shared calculation cases ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp\|ADR-021]], [[FP-115]]); check value at each sync | A calculation case is changed on one side only | Open |
| R10 | **SMS is expensive or does not arrive.** 0.317 USD for each code at one supplier's list price | 4 | 3 | 12 | Long sessions; limits and daily spending limit; compare local suppliers; register the sender name early; second supplier; WhatsApp and email as other channels from M3 ([[FP-260]]); [[FarmPulse - RB-002 SMS Codes Not Delivered\|RB-002]] | Fewer than 90% of codes entered; cost per new farmer | Open |
| R11 | **Family testers are polite.** The pilot says yes, and strangers say no | 4 | 3 | 12 | Watch behaviour, not opinions; someone else asks; results by group; strangers decide ([[FarmPulse - Launch Plan#Honest feedback from family and friends\|Launch Plan]]) | Only compliments after two weeks | Open |
| R12 | **The app is too big or too slow on low-end phones.** Under 40 MB with Compose is not proven (NFR-018) | 3 | 4 | 12 | Measure the empty app in [[FP-102]], then at each build; real low-end phone from M0; [[FP-167]] | The empty app already uses half of the 40 MB | Open |
| R13 | **The common engine becomes too general.** Simple screens become hard to build and to understand | 3 | 4 | 12 | Prove it early with three very different packs ([[FP-114]]); money and animal counts stay specific; a pack feature is added only when a real pack needs it | A broiler story takes longer because of the engine | Open |
| R14 | **Mistakes in code written with AI pass unnoticed.** One person reviews more code than they can read | 3 | 4 | 12 | Small changes; tests written from the acceptance criteria; isolation and calculation tests at every build; second look after 24 hours for sync, money and sign-in | Changes of more than 400 lines; a bug found by a farmer that no test covered | Open |
| R15 | **Costs arrive before income.** No price, no funding, and hosting and SMS to pay | 3 | 4 | 12 | Spending limit per month; cost per organization ([[FP-197]]); plans in M3; no SMS alert in a free plan; grants and partners explored (February) | Monthly cost above the limit set by Aniki | Open |
| R16 | **Data of one organization is shown to another** | 2 | 5 | 10 | Row-level security and application checks; isolation tests ([[FP-119]]); [[FarmPulse - Threat Model\|Threat Model]] | An isolation test fails | Open |
| R17 | **Wrong advice from an expert at a distance** (M4). Animals die, and FarmPulse is blamed | 2 | 5 | 10 | Expert checked and named, a vet always reachable, advice never changes a dose or a waiting period in the app ([[FP-256]]); responsibility asked to a lawyer | A vet disagrees with a published answer | Open |
| R18 | **The phone database is not encrypted on iPhone.** One developer reported it with the chosen pair of tools, Room and SQLCipher | 3 | 3 | 9 | [[FP-123]] proves it before the data layer is built; fallback ready in [[FP-ADR-006 - Room as the encrypted database on the phone\|ADR-006]]; Android comes first | The file opens without a key in the test | Open |
| R19 | **Farmers who read little cannot use it** | 3 | 3 | 9 | Icons with words, numbers first, large buttons; one tester who reads little; audio in M7 ([[FP-248]]) | A tester always asks a relative to record | Open |
| R20 | **Reminders or alerts do not appear.** Some phones stop apps in the background | 3 | 3 | 9 | Scheduled on the phone ([[FP-ADR-014 - Reminders are scheduled on the phone\|ADR-014]]); test on the pilot's phone models; overdue items also on the home screen | Planned and shown times differ | Open |
| R21 | **Mobile Money is unreliable** (M3) | 3 | 3 | 9 | Callbacks never trusted alone; regular check; plan stays open while waiting; vouchers; [[FarmPulse - RB-004 Mobile Money Callbacks Failing\|RB-004]] | Payments pending for more than 30 minutes | Open |
| R22 | **Agents record without the farmer knowing** (M3) | 3 | 3 | 9 | Both names, SMS confirmation, reports to the cooperative ([[FP-186]]) | Many records at the same minute; farmers surprised by an SMS | Open |
| R23 | **Operators and partners are slow:** USSD code, WhatsApp, licensed payment partner, certification | 3 | 3 | 9 | Ask one milestone earlier; no Must story of M1 to M3 depends on USSD or WhatsApp ([[FP-260]] is a Should) | No answer after six weeks | Open |
| R24 | **A bad version strands phones that are offline** | 2 | 4 | 8 | Older versions still sync; releases in steps; the local database upgrade is tested with real-size data | Sync errors on one app version only | Open |
| R25 | **Use of data by partners or the State destroys trust** | 2 | 4 | 8 | Consent for each use; grouped figures only; no single farm shown; February's rule of a written agreement for government access | Farmers refuse consent or enter false numbers | Open |
| R26 | **The server or its provider fails, or the restore is slower than promised** | 2 | 3 | 6 | Phones keep working; restore exercise every 30 days during the pilot; [[FarmPulse - RB-003 Restore the Database\|RB-003]] | Backup older than 1 hour; exercise longer than 4 hours | Open |
| R27 | **A competitor does the same.** Poultry apps exist in the stores | 3 | 2 | 6 | Offline, French, money owed, mixed farms, local support; feedback every week | Pilot farmers already use another app | Open |
| R28 | **A tool or library changes.** .NET 11 support ends in November 2028; Kotlin Multiplatform libraries move fast; licences change | 3 | 2 | 6 | Fixed versions, few dependencies, licence rule of the [[Engineering Standards]]; one planned upgrade a year | End of support within 9 months; an update breaks the build | Open |
| R29 | **Help is hard to find** if the project grows. July 2026 noted that .NET developers are fewer in Cameroon than PHP or JavaScript ones; not checked | 2 | 2 | 4 | Clear modules and documents; remote help | First search for a contributor takes more than two months | Open |

## Where the 2026 risks went

| Source | Risk in that document | Now |
| --- | --- | --- |
| February PRD | Beginner in .NET | R3, R14. Less weight: Aniki now works with AI, but must still review |
| February PRD | Offline sync complexity | R6, R8, R9 |
| February PRD | Farmers prefer notebooks; low literacy | R7, R19 |
| February PRD | Data loss or corruption | R6, R26 |
| February PRD | Regulatory concerns about government data | R2, R25 |
| February PRD | Competitor entry; funding | R15, R27 |
| February TSD | Push delivery in Cameroon | R20. Reminders no longer need a network |
| February TSD | SMS provider reliability | R10 |
| February TSD | Database performance with millions of records | [[FarmPulse - Capacity Plan]], not a risk before M6 |
| February TSD | Expo upgrades | R28. Expo is replaced by Kotlin Multiplatform |
| Execution guide | Burnout; stuck on a bug | R3 |
| Execution guide | Scope creep | R1. The answer changed: the scope stays, the order protects it |
| Execution guide | Wrong technology choice; device problems | R12, R18, R28 |
| Execution guide | No users at launch | R7, R11 |
| July architecture | Sync complexity | R6 |
| July architecture | Over-general model; scope explosion | R1, R13 |
| July architecture | Mobile Money reliability; low income against cost | R15, R21 |
| July architecture | Data law enforcement; agent abuse; .NET hiring | R2, R22, R29 |
| Decisions of 2027-01-01 | New risks | R4, R5, R8, R9, R11, R14, R17, R18 |

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How many hours a week can Aniki give, and is there a date that matters? | Aniki | M0 |
| 2 | Which trusted person can help if Aniki is not available (R3)? | Aniki | M1 |
| 3 | Which vet can check the doses and waiting periods (R5)? | Aniki, Farmer | M1, [[FP-151]] |
| 4 | Do some buyers never pay, and how often? It tells how much the written-off part matters | Farmer | M1, [[FP-156]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
