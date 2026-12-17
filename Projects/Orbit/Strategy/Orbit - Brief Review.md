---
type: research
project: "[[Orbit]]"
status: draft
owner: Aniki
version: 0.3
created: 2026-11-14
updated: 2026-11-14
tags: [orbit, research, review]
---
# Orbit - Brief Review

| | |
| --- | --- |
| **Status** | Draft · version 0.2 |
| **Owner** | Aniki |
| **Upstream** | The product brief (filed as [[Orbit - PRD\|PRD]], [[Orbit - Capability Map\|Capability Map]] and [[Orbit - Roadmap\|Roadmap]]) and Grok's feedback on it, both supplied by Aniki on 2026-11-14 |
| **Downstream** | [[Orbit - PRD\|PRD]] · [[Orbit - Roadmap\|Roadmap]] · [[Orbit - Risk Register\|Risk Register]] · [[Orbit - Decision Log\|Decision Log]] |
| **Researched** | 2026-11-14, public web pages only. Statements marked *(to verify)* come from general knowledge of the extension platform and were not checked against documentation that day |

## 1. Verdict

**Build it, but not the way the brief orders it.** The idea is sound for one specific reason: you are the user, it costs nothing to run while it stays local, and it needs only Chrome and the Windows machine you already have. The brief's weakness is that it is an inventory, not a plan: 763 capabilities across 17 domains ([[Orbit - Capability Map]]), with a release order that makes you wait until Release 0.5 for the product to solve the five daily problems it names.

Three things matter more than anything else in this review:

1. **Re-cut the first milestone as a thin slice across all five daily problems** (§4), so Orbit is your real new-tab page within the first weeks instead of a bookmark grid.
2. **Decide now whether Orbit is ever going on the Chrome Web Store.** The brief and Grok both missed that the store's rules constrain an all-in-one extension: single purpose, new-tab search, and no remotely hosted code (§3). None of this affects an extension you load yourself; all of it affects the "future audience" row of the brief.
3. **Treat data loss as the top technical risk, not storage quota.** A local-first product with no account loses everything when the extension is removed. Automatic backup belongs in the first milestone, not in Release 1.0 (§3.4).

## 2. What the brief gets right

| Point | Why it holds |
| --- | --- |
| Local-first, no account, export at any time | Removes every running cost until sync exists, and is the clearest difference from Workona-style products that lock spaces behind a plan (§5) |
| A flexible resource model instead of a bookmark table | Tabs, sessions, notes and tasks attach to the same containers; retrofitting this later means a data migration on your own data |
| Schema migrations from the first release | You will be your own production database from week one |
| Building for yourself first | No onboarding, no support, no store review, and every annoyance is a bug report |
| "Tab Bankruptcy" and the command palette as signature features | They are the two capabilities that tie bookmarks, live tabs and sessions together; most competitors do one side |
| Milestones without deadlines | Honest for a side project next to a full-time job |

## 3. What the brief and Grok both missed

### 3.1 Chrome Web Store "single purpose" policy

Chrome requires an extension to have one purpose: either a narrow subject area or a narrow browser function, and Google's own examples of a browser function are the new tab page and tab management, listed as separate items. An extension whose purpose is the new tab page may offer several functions *on that page*, but a contributor to the official extensions forum noted that the store's troubleshooting guidance names "a new tab page plus toolbar-button functionality" as an example of a violation.

What this means for Orbit:

- As a personal, self-loaded extension: nothing. The policy is a store rule.
- As a published extension: the purpose has to be stated as one thing (for example "a workspace for your saved pages and tabs") and every feature must visibly serve it. The capabilities furthest from any single purpose are the website blocker, finance widget, password-manager integration, universal clipboard, calculator, habit tracker and distraction monitoring.
- The brief's three surfaces (new tab, popup, side panel) are exactly the combination reviewers look at. The outcome of a review cannot be predicted from here; it is a risk to plan for, not a certainty.

Sources: Chrome for Developers, *Extensions quality guidelines FAQ* (developer.chrome.com/docs/extensions/mv3/quality_guidelines); chromium-extensions forum thread "Extensions a single purpose?" (Oct 2021). Read 2026-11-14.

### 3.2 New-tab search must respect the user's default search engine

The same guidelines say a new tab page that includes search must use the Chrome Search API so the user's own default engine is used. A developer reported in December 2024 that an open-source new-tab extension was flagged (reference "Red Argon") for offering its own search-engine switcher on the page.

The brief's dashboard includes "configurable search provider", "Google, Bing, DuckDuckGo and other search providers", "custom search engines" and a "search engine selector". For a published build these need redesign: one web search box through the Chrome Search API, and Orbit's own search limited to Orbit's content.

Sources: same FAQ; chromium-extensions thread "Seeking Clarification on Single Purpose Policy and Search API for NTP Extension" (13 Dec 2024). Read 2026-11-14.

### 3.3 No remotely hosted code under Manifest V3

Manifest V3 requires every piece of executable code (JavaScript, WebAssembly) to ship inside the extension package; anything loaded from elsewhere is "remotely hosted code" and is rejected in review (reference "Blue Argon"). Libraries that pull a script from a CDN trigger it too.

Capabilities in the brief that collide with this as written: the plugin system, custom widgets written by others, the integration marketplace, "custom actions", and the "Custom HTML" widget if it may contain scripts. Custom CSS and theme import/export are data, not code, and should be fine *(to verify)*. The "Website embed" and "Custom iframe" widgets face a different limit: many sites refuse to be shown inside a frame *(to verify)*.

A plugin ecosystem is therefore not a later feature to schedule; it is an open design problem (declarative widgets configured with data, or a sandboxed frame) that may not have a store-compliant answer.

Source: Chrome for Developers, *Deal with remote hosted code violations* (developer.chrome.com/docs/extensions/develop/migrate/remote-hosted-code). Read 2026-11-14.

### 3.4 Removing the extension deletes the data

Chrome's storage documentation states that an extension's local data is cleared when the extension is removed. For a product whose promise is "users own their data" and which has no account, one uninstall, a broken profile or a reinstall is total loss.

Consequences:

- **Automatic backup to a file outside the browser moves to the first milestone.** The brief has manual backup in 0.1 and "daily backups" only in 0.6.
- While you run an unpacked development build, the extension's identity can change when its folder moves, which would orphan the database; pinning the extension ID in the manifest avoids it *(to verify)*.
- Grok's storage paragraph (10 MB for `chrome.storage.local`, about 100 KB for `chrome.storage.sync`) is accurate, and Chrome's documentation confirms both figures, but it is the lesser issue: the brief already chooses IndexedDB, so quota is rarely the limit. Loss is.

Source: Chrome for Developers, *chrome.storage* API reference (developer.chrome.com/docs/extensions/reference/storage). Read 2026-11-14.

### 3.5 The name is taken, several times, for the same kind of product

A search of the Chrome Web Store on 2026-11-14 found "Orbit" (a new-tab page of links), "Orbit Workspace" (workspaces, saved tabs, tab groups), "Orbit Station — New Tab OS" (offline new-tab workspace with stacks, notes, to-dos and a focus timer), "Orbits" (vertical tabs and spaces) and the older "Orbit Newtab". Most have very few users, but the names and descriptions are close to this product.

"Orbit" works as the project's internal name. A public release needs a distinct name, chosen before a store listing, domain or logo exists.

### 3.6 The brief contradicts itself in a few places

| Brief says | Brief also lists | Tension |
| --- | --- | --- |
| No unnecessary external dependencies; offline wherever possible | Weather, Unsplash, finance, GitHub, calendar, Notion, Slack and 15 other integrations | Each one is an outside service with its own keys, limits and terms. Calendar and Drive style integrations normally need a registered developer app *(to verify per service)* |
| No mandatory account; accounts "not necessary initially" | Sharing, public links, collaboration, roles | These cannot exist without a server and identity. They are a different product phase, not a later release of the same one |
| Minimal browser permissions | Browser history, downloads, page content capture, broken-link checking across all sites | Broad permissions produce the install warnings that make users distrust an extension. Request them only when the feature is switched on *(optional permissions, to verify)* |
| No feature should compromise the reliability of existing features | 763 capabilities, one developer | The rule and the inventory cannot both hold without a much shorter "doing" list |
| "I would not start coding until the core data model is clear" | "Build for yourself, improve through use" | Resolve with a short spike (§4), not months of specification |
| Workspace → Space → Collection → Folder → Item | "Workspace and Space don't necessarily need to be two levels" | This is the core of the data model and is still undecided. Decide before the first schema |

### 3.7 The inventory is smaller than it looks, and some of it should never be built

- Exact duplicates across domains include: conflict resolution, crash recovery, change history, custom keyboard shortcuts, dashboard templates, search history and search suggestions. Near-duplicates include smart collections (domains 1, 2 and 12), duplicate detection (2 and 12), broken-link detection (2 and 12), automatic tab grouping and archiving (3 and 12), workspace templates (1 and 17).
- Candidates to move to an explicit **"not doing"** list, because they are another product, carry privacy risk, or serve nobody yet: collaboration and team workspaces, public API and webhooks, integration marketplace, finance widget, password-manager integration, distraction monitoring and "time spent browsing", video backgrounds, custom cursor effects, website blocker.
- A "not doing" list is worth more to this project than the 763-row inventory. The inventory is kept in full in the [[Orbit - Capability Map]] so nothing is lost by saying no.

## 4. Recommended change to the plan

### 4.1 A first milestone that covers all five daily problems

The brief's order is bookmarks (0.1), more bookmarks (0.2), tabs (0.3), dashboard (0.4), tasks and command palette (0.5). Global search arrives in 0.2, tab saving in 0.3 and the command palette in 0.5, so three of the five daily problems wait for months.

Proposed first milestone, one thin capability per problem:

| Daily problem (from the brief) | Thinnest useful capability |
| --- | --- |
| Where do I put this website? | Save the current page into a collection from the popup and a keyboard shortcut |
| Where did I save that website? | One search box over saved items and open tabs, opened by a shortcut (the seed of the command palette) |
| Why do I have so many tabs open? | Save all tabs of the window as a session and close them; restore a session |
| What do I need when I open my browser? | New-tab page showing spaces, collections and recent items |
| How do I keep everything organized? | Spaces and collections with drag-and-drop; import of existing Chrome bookmarks |
| *(added by this review)* How do I not lose it? | Versioned JSON export and import, plus automatic backup to a file |

Everything else in Releases 0.1 to 0.5 then deepens a slice that is already in daily use. This is a proposal: the [[Orbit - PRD|PRD]] and [[Orbit - Roadmap|Roadmap]] still record the brief's original order until you decide (open question 3).

### 4.2 A one-week spike before the first schema

Settle by building, not by writing: the container hierarchy (how many levels), one resource table versus one table per type, a migration run on real data, search speed over a few thousand imported bookmarks, and the backup file format.

### 4.3 Technology

- Your personal-project default is ASP.NET for the backend and React/Next.js for the frontend. Until sync exists Orbit has **no backend**, so ASP.NET has no role before then; it becomes relevant only if you build a sync server.
- For the interface, React with TypeScript fits. Next.js does not: an extension's pages are static files inside the package, with no server to render or route. Recommendation: React + TypeScript with an ordinary bundler; record it as an ADR when chosen (open question 6).
- Background work (scheduled backups, feed refresh, link checking, automatic tab archiving) has to be designed around a background worker that the browser stops when idle, woken by alarms and events *(to verify limits)*. Grok's remark that Manifest V3 makes long-running work harder is correct and affects Releases 0.6, 0.8 and 0.9 most.
- Firefox, in the brief for Release 1.0, has its own sidebar and background model *(to verify)*; the brief's rule to wrap browser APIs behind one interface is the right preparation and costs little if done from the start.

### 4.4 Sync without breaking "free"

`chrome.storage.sync` holds about 100 KB in total, so it can carry settings at most. Two ways to keep the promise when sync becomes necessary: file-based sync through a folder the user already syncs (their own Drive, OneDrive or Dropbox folder), which costs you nothing, or a small self-hosted server for yourself. A hosted sync service for the public is the first thing in the whole brief that costs money every month; decide its funding before building it, not after ([[ORB-ADR-001 - Every feature free, no paid tiers, no ads|ADR-001]]).

## 5. Competitor facts checked

| Product | Free plan | Paid plan | What it means for Orbit | Source, read 2026-11-14 |
| --- | --- | --- | --- | --- |
| Workona | Up to 5 workspaces; spaces over the limit are locked; a per-space "complexity" limit on sections | Pro from $7 per month: unlimited workspaces, templates | Unlimited local spaces is a real difference | Workona pricing page (read on a workona.com subdomain) and Help Center "Subscriptions & Billing". Some third-party sites still list 10 free workspaces |
| Raindrop.io | Unlimited bookmarks, collections and devices, no time limit | Pro adds full-text search, web archive, reminders, annotations, duplicate and broken-link finder, daily backups, AI. About $3 per month according to third-party pricing pages (not read from raindrop.io itself) | "Free bookmarks" is **not** a difference; Raindrop already gives that. The difference would be the Pro list, free and local, which is the expensive part of the brief (Release 0.7) | raindrop.io/pro/buy, help.raindrop.io |

Grok's statement that most competitors "use free tiers with hard limits" is true of Workona and only partly true of Raindrop. Toby, tabExtend, Start.me, Momentum, Stackboard, Session Buddy and OneTab were **not** checked; a proper competitor research note (as done for [[Social Proof Platform]]) is a follow-up if you want it.

## 6. Grok's feedback, point by point

| Grok's point | Assessment |
| --- | --- |
| Strong philosophy; real problems; good architecture instincts; sensible incremental roadmap | Agree on the first three. Disagree on the roadmap: incremental, but ordered by feature domain instead of by daily problem (§4.1) |
| Scope is enormous | Agree; its strongest point. Now quantified: 763 capabilities |
| Storage limits: 10 MB local, about 100 KB sync | Figures correct. Emphasis misplaced: with IndexedDB the risk is loss on removal, not quota (§3.4) |
| Web archiving and full-text search are heavy | Agree. They are also exactly what Raindrop charges for (§5), so they are both the costliest and the most differentiating part |
| Competition is mature; switching cost is high | Agree, and irrelevant for now: the only user who must switch is you |
| "Free forever" sustainability | Agree for sync, archiving and AI. Overstated before then: a local extension has no running cost. The brief already raises this |
| Adoption friction and onboarding | True, premature. Defer until someone other than you uses it |
| Prioritise ruthlessly; polished 0.5 beats half-finished 0.9 | Agree |
| Nail the data model; exceptional command palette | Agree; move the palette's seed into the first milestone |
| Design for thousands of items | Agree; test it in the spike with your own imported bookmarks |
| Not mentioned by Grok | Store single-purpose policy, new-tab search rule, remotely hosted code, data loss on removal, the name collision, the brief's internal contradictions (§3) |

## 7. One wider consideration

This vault already holds five other projects ([[QR Platform]], [[Social Proof Platform]], [[Mboa Safe]], Site Checker, [[Anti-Theft App]]). Orbit is designed to earn nothing and to run for years. Its advantage is that it can be built today on the machine you have and used the same day. Its cost is attention taken from the others. Open question 5 (hours per week) is where that trade-off gets decided.

## 8. Decisions needed from Aniki

| # | Question | Why it matters | Needed by |
| --- | --- | --- | --- |
| 1 | Is Orbit meant for the Chrome Web Store one day, or personal only? | Decides whether §3.1 to §3.3 are constraints from day one | Before DD-001 |
| 2 | How many container levels: Workspace, Space, Collection, Folder? | Core of the data model | Before the first schema |
| 3 | Accept the re-cut first milestone (§4.1)? | Rewrites PRD §5 and the Roadmap | Before epics and stories |
| 4 | Public name, if question 1 is yes | "Orbit" is taken several times (§3.5) | Before any listing or logo |
| 5 | Hours per week for Orbit, next to the other projects | Needed to size the roadmap | Before the roadmap is dated |
| 6 | Confirm React + TypeScript, no Next.js, no backend before sync | Recorded as an ADR | Before the spike |
| 7 | Which capabilities go on the "not doing" list (§3.7)? | Keeps the rule "no feature compromises reliability" achievable | Before M2 |

### Answers received on 2026-11-14

| # | Answer | Recorded in |
| --- | --- | --- |
| 1 | Aniki wants a real, original public name, which implies publication. Treated as "design for the store from the start", pending his explicit confirmation | [[ORB-ADR-006 - Design for Chrome Web Store publication from the start\|ADR-006]] (proposed) |
| 2 | "Go with the recommended": three levels, Space → Collection (nestable) → Item | [[ORB-ADR-005 - Three container levels - Space, Collection, Item\|ADR-005]] (accepted) |
| 3 | Yes to the re-cut first milestone | [[Orbit - PRD\|PRD]] 0.2 §5.1 · [[Orbit - Roadmap\|Roadmap]] 0.2 · epics E01 to E05, stories ORB-101 to ORB-119 |
| 4 | **Ndabo**, chosen by Aniki from §9 | PRD 0.3, answered question 8 |
| 5 | Variable: free time only, 30 minutes to 8 hours on a given day | Roadmap §2 |
| 6 | Stack researched and accepted by Aniki | [[ORB-ADR-004 - WXT, React and TypeScript with Dexie on IndexedDB\|ADR-004]] (accepted) |
| 7 | Not answered yet | — |

## 9. Public name candidates

"Orbit" stays the internal project name (the vault never renames). It cannot be the public name: at least five Chrome extensions of the same kind already use it (§3.5).

**What was checked, and what was not.** For each candidate, one web search on 2026-11-14 for a browser extension or software product of that name. This is not a trademark search, not a search inside the Chrome Web Store or Firefox Add-ons, and not a domain check. Do those three before committing to a name.

| Candidate | Where it comes from | Search result, 2026-11-14 | Notes |
| --- | --- | --- | --- |
| **Ndabo** | Duala word for "house", as Claude understands it: the place your browsing lives. Aniki to confirm the meaning and spelling | No extension or software product of this name surfaced | **Chosen by Aniki on 2026-11-14.** Five letters, easy to say in French and English, and in the same family as Mboa Safe |
| **Portolan** | A medieval sailors' chart of harbours and the routes between them: a map of the places you return to | No browser extension of this name surfaced | Distinctive and international; needs one line of explanation |
| **Tabstead** | Coined: "tab" + "homestead" | No product of this name surfaced. Nearest existing names: "Tabstay" and "Tab Steward", both small Chrome extensions | Self-explanatory, but ties the name to tabs while the product is broader |
| **Rondavel** | The round house found across southern Africa | No browser extension of this name surfaced | Original; longer and less obvious to spell |

**Update 2026-11-15:** Aniki asked Duala-speaking friends, and none of them knew the word. The statement above that "Ndabo" means "house" is withdrawn as unverified. Ndabo is kept as a name with no meaning: it is not translated and the logo does not illustrate a meaning.

Names considered and dropped because they are plainly in use for similar products: Orbit, Workspace, Stack or Stash variants (Stackboard), Perch, Nest, Haven, Dock.

## Sources

All read 2026-11-14.

- Chrome for Developers, *Extensions quality guidelines FAQ* (single purpose; new tab page and search): https://developer.chrome.com/docs/extensions/mv3/quality_guidelines
- chromium-extensions forum, "Extensions a single purpose?" (Oct 2021): https://groups.google.com/a/chromium.org/g/chromium-extensions/c/qYvkSMYBfMs
- chromium-extensions forum, "Seeking Clarification on Single Purpose Policy and Search API for NTP Extension" (Dec 2024): https://groups.google.com/a/chromium.org/g/chromium-extensions/c/eqDa2hljNJs
- Chrome for Developers, *Deal with remote hosted code violations*: https://developer.chrome.com/docs/extensions/develop/migrate/remote-hosted-code
- Chrome for Developers, *chrome.storage* reference: https://developer.chrome.com/docs/extensions/reference/storage
- Workona, pricing page and Help Center "Subscriptions & Billing": https://www.workona.com/help/subscriptions-billing/
- Raindrop.io, Pro plan page and help centre: https://raindrop.io/pro/buy · https://help.raindrop.io/premium-features
- Chrome Web Store listings: "Orbit Workspace" https://chromewebstore.google.com/detail/fppmdkfmppjkjngfdedpldgjmpahhija · "Orbit" https://chromewebstore.google.com/detail/alnaikajhcedeogppgeblkccmpmjngjg · "Orbit Station — New Tab OS" https://chromewebstore.google.com/detail/orbit-station-%E2%80%94-new-tab-o/nnomnpbgjlhpnjgfafieobpbfbghmakg
- Grok's feedback on the brief, supplied by Aniki on 2026-11-14 (not a checked source; assessed in §6)

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First draft |
| 0.2 | 2026-11-14 | Aniki's answers recorded; §9 name candidates added; Ndabo chosen; ADR-004 accepted |
| 0.3 | 2026-11-15 | §9: the meaning "house" for Ndabo withdrawn as unverified; the name is kept without a meaning |
