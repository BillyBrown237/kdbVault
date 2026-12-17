---
type: adr
project: "[[Mboa Safe]]"
adr: "003"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-003 · Guide content authored and bundled as JSON

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
The guide is the product. In which format are guide entries written and stored, how do they get into the app so that everything works offline, and how do users receive corrections after release?

**History of this ADR, all on 2026-11-13.** The first version proposed JSON for writing and bundling. Aniki then asked: "JSON usually is heavy, is there another file format which will be lighter like YAML?" The second version answered that question and proposed writing in YAML with a conversion to JSON at build time. Aniki read it and decided: "let's continue with json please, writing yaml and converting to json is a pain." This third version records his decision; the file was renamed each time and the number kept.

**The answer to his question, kept for the record:** YAML is lighter to write and read, but it would not make the app noticeably lighter. For 16 entries in two languages the whole content is small text (estimate: tens of kilobytes; not measured, since no entry is written yet), the difference between JSON and YAML is a fraction of that, the stores compress text in the download, and the app's own code is far larger. Reading YAML inside the app on both platforms would also rest on weak libraries (see the drivers).

## Decision drivers
- Aniki's decision: JSON, with no conversion step to build and maintain
- Works fully offline from the first launch (NFR-001); never waits on the network (NFR-009)
- Every entry has the same structure and cannot ship incomplete (FR-003, NFR-006)
- The reader inside the app must be dependable on Android and iOS: a stable, maintained library
- Library facts read on 2026-11-13: kotlinx.serialization's JSON format is stable, its CBOR and ProtoBuf formats are experimental; the YAML library kaml fully supports only the JVM and its repository was archived on 2025-11-30; yamlkt describes itself as alpha (sources in [[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]])
- Hand-written JSON is easy to get wrong (a missing comma, an unescaped quote), so mistakes must be caught before a build can ship
- A wrong step must be correctable reasonably fast, without creating an unreviewed path to users' phones

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| JSON for writing and bundling (one file per guide entry, both languages), checked against a schema at build time, read with kotlinx.serialization | Aniki's choice; one representation from the writer to the phone; no conversion code; stable format and stable multiplatform library; editors validate and auto-complete JSON against a schema while typing | Noisier to write and review by hand than YAML (quotes, commas, escaped characters, no comments); a reviewer who is not a developer needs a readable export or the app itself |
| Write in YAML, convert to JSON at build time, bundle the JSON | Pleasant to write and review; comments allowed; the app still reads stable JSON | A conversion step to write, test and maintain: "a pain" in Aniki's words; two representations of the same content |
| YAML bundled and read at runtime | One representation, pleasant to write | Needs a Kotlin Multiplatform YAML parser inside the app; of the two found, one is archived and JVM-only in practice and the other is alpha; parse cost at start-up on low-end phones |
| A binary format (CBOR or ProtoBuf) generated at build time from JSON, YAML or Markdown | Smallest bundled file and fastest parse | Both formats are experimental in kotlinx.serialization; a conversion step again; unreadable when debugging; the saving is negligible at this content size (estimate) |
| Markdown with front matter, converted to JSON | Most familiar to writers | Free text makes the fixed structure (steps, do not, who to call) hard to enforce; a conversion step |
| SQLite database built at build time (SQLDelight) | Queries and full-text search | A binary artefact that cannot be reviewed in a diff; a database for 16 entries; an extra dependency on both platforms |

## Decision
We choose **JSON for writing and bundling (one file per guide entry, both languages), checked against a schema at build time, read with kotlinx.serialization**.

**Decided by Aniki on 2026-11-13** (his words: "let's continue with json please, writing yaml and converting to json is a pain").

Details that follow from it:
- The schema is the entry structure of [[Mboa Safe - Brief#7.1 Structure of one guide entry|Brief §7.1]]. The build checks every entry file against it and fails on a syntax error, a missing part, a missing source or review date, or a missing language. This check is a safeguard against writing mistakes, not a conversion: the files that are written are the files that ship
- The emergency numbers are one separate JSON file referenced by the entries
- A content version and date are stamped into each build and shown on the About screen
- **Updates:** new or changed guidance text and numbers reach users only through an app release, so that what is on a phone is always what was reviewed. In addition, Firebase Remote Config can withdraw a guide entry or a number that proves wrong without a release; it never delivers replacement text or numbers ([[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service|MBS-ADR-009]])

## Consequences
- Good: One format end to end; nothing to convert
- Good: Offline by construction; no content server
- Good: The build refuses invalid, incomplete, unsourced or untranslated entries
- Bad: Writing French and English prose inside JSON strings is error-prone; mitigated by the schema in the editor and the failing build
- Bad: The content reviewer should not have to read raw JSON: they review in a test build of the app, or from a readable export if one proves necessary (decided in story [[MBS-127]])
- Bad: A correction takes as long as a store release; mitigated by the remote withdrawal of MBS-ADR-009 and by small releases
- Bad: Users on old versions keep old content; the About screen shows the content date

## Confirmation
Story [[MBS-105]] delivers the schema and the failing build on invalid content, and records the measured size of the bundled content (replacing the estimate above); story [[MBS-106]] proves entries load with no network. Revisit after the first content correction is shipped: record how long it took to reach users.

## Links
- [[Mboa Safe - Brief#7. Content plan|Brief §7]]
- [[MBS-ADR-004 - French and English, one file per guide entry|MBS-ADR-004]] · [[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service|MBS-ADR-009]]
- [[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]]
