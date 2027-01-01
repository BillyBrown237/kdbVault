---
type: launch-plan
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, launch-plan]
---
# FarmPulse - Launch Plan

| | |
| --- | --- |
| **Status** | Draft; no date and no number of farmers is fixed |
| **Owner** | Aniki |
| **Gate** | [[FarmPulse - Production Readiness Review]] |
| **Upstream** | [[FarmPulse - Roadmap#M1 · Broilers\|Roadmap, M1]] · [[FP-E10\|E10 Farmer pilot]] · [[FarmPulse - Farmer Research\|Farmer Research]] |

The first launch is the **pilot of M1**: real farmers follow one full broiler batch, from the arrival of the chicks to the last bird. It is free. Aniki's father is the first tester, then his farmer friends (decided by Aniki, 2027-01-01). Opening to everyone comes in M3, with its own plan.

## 1. Objectives

The pilot answers six questions:

1. Is any record lost, or any number wrong?
2. Does a farmer record every day, without being pushed?
3. Are the rules for isolation, deaths and waiting period right on a real farm?
4. Does the farmer trust the count, the profit and the money owed enough to decide with them?
5. Does the app work on the farmers' own phones, without a network?
6. Is it useful to a farmer who does not know Aniki?

Downloads and ratings are not objectives of this pilot.

## 2. Phases

| Phase | Duration | Audience | Success signal | Go to next when |
| --- | --- | --- | --- | --- |
| Internal | Until the whole example batch is done | Aniki, on two low-end phones, with the worked example of the [[FarmPulse - PRD\|PRD]] and invented data | The app gives the same results as the worked example; a lost phone, a missed day and a week offline are rehearsed | Every item of the readiness review is checked or accepted |
| Pilot 1: one farm | The first two weeks of a real batch, then to its end | Aniki's father, with the notebook kept beside the app | The app and the notebook agree each week | Two weeks without a lost record or a wrong number |
| Pilot 2: friends | One full batch | His farmer friends. Number: open question 1 | They record without help after the first week | Problems of Pilot 1 repaired |
| Pilot 3: strangers | One full batch | A few farmers who do not know Aniki. Proposed: at least 3 | At least half use it until the last bird | The decision of section 2.4 |
| Public | After M3 | New farmers | Set in a later version of this plan | Plans, prices and support exist |

Pilots 2 and 3 may start at the same time. Each start depends on the day when a farmer receives chicks, so a farm can join only at the beginning of a batch. Joining later would leave the costs and the count incomplete.

### 2.1 Before the first farmer
- [ ] The lawyer has answered questions 1 to 4 of the [[FarmPulse - Data Protection Impact Assessment#7. Conclusion|DPIA]] in writing
- [ ] The rules are checked with the farmer ([[FP-166]])
- [ ] For each farm: phone model, Android version, memory, who else uses the phone, network at the farm
- [ ] Each medicine used by the farm is entered with its waiting period, read from the label or given by a vet
- [ ] The farmer has read, or heard, the consent text and agreed
- [ ] The farmer knows whom to call, and keeps the notebook until the end of the pilot

**Why the notebook stays:** it protects the farmer if the app fails, and it is the only way to know whether the app is right.

### 2.2 How the app reaches the phones
Google Play, internal test: up to 100 testers, invited by email address, each with a Google account ([Google Play help](https://support.google.com/googleplay/android-developer/answer/9845334?hl=en), read 2027-01-01). The application's identifier can no longer change after the first upload, so the name must be settled before.

**For later:** a personal developer account created after 13 November 2023 needs a **closed test with at least 12 testers during 14 days in a row** before the app can be public ([Google Play help](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en), read 2027-01-01). Aniki treats their account as a new personal account ([[MBS-ADR-006 - Both stores, Google Play first, Cameroon first|MBS-ADR-006]]). So the pilot farmers start on the internal test, and the closed test begins as soon as 12 people can take part ([[FP-168]]). If there are fewer than 12 farmers, other testers join with the sample farm. Plan this before M3, because 14 days cannot be shortened.

### 2.3 What to observe
The limits are proposals. Aniki sets them **before** the pilot starts, and does not change them afterwards.

| Question | How it is measured | Go | Fix | Stop |
| --- | --- | --- | --- | --- |
| Lost or doubled records | Changes created on the phone against changes on the server; notebook against app each week | None | A delay, with nothing lost | One loss whose cause is not understood |
| Live count | Birds counted by hand at the sale and at the end | Every difference is explained | The screen was misunderstood | The calculation is wrong |
| Profit, cash, money owed | Same batch calculated by hand from the notebook | Same result | An entry was forgotten or misplaced | The calculation is wrong |
| Daily habit | Share of days recorded the same day or the next day, "no deaths" included | 80% or more | 50% to 80% | Below 50% on most farms after one correction |
| Time for a normal day | Aniki watches with a watch, twice per farm | 2 minutes or less (J2) | 2 to 5 minutes | More than 5 minutes after one correction |
| Alone, without help | The farmer records a death, feed, and a sale on credit, in front of Aniki, who stays silent | All three | One needs help | None after two weeks |
| Waiting period | The farmer says in their own words until when the birds cannot be sold, and why | Correct | The words on the screen confuse them | **A bird was sold too early because the app was wrong** |
| Death alerts | Each alert is discussed: useful, late, or for nothing? | Most are useful | Change the limit in the settings | Steady deaths were not noticed |
| Reminders | Planned time against shown time; the farmer's memory | Shown on the day | Late on some phone models | Missing on most phones |
| The next batch | Does the farmer start it in the app **without being asked**? | At least half, with at least one farmer who does not know Aniki | They would if something changed | Nobody |

### 2.4 The decision

```mermaid
flowchart TD
  E["Last bird of the pilot batches has left"] --> Q1{"Any Stop?"}
  Q1 -- "Yes" --> S["STOP<br/>No new farmer. Find the cause.<br/>Repeat the pilot with one farm"]
  Q1 -- "No" --> Q2{"Any Fix?"}
  Q2 -- "Yes" --> F["FIX<br/>Repair, then check on the next batch<br/>of the same farmers"]
  Q2 -- "No" --> G["GO<br/>M2 starts. Farmers keep the app"]
```

- **Go:** M2 starts and the pilot farmers continue with their next batch
- **Fix:** the two or three worst problems become stories and come before M2. M2 stories that do not depend on them may start
- **Stop:** nothing new is built on top until the cause is known. Stop does not mean dropping the scope, which Aniki has decided. It means that the foundation is not ready
- If nobody continues on their own, more features will not repair it. Go back to the farmers and ask what they use instead

Aniki decides. The decision and its reasons are written here, under section 5; the detailed results are in [[FP-169]].

## 3. Communication

**Channel:** a visit at the start, a call each week, a visit at the end. A WhatsApp group shows everyone's number to everyone and mixes private matters: use it only for general news, and only with people who agree. Problems are discussed one to one.

**Invitation (spoken, or sent):**

> FR : « Je construis une application pour suivre un lot de poulets : les morts, l'aliment, les dépenses, les ventes et l'argent que les gens vous doivent. Elle marche sans internet et elle est gratuite pendant l'essai. Elle peut encore se tromper, donc gardez votre cahier. J'ai besoin de savoir ce qui ne va pas. »
>
> EN: "I am building an app to follow a batch of chickens: deaths, feed, costs, sales, and the money people owe you. It works without internet and it is free during the test. It can still be wrong, so keep your notebook. I need to know what does not work."

Promise nothing about the future price, credit or buyers.

### Honest feedback from family and friends
People who love Aniki will say that the app is good. So look at what they do, not at what they say:

1. **Watch first.** Ask them to record yesterday in the app. Stay silent for five minutes, even when they are stuck. Write down where they stop
2. **Read the notebook.** What is still written only there? That is what the app does badly
3. **Ask about facts:** "When did you last open it? What for?" and not "Do you like it?"
4. **Ask for the bad news:** "What annoyed you this week?" "What would you remove?" Thank them for it, and never defend the app
5. **Let someone else ask.** Once during the pilot, a person the farmers do not link to Aniki does the interview
6. **Ask for something that costs a little:** to introduce the app to another farmer, or to start the next batch in it. A polite person hesitates; this says more than a compliment
7. **Do not help in secret.** If Aniki corrects a record for a farmer, it counts as help in the results
8. Compare the three groups separately: father, friends, strangers. **When they differ, the strangers' result decides**

**Finding farmers who do not know Aniki:** through a feed seller, a hatchery or a vet, rather than through the friends. Choose different sizes and, if possible, one farmer who reads little. They may stop at any time and take their data with them.

## 4. Risks during launch

| Risk | Response |
| --- | --- |
| A record is lost or a number is wrong | [[FarmPulse - Incident Response\|Incident Response]]; the notebook is the reference; no new farmer until it is understood |
| A phone is lost or broken during the batch | Get the farm back on another phone ([[FP-129]]); complete from the notebook what was not sent |
| A bird is sold before the safe-to-sell date | The app warns but does not forbid. If the app gave a wrong date: SEV-1, and call a vet |
| The farmer trusts the app instead of a vet | The app says that it records and reminds, and does not treat. Aniki repeats it at each visit |
| A farmer stops recording | Ask why once, without reproach. An abandoned batch is a result, not a failure to hide |
| SMS codes do not arrive | [[FarmPulse - RB-002 SMS Codes Not Delivered\|RB-002]]; sign in on the day of the visit, with a network |
| A bad version reaches the phones | Aniki's own phones first, the father next, the others two days later (proposed) |
| The batch goes badly: disease, low prices | The pilot continues if the farmer wants. Bad batches test the app better than good ones |
| A family disagreement about money shown on a shared phone | Say before the start that anyone who uses the phone sees the money until M3 |

## 5. Post-launch review
Within two weeks after the last bird of the last pilot batch:

- [ ] Results of section 2.3, for father, friends and strangers separately
- [ ] The answers go to the [[FarmPulse - Farmer Research]], in the farmers' own words
- [ ] Default values changed where the farms proved them wrong: limit and days of the death alert, bag size, waiting periods
- [ ] Estimates replaced by measures in the [[FarmPulse - Capacity Plan]] and the [[FarmPulse - SLOs and Error Budgets]]
- [ ] Decision recorded here with its date and reasons: go, fix or stop
- [ ] Each farmer gets their summary, an export of their data, and the choice to continue or to delete everything
- [ ] The farmers are told what will change because of them

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How many farmer friends will take part, and when does each one receive chicks? | Aniki, Farmer | M1, [[FP-168]] |
| 2 | How long does a batch last on these farms, from arrival to the last bird? It sets the length of the pilot. The February scope document says about 6 to 8 weeks | Farmer | M1, [[FP-168]] |
| 3 | Who can introduce farmers who do not know Aniki, and who can interview the pilot farmers in Aniki's place? | Aniki | M1, [[FP-168]] |
| 4 | Do all pilot farmers have an Android phone and a Google account? | Farmer | M1, [[FP-168]] |
| 5 | In which language does each farmer want the app and the interviews? | Farmer | M1, [[FP-168]] |
| 6 | Does Aniki accept the limits of section 2.3? | Aniki | Before the pilot starts |
| 7 | Is the application's identifier, which cannot change after the first upload, settled with the name FarmPulse? | Aniki | M1, [[FP-168]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
