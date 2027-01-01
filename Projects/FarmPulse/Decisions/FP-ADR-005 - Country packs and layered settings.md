---
type: adr
project: "[[FarmPulse]]"
adr: "005"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-005 · Country packs and layered settings

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

Some values change with the country: money, date format, names of suppliers, the legal texts. Others change with the farm: how many deaths in a day are worrying, how many kilograms are in a bag. Others belong to one person: the language, the alerts.

Where do these values live, who may change them, and which one wins when two of them disagree? Aniki wants a platform that grows "with settings and configurations", and the first farmer asked for a waiting period that can be configured.

## Decision drivers

- A second country must open without new application code (FR-111, NFR-021)
- A farmer changes a setting in a place without internet, and it works at once
- Two people who look at the same batch see the same figures
- An old batch must not change when a default changes

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Country packs and layered settings** | One clear order. A new country is mostly data. Each layer has one responsible person. Works offline | A value can come from several places, so the app must show where it comes from |
| Values written in the code | Simplest at the start | Every country and every farm that differs needs a new release |
| One big table of settings per farm | Simple to read | The values of a country are copied into each farm. Correcting one means changing every farm |
| A separate version of the app for each country | Complete freedom | Several products to maintain by one person |

## Decision

We choose **country packs and layered settings**. The principle comes from Aniki's July 2026 architecture and was confirmed on 2027-01-01.

| Order | Layer | Changed by |
| --- | --- | --- |
| 1 | Platform defaults | FarmPulse |
| 2 | Activity pack | FarmPulse, by publishing a version |
| 3 | Country pack | FarmPulse, by publishing a version |
| 4 | Farm settings | Owner or Manager |
| 5 | Personal choices: language, alerts | Each person |

- The later layer wins. Personal choices never change a calculation.
- Packs are published in versions that never change. A mistake is corrected by a new version.
- A value that counts is copied into the record that uses it, for example the waiting period in a treatment. The past never changes.
- A health value without a named source stays empty. The app asks; it never guesses.

**Two changes compared with July.** July placed the overrides at the organization and resolved them on the server. Here they are on the farm (FR-013), and the phone resolves them too, because it must work without internet.

**What is never a setting:** the rules for money, for sync conflicts, for permissions and for the trace of a lot. Settings answer "which" and "how much". Code answers "how".

## Consequences

- Good: Cameroon is the first pack, not a special case in the code.
- Good: the farmer's own limit wins over ours.
- Bad: support is harder. "Why does my app say 4?" needs a screen that shows the layer behind each value.
- Bad: two farms of one owner can differ without the owner noticing. The app offers to copy settings from one to the other.
- Bad: packs become a product to write, test and review. A wrong pack reaches many farms at once.
- Bad: the phone and the server must resolve settings in the same way. This adds cases to the shared calculation cases ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp|ADR-021]]).

## Confirmation

- [[FP-111]] proves the order of the layers on the phone and on the server, with the same cases.
- A search in the code finds no currency, no species name and no country name outside the packs.
- The real test is the second country ([[FP-251]], M7): count what had to change in the code.

## Links

- Full design: [[FarmPulse - DD-002 Production Engine and Packs|DD-002]]
- [[FP-ADR-004 - One production engine with activity packs|ADR-004]] · [[FP-ADR-015 - Waiting period set per medicine and applied to the whole batch|ADR-015]] · [[FP-109]] · [[FP-110]] · [[FP-112]]
