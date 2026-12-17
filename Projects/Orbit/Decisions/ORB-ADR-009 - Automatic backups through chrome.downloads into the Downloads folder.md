---
type: adr
project: "[[Orbit]]"
adr: "009"
status: accepted
date: 2026-11-15
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-009 · Automatic backups through chrome.downloads into the Downloads folder

**Status:** accepted · **Date:** 2026-11-15 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

Removing the extension deletes its IndexedDB data (Brief Review §3.4), and the browser can lose it in other ways. FR-016 asks Ndabo to back up all data to a file **outside the browser, automatically**, and to warn when the last backup is missing or old. [[ORB-115]] already writes the whole database as one versioned JSON file. The question for the [[ORB-116]] spike: how can an extension write that file to disk **with no click each time**, which permissions does that need, and what does the user see?

## Decision drivers

- Unattended: works without a click on a day when only the background runs, and after a browser restart
- Works in Aniki's own Chrome and on managed (work) computers, not only in the test browser
- Fewest permissions and install warnings; no install warning for users who never turn backups on ([[ORB-ADR-006 - Design for Chrome Web Store publication from the start|ADR-006]])
- No network and no helper program outside the extension (NFR-002, ADR-002)
- The file lands where a person can find it and keep it out of the browser's reach

## Considered options

Tried on 2026-11-15 (throwaway test extensions outside the repository, never committed). Docs read on 2026-11-15: Chrome's *chrome.downloads* reference, *Permissions list*, *chrome.permissions* reference, and the blog post *Persistent permissions for the File System Access API*.

| Option | Pros | Cons |
| --- | --- | --- |
| A. **`chrome.downloads.download()` from the service worker**, to `Downloads/Ndabo/…` with `conflictAction: "overwrite"` | **Tried in Chromium 159, unattended:** two writes from the service worker landed in `Downloads/Ndabo/` with no click; the second overwrote the first in place. Works with the browser idle (no Ndabo page open). Can be an optional permission (only `debugger`, `declarativeNetRequest`, `devtools`, `geolocation`, `mdns`, `proxy`, `tts`, `ttsEngine` cannot) | Needs `downloads`: install warning *"Manage your downloads"*, shown when it is requested. Paths are relative to the Downloads folder only (absolute paths and `..` are errors). **With Chrome's "Ask where to save each file before downloading" on, it is not unattended:** the download stopped as `Unconfirmed ….crdownload` waiting for a Save As dialog (one run in two let the first write through). Each write shows in Chrome's download bubble; hiding it needs `downloads.ui`, same warning |
| B. **File System Access**: the user picks a folder once (`showDirectoryPicker`), the handle is stored in IndexedDB, later writes reuse it | Any folder, including one synced to another disk or cloud; no extension permission | **Failed in Aniki's Chrome 157 (Windows 11):** the folder picker closes on selection with `AbortError: The user aborted a request`, on the extension page and on `https://example.com` alike; `chrome://policy` shows no file-system policy, so the cause was not found. By the docs, write access lasts until the origin's last tab closes unless the user chooses "Allow on every visit" (Chrome 122+); asking again after a restart needs a click (reported, not verified here). Not available to the service worker for the first grant |
| C. Native messaging to a small program installed on the computer | Writes anywhere, fully unattended | A second program to build, sign and install for each operating system; install warning *"Communicate with cooperating native applications"*. Not tried |
| D. Browser-held storage: `chrome.storage`, Origin Private File System | No warning | Inside the browser profile: lost with the extension, which is the risk being covered. Rejected on that ground, not tried |
| E. A download from an extension page (the [[ORB-115]] export link) on a schedule | No permission | Needs an open Ndabo page; cannot overwrite (Chrome adds " (1)"); goes through the same "Ask where to save" dialog. Remains the manual export |

## Decision

We choose **A. `chrome.downloads.download()` from the service worker**, because it is the only option that wrote a file unattended in testing, and it needs nothing outside the extension.

- `downloads` is an **optional permission**, requested when the user turns automatic backups on (a click on "Set up backups"); users who never do see no warning.
- Files go to a folder `Ndabo` inside the user's Downloads folder; the export format is [[ORB-115]]'s. How many files are kept, how often and how the schedule runs belong to [[ORB-117]].
- Because Ndabo cannot read Chrome's "Ask where to save" setting, [[ORB-117]] must notice a backup that does not finish, tell the user how to fix it, and show the FR-016 warning when the last backup is old.

**Accepted by Aniki on 2026-11-15 as a compromise:** automatic backups go to the default folder only, and users cannot choose where they are stored yet. FR-016 is therefore only partly met. Choosing the folder is tracked in [[ORB-123]], which starts by repeating the File System Access check on another laptop.

## Consequences

- Good: backups happen with Chrome idle and no Ndabo tab open; the file sits in a folder people already know and back up.
- Good: no install warning for users who do not turn backups on; no helper program, no network.
- Bad: users who keep "Ask where to save" on get a Save As dialog for every backup, or must turn it off; the setup screen must say so.
- Bad: the file can only go under Downloads; to keep it elsewhere (another disk, a synced folder) the user moves or syncs that folder themselves.
- Bad: each backup appears in Chrome's download bubble. Hiding it (`downloads.ui`) is not proposed: it adds nothing to the warning but hides every other extension's and site's downloads too.
- Bad: removing Ndabo leaves the backups on disk (intended), and still deletes the data inside the browser.

## Confirmation

[[ORB-117]]: an end-to-end test turns backups on, triggers a scheduled backup from the service worker with no page open, and finds the file under the Downloads folder; a manual check in Aniki's Chrome with "Ask where to save" both off and on. Revisit if Chrome changes File System Access for extensions or the folder picker starts working in Aniki's Chrome.

## Links

- [[ORB-116]] · [[ORB-117]] · [[ORB-115]] · FR-016 ([[Orbit - PRD]])
- chrome.downloads: https://developer.chrome.com/docs/extensions/reference/api/downloads
- Permissions list: https://developer.chrome.com/docs/extensions/reference/permissions-list
- chrome.permissions: https://developer.chrome.com/docs/extensions/reference/api/permissions
- Persistent permissions for the File System Access API: https://developer.chrome.com/blog/persistent-permissions-for-the-file-system-access-api
