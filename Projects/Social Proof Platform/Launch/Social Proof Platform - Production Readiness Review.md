---
type: checklist
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-31
tags: [social-proof-platform, checklist]
---
# Social Proof Platform - Production Readiness Review

**Result on 2026-12-31: not ready to open to real customers.** The software passed what can be checked without a server. What is missing is a real server, the legal answers, and a few checks by hand. They are listed in section 6.

| | |
| --- | --- |
| **Release checked** | Backend `3b5460a`, web app `6d6330f` (first version, with voice, tags and reminders) |
| **Where** | A cloud computer with stand-ins for the database service, the file storage, the email service and the alarm service |
| **How to read it** | Ticked: proven, with the evidence beside it. Not ticked: not proven, with the reason |

## 1. Design and decisions
- [ ] Design docs for shipped parts are approved and match what was built. *DD-001, the PRD, the threat model and the DPIA are still drafts. Two known differences from DD-001 and ADR-003: public pages share the dashboard's address instead of having their own, and widget data comes from the API behind a CDN instead of from files in storage*
- [x] No ADR the release depends on is still proposed. *All 11 are accepted*

## 2. Reliability and operations
- [x] Rollback exercised this release. *In the rehearsal: 3 s, and none of 50 visits failed during the update and the rollback. A release that cannot start was taken back by itself*
- [ ] Every alert has a tested runbook. *Each alarm has a first step in `deploy/README.md`, and the alarms went off in the rehearsal. The steps themselves were not tried, no real alarm has reached a person, and the Incident Response document is still a template*
- [ ] SLOs measured and met. *Availability can only be measured online. The SLO document is still a template*
- [x] A first look at load. *100 visitors at once, 8 s for each page: no errors. 95% of answers within 0.6 s for pages and 0.12 s for data, on a computer with 4 processors. The rented server will be smaller, so repeat it there*

## 3. Data
- [ ] Backups off-site; restore tested within 30 days. *The restore passed in the rehearsal, also after losing the database and the files, and repeated the deletions and withdrawals made after the backup. That was with a handful of testimonials and a stand-in for the storage. The 4-hour limit must be proven on the real server with `./spp drill`*
- [x] Retention and deletion verified. *Tests cover erasure after withdrawal, account deletion and the replay after a restore. The rehearsal showed that backups older than 35 days are erased*

## 4. Security and privacy
- [x] Threat model reviewed. *Checked against the code by Claude on 2026-12-31. Dexter has not reviewed it yet*
- [ ] DPIA reviewed and legal review done. *Not done. The privacy notice, terms and data agreement are drafts, and Cameroon's law on sending personal data abroad needs a lawyer's answer before real customers' data goes on a server in the EU*
- [x] No secrets in repositories; security headers verified. *Searched the whole history: only test passwords. The rehearsal checks the headers. No known weakness in the packages of either project*
- [x] One business cannot reach another's data (NFR-005). *A test finds every address of the API by itself and tries it signed out, as another business, and with another business's identifiers. A new address is included automatically*

## 5. Product and support
- [ ] Milestone exit criteria met. *J1 to J6 pass in French and English (table below). Still needed: 5 businesses showing a real testimonial, the legal answers and the beta interviews*
- [ ] Help and support contact published in the project's languages. *No contact address exists yet*

### Journeys J1 to J6 by browser

| Browser | Result |
| --- | --- |
| Chromium test build of Playwright 1.66.1 (the engine of Chrome and Edge) | Pass, computer and phone size |
| Firefox 162 | Pass, computer and phone size |
| WebKit test build (the engine of Safari) | Pass, computer and phone size. Not the same as a real iPhone |
| Chromium 138, for older Android phones | The customer's and visitor's pages pass at phone size. Chrome 138 is reported to be the last one for Android 8 and 9 |
| Edge itself, real Safari, real phones, the version before the current one | Not tried |

Each browser ran about 130 tests. The microphone was a pretend one everywhere.

### Other measured limits

| Limit | Result |
| --- | --- |
| Customer's page at most 200 KB, usable within 5 s on a slow connection (NFR-002) | 197.5 KB. Writing is possible after 0.5 s, sending after 5.2 s |
| Widget script at most 15 KB (NFR-001) | Under 6 KB |
| Accessibility (NFR-008) | The automatic check passes on 15 pages, light and dark, on a screen 320 pixels wide. Writing, withdrawing and deleting a testimonial work with the keyboard alone in Chromium and Firefox. **No screen reader was tried** |
| Widgets keep working when the app is down (NFR-004) | **Not proven.** Needs the real CDN, and by its settings only for up to one hour |

## 6. What is still needed before opening

**Decisions and answers only Dexter can get**
1. A name and domain, a server, and an email provider (`deploy/README.md` has the proposal).
2. A lawyer's review of the three legal texts and the question about data abroad.
3. The company details and a contact address for the legal pages and for support.

**On the real server**, the list "Check on the real server before opening" in `deploy/README.md`: a real alarm, the restore drill, a widget with the app stopped, emails arriving in Gmail, the leaked-password service, the file storage.

**By hand, once**
- The customer's page on a real iPhone and a real Android phone, with a voice recording.
- The customer's page with a screen reader (VoiceOver or TalkBack).
- The widget on a real WordPress and a real Shopify site.
- An export with French accents opened in Excel.

## 7. Found and fixed in this review

- The private link page and the voice buttons were wider than very small screens.
- Someone with an IPv6 connection could get around the limits on sign-in attempts and submissions by changing address. The whole connection now counts as one.
- Pages may now load only our own files, which limits the damage if someone manages to insert foreign code.

## 8. Risks proposed for acceptance during the closed beta

| Risk | Why it seems acceptable | Revisit |
| --- | --- | --- |
| The browser rule for scripts still allows scripts written inside the page | A stricter rule needs every page to be built again for each visit. No place was found where a visitor's text becomes code | Before paid launch |
| If someone signs up with another person's email and that person clicks the link, the account opens with the stranger's password | The email says to ignore it if it was not you | Before paid launch |
| Someone can block an owner's sign-in for a while by entering wrong passwords | Resetting the password unblocks it | Before paid launch |
| Many wrong passwords sent at the same moment may be counted as fewer (seen in the code, not tried) | The limit for each connection still stops them | Before paid launch |
| No limit on the number of businesses for one account | Closed beta | Before paid launch |
| The keys that protect sign-in cookies are stored unencrypted in the database | Whoever can read the database already has the data | Before paid launch |
| Two-factor sign-in is not offered to owners | Already accepted in the threat model | Before paid launch |
| One "transaction error" without details appeared once on the Mac on 30 December, cause unknown | Not seen again in the runs here | If it returns |
| With widely spaced letters on a 320-pixel screen, two dashboard pages are up to 10 pixels too wide | Outside NFR-008, which covers the customer's page, the public page and widgets | Later |

## Sign-off

| Release | Date | Accepted risks | Decision |
| --- | --- | --- | --- |
| `3b5460a` / `6d6330f` | 2026-12-31 | Section 8, proposed; Dexter has not decided | Proposed by Claude: **No-go** until section 6 is done |
