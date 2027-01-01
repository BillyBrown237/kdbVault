---
type: adr
project: "[[FarmPulse]]"
adr: "013"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-013 · Death alert after consecutive days over a limit

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The app should notice when something is slowly killing the birds. The February 2026 documents compared the deaths of a day with an average: more than 2 times in one place, more than 2.5 times the 7-day average in others. In a healthy batch the average is often below 1, so 2 or 3 normal deaths already trigger the alarm. Which rule should warn the farmer?

**Where the decision comes from.** Proposed by Claude on 2027-01-01, from the words of Aniki's father: "from like 5 a day everyday that's a problem meaning something is slowly killin them" ([[FarmPulse - Farmer Research|Farmer Research]], answer 2). **Waiting for Aniki**, and to be confirmed by the farmer in [[FP-166]].

## Decision drivers

- Few false alarms, or the farmer stops reading them
- Notice a real problem within days
- A rule the farmer can say in his own words and change
- Works without internet, and with missed days

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Limit on consecutive days** | The farmer's own rule. Easy to explain and to set. Very few false alarms for 1,000 birds | One very bad day gives no alert. The limit depends on the size of the batch |
| 2.5 times the 7-day average (February) | No number to set | Several false alarms in every healthy batch |
| Percentage of the birds per day | Follows the size of the batch | Harder to say: "0.5%" means little in the chicken house |
| Statistical model | Could learn each farm | Cannot be explained. Needs data nobody has yet. Possible in M7 |

**Evidence: a simulation, not field data** (Claude, 2027-01-01). Random daily deaths, 1,000 birds, 45 days, 4% total loss, deaths 3 times higher in the first week, 20,000 batches.

| Measure | 2.5 times the average | 5 deaths, 2 days in a row |
| --- | --- | --- |
| Alerts in a healthy batch | 5.1 on average | |
| Healthy batches with at least one alert | All | 1.7% |
| Days to notice, when deaths rise to 6 a day on average | | 3.3 |
| Days to notice, at 8 a day | | 2.3 |

A second run with separate code, for this document, gave 1.7%, 3.4 days and 2.4 days, and 5.8 alerts for the old rule. The last figure depends on how the first days without an average are treated.

The same second run shows that **one number does not fit all sizes**:

| Healthy batch | Limit | Batches with a false alert |
| --- | --- | --- |
| 200 birds | 5 | 0%, but 5 deaths a day would already be 2.5% of the birds each day |
| 3,000 birds | 5 | 97% |
| 3,000 birds | 15 | Almost none |

## Decision

We choose **Limit on consecutive days** because it is the farmer's rule and the simulation supports it.

- Defaults: **5 deaths a day, 2 days in a row, for a batch of 1,000**. Both are settings of the farm and of the batch.
- Deaths in isolation count.
- A missed day neither counts nor resets the run. A backdated or corrected record calculates it again.
- For other batch sizes the app asks for the limit, until the farmer has said how it should follow the size.
- A second limit for **one very bad day** exists and stays off. Its value is an open question for the farmer or a vet.
- The alert names no disease.
- A person can turn the alert off for themselves, after a window that says what they lose (Aniki, 2027-01-01, [[FP-162]]).

## Consequences

- Good: an alert is rare, so it means something.
- Good: the farmer recognizes his own rule.
- Bad: 30 deaths in one day and none the next give no alert until the second limit has a value. This must be answered before the pilot.
- Bad: deaths of 4 a day for weeks stay silent. The death rate and the curve still show them.
- Bad: the simulation is not field data. Real batches may have their deaths grouped in some days.

## Confirmation

- [[FP-166]]: the farmer confirms the numbers for 200, 1,000 and 3,000 birds, and for one bad day.
- Calculation cases CC-B13a to CC-B13i in [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]].
- In the pilot, each alert is marked useful or not by the farmer. The defaults are reviewed after the first batch ([[FP-169]]).

## Links

- Design: [[FarmPulse - DD-004 Broiler Batches#4.14 Death alert|DD-004 §4.14]]
- [[FP-ADR-016 - Two dates on every record|ADR-016]]
- Story: [[FP-153]]
