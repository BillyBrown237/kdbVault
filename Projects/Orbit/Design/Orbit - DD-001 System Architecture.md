---
type: design-doc
project: "[[Orbit]]"
status: approved
version: 0.8
owner: Aniki
created: 2026-11-14
updated: 2026-11-16
tags: [orbit, design-doc]
doc: "DD-001"
---
# Orbit - DD-001 System Architecture

| | |
| --- | --- |
| **Status** | Approved by Aniki (2026-11-15) |
| **Author** | Claude, from the [[ORB-102]] spike (2026-11-15) |
| **Reviewers** | Aniki |
| **Implements** | FR-003, FR-004, FR-005, FR-006, FR-012, FR-015, FR-017, NFR-003, NFR-004, NFR-006, NFR-007 in [[Orbit - PRD]] |
| **Related** | [[Orbit - Decision Log\|Decisions]] · [[Orbit - Glossary\|Glossary]] · [[ORB-ADR-004 - WXT, React and TypeScript with Dexie on IndexedDB\|ADR-004]] · [[ORB-ADR-005 - Three container levels - Space, Collection, Item\|ADR-005]] |

## 1. Context and scope

Ndabo (internal name Orbit) is a Manifest V3 Chrome extension with no server ([[ORB-ADR-002 - Local-first storage, no account for local use|ADR-002]]). Its interfaces so far are the new-tab page and the toolbar popup; a background service worker exists but does nothing yet. All user data lives in IndexedDB through Dexie ([[ORB-ADR-004 - WXT, React and TypeScript with Dexie on IndexedDB|ADR-004]]), organised as Space → Collection (collections may nest) → Item ([[ORB-ADR-005 - Three container levels - Space, Collection, Item|ADR-005]]).

This document fixes the first database schema: tables, indexes, ID scheme, ordering, and how counts and search are served. It rests on measurements from the [[ORB-102]] spike (§4.6). It also records three choices other stories left to the spike: the nesting depth (ADR-005), the search approach ([[ORB-112]], ADR-004) and how bookmark metadata is read ([[ORB-107]]).

Out of scope: sync, notes, tasks, widgets and the other later resource types. The schema leaves room for them (the `type` field on items) but does not design them.

## 2. Goals and non-goals

**Goals**
- Every everyday action (list a space, open a collection, search, show recent items, move an item) completes in under 100 ms with 5,000 items and stays usable with 50,000.
- One write per user action where possible (rename, move, reorder one item), so the interface stays instant and live queries fire once.
- IDs that survive export, import and a later merge or sync without collisions.
- Features reach the database only through repositories ([[ORB-103]]); Dexie stays replaceable.

**Non-goals**
- Relevance ranking, typo tolerance or stemming. Search matches parts of titles and addresses.
- Paging or virtualised lists: an interface decision for the stories that render long collections.
- Storing page content, screenshots or offline copies of pages.

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-003 | Dexie database `ndabo`, schema in numbered versions with upgrade functions, behind repositories ([[ORB-103]]) |
| FR-004 | `spaces` and `collections` tables; sparse `position` for reordering; `parentId` for nesting |
| FR-005 | `items` table with `type: 'bookmark'`, `title`, `url` |
| FR-006 | Moving an item changes its `collectionId` and `position` in one write; the two collections' `itemCount` change in the same transaction |
| FR-012 | In-memory search list of every item's title and address, built on first use and kept current from the database (§4.4) |
| FR-015 | Chrome folders map one-to-one to collections; the `url` index finds items already saved, so a second import does not duplicate them |
| FR-017 | `openedAt` index gives recent items; `[parentId+position]` gives the collections of a space in order |
| NFR-003 | UUID keys and plain JSON-compatible records export and import without remapping |
| NFR-004 | Dexie versions with an upgrade function per change; a migration test per earlier version ([[ORB-103]]) |
| NFR-006 | Repositories and `src/platform` are the only modules that touch Dexie, IndexedDB, `localStorage` or browser APIs (enforced by ESLint since [[ORB-104]]) |
| NFR-007 | Proposed target: each action under 100 ms with 5,000 items. Measured in §4.6 |

## 4. Design

```mermaid
flowchart LR
  subgraph Pages["Extension pages (new tab, popup)"]
    UI["React components"] --> Hooks["Feature hooks"]
  end
  Hooks --> Repo["Repositories"]
  Hooks --> Search["Search list (in memory)"]
  Search --> Repo
  Repo --> Dexie["Dexie 4.4"] --> IDB[("IndexedDB: ndabo")]
  Hooks --> Platform["src/platform (browser APIs, localStorage)"]
```

### 4.1 Tables and indexes

Schema version 1, in Dexie's syntax: the first entry is the primary key, the others are indexes.

| Table | Dexie schema | Record fields |
| --- | --- | --- |
| `spaces` | `id, position` | `id`, `name`, `position`, `createdAt`, `updatedAt` |
| `collections` | `id, spaceId, [parentId+position]` | `id`, `spaceId`, `parentId`, `name`, `position`, `itemCount`, `view` (optional), `createdAt`, `updatedAt` |
| `items` | `id, spaceId, [collectionId+position], url, openedAt` | `id`, `spaceId`, `collectionId`, `type`, `title`, `url`, `position`, `createdAt`, `updatedAt`, `openedAt` |
| `sessions` | `id, createdAt` | `id`, `name`, `createdAt`, `tabs` (array of `{ url, title, pinned }` in window order) |
| `settings` | `key` | `key`, `value`: settings that belong to the user's data and travel with an export |

Rules:
- **`parentId`** is the space's ID for a top-level collection and the parent collection's ID for a nested one. IndexedDB cannot index `null` (Dexie documentation: indexable types are string, number, Date and Array), and every ID is a UUID, so a space ID and a collection ID never clash. One index then answers both "top collections of a space" and "children of a collection", already in order.
- **`spaceId`** is copied onto collections and items so that deleting or exporting a space is one indexed query, not a walk of the tree.
- **`view`** on a collection is `list` or `grid` ([[ORB-120]]); a collection without it shows a list. It is not indexed, so adding it needed no schema version, and exports carry it (files without it stay valid).
- **`itemCount`** on a collection counts its direct items. Every repository write that adds, removes or moves an item updates the affected counts in the same transaction. Counting through the index instead cost 20 ms per space with 5,000 items but 317 ms with 50,000 (§4.6).
- **`openedAt`** is set when an item is created and each time it is opened from Ndabo; it drives "Recent".
- **`type`** is `'bookmark'` in M1. Later resource types add their own fields in a new schema version.
- **Times** are milliseconds since 1970 (`Date.now()`), so they index and export as numbers.
- **`sessions.tabs`** is stored inside the session: tabs are always read and restored together and never searched alone.

### 4.2 IDs

Every record's primary key is a UUID from `crypto.randomUUID()`, built into Chrome, so no dependency. Rejected options are in §6.

### 4.3 Order

`position` is a number. A new record goes after the last sibling (last position + 1). Moving a record sets its position to the midpoint between its new neighbours: **one write**, whatever the size of the collection. Each move into the same gap halves it, so after about 30 such moves the gap falls below 1e-9; the repository then renumbers that one sibling list to 0, 1, 2… in one transaction. Measured: a midpoint move took 4–9 ms; renumbering every sibling took 216 ms for 465 items and 2.7 s for 4,781 items (§4.6).

### 4.4 Search

Search ([[ORB-112]]) runs over an **in-memory list** of `{ id, title, url, text }`, where `text` is the lower-cased title and address. A query is split on spaces; an item matches when every word occurs somewhere in `text`; the first 50 matches are shown. The list is built on the first search of a page (52 ms for 5,000 items, 535 ms for 50,000) and kept current through Dexie's change notifications (`useLiveQuery`, ADR-004). Open tabs are matched the same way from the tab list ([[ORB-112]]).

No search library: matching took at most 0.9 ms on 5,000 items and 9.4 ms on 50,000. The candidates are compared in §6.

As built in [[ORB-112]] (2026-11-16): the list is built when the search box gets the focus (Ctrl+K), so it is ready before the first key. In the built extension, building it for 5,000 items took 80 to 140 ms, mostly reading the items from IndexedDB; matching on each key takes under 1 ms (NFR-007 measure `search`). Text is folded to lower case without accents. Open tabs come first in the results and need the optional `tabs` permission, asked from the results.

### 4.5 Nesting depth

The data model sets **no depth limit**. Every query is by parent, so depth costs nothing; the spike ran with collections nested three levels deep. Aniki's real bookmarks have no folders (§4.6), so the evidence gives no reason to cap import depth, and ADR-005's one-to-one import of Chrome folders keeps whatever depth Chrome has. Whether the interface lets a user *create* deeper levels is left to [[ORB-105]] (open question 1).

### 4.6 Spike evidence

**Method.** A throwaway page on the local branch `spike/orb-102` (never merged) loaded data into a Dexie 4.4.7 database with the schema above and candidate alternatives, then timed each action 5–9 times inside the built extension in Playwright's Chromium (headless). Machine: Intel Core 7 150U, 16 GB RAM, Windows 11. Times are medians in milliseconds unless marked.

**Data.**
- Aniki's real Chrome bookmarks (Default profile, read 2026-11-15): **15 bookmarks, no folders**, all in "Other bookmarks"; titles up to 170 characters (median 57), addresses up to 138 (median 77), no duplicates. They imported into one space and one collection without trouble. The file was copied to the session's temporary folder only; no title or address was written anywhere else.
- Synthetic sets with a fixed seed: 6 spaces, 138 collections nested up to three levels, items skewed so that a few collections are large. **5,000 items** (biggest collection 465) is the expected scale ("thousands of items", NFR-007); **50,000 items** (biggest collection 4,781) checks the headroom.

| Action | 15 real | 5,000 | 50,000 |
| --- | --- | --- | --- |
| List a space: top collections, counts through the index, 8-item previews | 3.8 | 41.2 | 217.8 |
| List a space with stored `itemCount` (sum of measured parts) | — | about 7 | about 6 |
| Open the biggest collection, every item | 1.9 | 12.0 | 118.2 |
| Open the biggest collection, first 100 items | — | 2.9 | 2.3 |
| Recent items (8, `openedAt` index) | 1.2 | 0.9 | 0.8 |
| Search, in-memory substring, worst of four queries | 0.0 | 0.9 | 9.4 |
| Search, word-prefix index in IndexedDB, worst of four | 3.7 | 25.6 | 15.5 |
| Search, Fuse.js 7.5.0, worst of four | 0.4 | 57.3 | 559.7 |
| Search, scan of the IndexedDB table, worst of four | 5.0 | 158.1 | 1,137.8 |
| Reorder by renumbering every sibling (one run) | 9.5 | 216.5 | 2,739.6 |
| Reorder by moving one item to a midpoint | — | 4.4 | 8.6 |
| Load all items in one transaction, without / with the word-prefix index (one run) | — | 846 / 2,731 | 10,857 / 48,197 |

"Sum of measured parts" adds top collections (1.5 / 0.8), reading stored counts (0.8 / 1.1) and previews (4.7 / 4.5). Search queries: `ang`, `react docs`, `github` and one with no match.

**Reading.** With §4.1 to §4.4, every action stays under 15 ms at 5,000 items, well inside the 100 ms target. At 50,000 items every action stays under 20 ms except opening a 4,781-item collection whole (118 ms); its first 100 items take 2–3 ms. The rejected options miss the target at 5,000 items (table-scan search, renumbering), at 50,000 (Fuse.js, index counts), or make every write three to four times slower (word index). Loading 50,000 items takes about 11 s, which matters only for a very large import ([[ORB-118]]) and can run in batches with progress.

**Confirmation of ADR-005.** Space → Collection → Item, with nesting, held the real and synthetic data without special cases.

### 4.7 Where other data lives

| Data | Store | Why |
| --- | --- | --- |
| Spaces, collections, items, sessions | IndexedDB tables above | The user's data; exported and backed up |
| Settings that belong to the user (for example a chosen theme, M2) | `settings` table | Travel with an export and a restore |
| Per-browser interface flags (for example "notice dismissed", [[ORB-104]]) | `localStorage` through `src/platform/preferences.ts` | Specific to this browser; not worth exporting; no permission needed |

### 4.8 Bookmark metadata ([[ORB-107]])

Chrome's permission list (read 2026-11-15) gives these install warnings: `favicon` "Read the icons of the websites you visit"; `tabs` "Read your browsing history on all your signed-in devices"; `activeTab` none listed.

- **Saving the current page** (popup and shortcut, [[ORB-111]]): the title and address come from the tab Ndabo is invoked on, through `activeTab`, with no install warning.
- **Favicons:** Chrome's Favicon API serves a site's icon from the extension's own origin (`chrome-extension://<id>/_favicon/?pageUrl=…&size=…`, Chrome guide *Fetching favicons*, read 2026-11-15), so Ndabo makes no network request for it. It needs the `favicon` permission and its warning. Proposed for [[ORB-107]]; whether it can be an optional permission asked at first use was not verified (open question 2). Favicons are not stored in the database.
- **A URL typed by hand:** reading its title means fetching the page, which needs access to that site. Proposed: save the bookmark at once with the address as its title (the fallback [[ORB-107]] scenario 2 already requires) and fetch the title only if the user grants access to that site when asked. To be designed in [[ORB-107]].

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| A stored `itemCount` drifts from the real number | A collection shows a wrong count | Repository tests for every write type | Only repositories write items, and they update counts in the same transaction; a schema upgrade can recount |
| Positions run out of precision in one gap | Two items swap places unexpectedly | The repository checks the gap before writing | Renumber that sibling list when the gap is below 1e-9 |
| A schema upgrade fails | The database does not open | Dexie rejects `db.open()`; the upgrade transaction rolls back | Screen error (T5) from the design; data stays at the old version; migration tests per version ([[ORB-103]]) |
| The browser evicts IndexedDB under storage pressure | Data loss | Not detectable by Ndabo afterwards | Automatic backups and the old-backup warning ([[ORB-116]]); whether `unlimitedStorage` or persistent storage protects extension data was not verified (open question 3) |
| The in-memory search list misses a change | A new item is not found until the page reloads | Test: add an item, then search for it | The list follows Dexie change notifications |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Primary keys | UUID from `crypto.randomUUID()`; auto-increment numbers; ULID (time-ordered) | **UUID.** Built in; never collides between two exports or devices, so restore and a later sync need no ID remapping. Auto-increment numbers collide as soon as two databases meet. ULIDs need a library, and their time order is not used: order comes from `position` and the time fields |
| Order of siblings | Midpoint numbers with occasional renumbering; whole numbers renumbered on every move; fractional-index strings | **Midpoint numbers.** One write per move (4–9 ms); renumbering on every move took 216 ms at 465 siblings. Fractional-index strings need a library for no measured gain |
| Top-level collections | `parentId` = space ID; `parentId` = `null`; a separate "root" flag | **Space ID.** `null` cannot be indexed, so it would need a second index and query; the space ID keeps one ordered index for both cases |
| Item counts | Count through the index on each render; store `itemCount`; count from the search list | **Store `itemCount`.** Index counts cost 317 ms per space at 50,000 items. Counting from the search list would force the whole list to load before the new tab can render |
| Search | In-memory substring; IndexedDB table scan; word-prefix multi-entry index; Fuse.js; MiniSearch; FlexSearch | **In-memory substring, no library.** Fastest measured. The table scan took 158 ms at 5,000. The word index made loading three to four times slower and matches only word starts. Fuse.js 7.5.0 took 560 ms at 50,000. MiniSearch 7.2.0 and FlexSearch 0.8.212 were last updated on npm in September 2025, which fails the Engineering Standards' 12-month maintenance rule, so they were not measured |
| Tabs of a session | Inside the session record; a separate table | **Inside.** Always read and restored together; one write per save |
| Per-browser flags | `localStorage`; `chrome.storage.local`; the `settings` table | **`localStorage`** for flags that should not travel with an export; needs no permission. `chrome.storage` needs the `storage` permission for no gain here |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | No remote code; no content scripts in M1; the database is reachable only from the extension's own origin |
| Privacy | No network call for data or search; favicons come through Chrome's Favicon API (§4.8); no analytics (NFR-002) |
| Reliability | Writes that touch several records (moves, counts, renumbering) run in one Dexie transaction; upgrades roll back on failure; backups ([[ORB-116]]) |
| Observability | Nothing remote (NFR-002). Errors reach the user through the error tiers of the design system |
| Cost | None: no server |
| Accessibility and localization | Not affected by the schema. Search lower-cases text and ignores accents: "cafe" finds "café" (open question 4) |

## 8. Testing and rollout

- [[ORB-103]] creates the database at version 1 with the schema of §4.1, the repositories, and a migration test (open an older version holding data, upgrade, compare).
- Repository tests need an IndexedDB implementation under Vitest or must run in the built extension; the choice is made in [[ORB-103]]. The spike's measurements become an end-to-end performance test: load 5,000 synthetic items in the built extension and check each §4.6 action stays under 100 ms.
- Dexie 4.4.7 (Apache-2.0, last updated on npm 2026-10-23) is added to `main` in [[ORB-103]], not before. The spike branch `spike/orb-102` stays local as a record until Aniki asks for it to be deleted.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How many collection levels can a user create in the interface? The data allows any depth; Chrome imports keep their own depth. **Answered in [[ORB-105]]:** one level for now, collections directly in a space (Aniki, 2026-11-15). The data model is unchanged, so deeper levels can come later without a migration | Aniki | [[ORB-105]] |
| 2 | Can `favicon` be requested as an optional permission at first use, so a fresh install shows no warning for it? **Answered in [[ORB-107]]:** yes, Chrome accepts it as optional (tested 2026-11-15); Aniki chose to make it required anyway | Claude | [[ORB-107]] |
| 3 | Is the extension's IndexedDB protected from eviction (by `unlimitedStorage` or `navigator.storage.persist()`)? **Answered in [[ORB-103]]:** Chrome's *Storage and cookies* guide says extension storage "can also be evicted under heavy memory pressure, although this is rare", and that `unlimitedStorage` "exempts extensions from both quota restrictions and eviction". Ndabo requests `unlimitedStorage` (no install warning) | Claude | [[ORB-103]] |
| 4 | Should search ignore accents ("cafe" finds "café")? Cheap to add to the search list; no story requires it. **Answered in [[ORB-112]]:** yes, both ways (Aniki, 2026-11-16) | Aniki | [[ORB-112]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First draft |
| 0.2 | 2026-11-15 | Written from the [[ORB-102]] spike: schema, IDs, ordering, counts, search, nesting, metadata, measurements |
| 0.3 | 2026-11-15 | Approved by Aniki |
| 0.4 | 2026-11-15 | Open question 3 answered in [[ORB-103]] (`unlimitedStorage`) |
| 0.5 | 2026-11-15 | Open question 1 answered in [[ORB-105]] (one collection level in the interface) |
| 0.6 | 2026-11-15 | Open question 2 answered in [[ORB-107]] (`favicon` can be optional; made required) |
| 0.7 | 2026-11-16 | Open question 4 answered in [[ORB-112]] (search ignores accents); §4.4 records the search as built |
| 0.8 | 2026-11-16 | Optional `view` field on collections ([[ORB-120]]) |
