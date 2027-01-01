---
type: adr
project: "[[FarmPulse]]"
adr: "021"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-021 · One set of calculation cases for Kotlin and C Sharp

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The phone must calculate without internet: live count, costs, profit, alerts, dates. The server must calculate too: it checks records, serves the web console and makes reports. So the same rules exist twice, in Kotlin and in C#. How do we keep them equal, to the franc (NFR-020)?

Small differences are easy to make. `Math.Round` in .NET rounds an exact half to the nearest even number by default ([Microsoft](https://learn.microsoft.com/dotnet/api/system.math.round)). Kotlin's `roundToLong` rounds it up ([Kotlin](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.math/round-to-long.html)). Both were read on 2027-01-01. With 100,004 of cost and 1 bird of 8 moved, one gives 12,500 and the other 12,501.

**Where the decision comes from.** Proposed by Claude on 2027-01-01. It follows from two decisions already taken: [[FP-ADR-002 - Modular monolith on .NET 11|ADR-002]] and [[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first|ADR-003]]. **Waiting for Aniki.**

## Decision drivers

- Work offline, with the same figures before and after sync
- Farmers lose trust when a number changes by itself
- Rules will change after the pilot, in both languages at once
- One developer: no second tool to maintain if it can be avoided

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Shared calculation cases, two implementations** | Simple files that a person can read and check with a calculator. Both builds fail when a rule differs. Cases double as documentation | The rule is written twice. Only what has a case is proven |
| The server calculates, the phone shows | One implementation | Nothing works offline |
| The phone calculates, the server stores | One implementation | The server cannot check anything, and the web console has no figures of its own |
| One Kotlin library used by the .NET server | One implementation | An unusual bridge between two platforms, hard to debug and to host |

## Decision

We choose **Shared calculation cases, two implementations**.

- A case has an identifier, the rule it tests, inputs, and expected results. Cases are JSON files in the code repository, in one folder read by both test suites ([[FP-115]]).
- The first ones are those of [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]] (CC-B), [[FarmPulse - DD-005 Pig Breeding and Litters#4.13 Calculation cases|DD-005 §4.13]] (CC-P) and [[FarmPulse - DD-006 Sales, Payments and Profit#4.18 Calculation cases|DD-006 §4.18]] (CC-M). The worked example of 1,000 chicks is CC-B01 and CC-M01.
- **No rule without a case.** A new rule, or a bug found in a figure, starts with a new case.
- Numbers follow [[FarmPulse - DD-006 Sales, Payments and Profit#4.2 Numbers and rounding|DD-006 §4.2]]: whole francs, whole grams, one rounding rule, no floating-point numbers.
- Calculations are plain functions: records in, figures out. They do not read a database, a clock or a language setting.
- Expected results come from the rule, calculated apart from both programs. They are never copied from the output of one of them.
- The web console does not calculate.

## Consequences

- Good: a difference is found in the build, not by a farmer.
- Good: Aniki's father can check a case on paper.
- Bad: each rule costs twice the work. The engine keeps them few.
- Bad: cases chosen by hand miss surprises. Random batches are also generated and the two results compared, at least before each release.
- Bad: very large numbers need care in Kotlin, as case CC-B25 shows.

## Confirmation

- The build fails when one language skips a case or gives another result ([[FP-103]], [[FP-115]]).
- At sync, the phone and the server compare the live count and the cost of each batch. Differences are counted, and the target is zero.

## Links

- [[FarmPulse - Test Strategy|Test Strategy]]
- [[FP-ADR-010 - Animal counts come from movements|ADR-010]] · [[FP-ADR-012 - Costs follow the animals on split, merge and transfer|ADR-012]]
