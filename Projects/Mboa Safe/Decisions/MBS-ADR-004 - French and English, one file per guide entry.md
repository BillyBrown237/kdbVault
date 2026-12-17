---
type: adr
project: "[[Mboa Safe]]"
adr: "004"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-004 · French and English, one file per guide entry

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
Which languages does version 1 offer, how does the app choose one, and where do the translations live? French and English are Cameroon's two official languages. "Bilingual French/English" was proposed by Claude when the project was created; Aniki has not yet confirmed it. There are two kinds of text: interface strings (buttons, labels) and guide content.

**Revision 2026-11-13:** reworded for Kotlin Multiplatform; guide entries are JSON files (MBS-ADR-003, decided by Aniki); the proposal itself is unchanged.

## Decision drivers
- A person must read the guide in the official language they are most at ease with
- A guide entry must never exist in one language only, or say different things in the two (NFR-006)
- The reviewer checks an entry once, with both languages side by side
- One developer writes and maintains all of it; each added language multiplies writing and review
- Engineering Standards: no user-facing string in code

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| French and English; interface strings in the shared module's string resources, one set per language; each guide entry in one file holding both languages | Both official languages from day one; an entry's two versions sit side by side, so a missing or diverging translation is visible and checkable; shared fields (identifier, category, who to call, sources, review date) exist once | Entry files are longer; adding a third language later touches every entry file |
| French and English; one folder per language with one file per entry | Simple files; a new language is a new folder | The two versions of an entry drift apart easily; shared fields are duplicated; needs an extra parity check |
| French only in version 1, English later | Half the writing and review for the first release | Leaves out English-speaking users at launch; retrofitting a second language is more work than starting with two |
| French, English and Pidgin from version 1 | Reaches more people | No reviewed source or reviewer for Pidgin first-aid wording; triples content work; no standard spelling to validate against |

## Decision
We choose **French and English; interface strings in the shared module's string resources, one set per language; each guide entry in one file holding both languages**. On first launch the app uses French if the device language is French and English otherwise, offers the choice on the first-launch screen, and lets the user switch at any time in Settings; the choice is stored on the device only. French is the writing language and English is translated from it. Other languages are out of scope for version 1.

**Decided by Aniki on 2026-11-13** (bilingual French and English confirmed).

## Consequences
- Good: No entry can ship in one language only; the build checks it
- Good: Review happens once per entry with both texts in view
- Bad: Twice the writing and proofreading compared with one language
- Bad: A third language later means editing every entry file (acceptable for 16 entries)
- Bad: Switching language inside the app, independently of the system language, needs explicit handling in shared code (story [[MBS-114]])

## Confirmation
Story [[MBS-105]] fails the build when a language is missing in an entry; story [[MBS-113]] does the same for interface strings; story [[MBS-114]] proves the switch. Aniki confirms or changes the language choice before content writing starts ([[MBS-123]]).

## Links
- [[Mboa Safe - Brief#7. Content plan|Brief §7]]
- [[MBS-ADR-003 - Guide content authored and bundled as JSON|MBS-ADR-003]]
