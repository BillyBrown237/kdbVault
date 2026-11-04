---
type: glossary
project: "[[QR Platform]]"
status: approved
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, glossary]
---
# QR Platform - Glossary

One meaning per term, used the same way in every document, in code and in the UI. If a document needs a new term, add it here first.

| Term | Meaning |
| --- | --- |
| **Static code** | A QR code whose content (URL, Wi-Fi details, contact…) is encoded directly. Works forever without the platform; cannot be changed after printing. |
| **Dynamic code** | A QR code that encodes a short link on `SHORT_DOMAIN`. Its destination can be changed after printing. |
| **Short ID** | The random 7-character identifier in a short link (`qrp.example/x7Kp2Qa`). |
| **Slug** | A human-chosen short ID (`qrp.example/menu-mama-ngono`). Same rules as a short ID. |
| **Tombstone** | A short ID whose code or page was deleted. Kept forever, holding no personal data, so it is never reissued. |
| **Destination** | Where a dynamic code sends the scanner. |
| **Route** | The redirect service's view of a short ID: state, mode, destination, rules, version. |
| **Redirect rule** | A condition (device, country, language, time, scan number, split) that picks a different destination. |
| **System page** | A page served by the redirect service instead of a destination: paused, expired, deleted (neutral), blocked (warning), not found. |
| **Interstitial** | A page shown before redirecting: password, consent for opt-in tracking, or safety warning. |
| **Link-in-bio page** | A hosted page with a profile and a list of links, reached through its own short link. |
| **Workspace** | The container that owns codes, folders and pages. Every user has a personal one; teams (M3) add members to it. |
| **Scan event** | One request to a short link. Not the same as one person. |
| **Visitor hash** | A one-day pseudonymous value used to count distinct visitors per day; unusable after its daily salt expires. |
| **Distinct visitors (daily)** | Count of distinct visitor hashes for one code in one UTC day. Longer periods show the sum of daily values, labeled as an estimate. |
| **Live code** | A dynamic code or page with at least one scan or view in the trailing 7 days. The north-star metric. |
| **Fair use** | Limits on creating and editing to protect the platform. Never applied to scans of existing codes. |
| **Design document** (QR) | The versioned JSON describing how a code looks (colors, shapes, logo, frame). Not to be confused with a design doc (below). |
| **Design doc** | A technical design proposal (`DD-nnn`) reviewed before building a system. |
| **Quiet zone** | The empty margin around a QR code that scanners need. |
| **Error correction** | The share of a code that can be damaged or covered (by a logo) and still decode: L 7%, M 15%, Q 25%, H 30%. |
| **Scannability check** | Contrast, logo coverage and a render-then-decode test run before download. |
| **SLI / SLO / error budget** | A measured indicator of service health; the target for it; the amount of failure the target allows over 30 days. |
| **Outbox** | A table where a module records events in the same transaction as its change, delivered later by the worker. |
| **Operator** | The person running the platform (today, Aniki), with access to the admin area. |
| **APP_DOMAIN / API_DOMAIN / SHORT_DOMAIN** | Configuration names for the website, the API and the short-link domain, until the brand is chosen. |
