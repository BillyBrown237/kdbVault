---
type: adr
project: "[[FarmPulse]]"
adr: "020"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-020 · React and TypeScript for the web console

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

From M3, some people work at a desk: Aniki runs the platform, an owner or an accountant wants to read the farm's figures on a large screen (FR-115), and later a cooperative follows its members and a large farm its sites. They need a web application. February 2026 chose Next.js, July 2026 chose React with TypeScript and Vite.

## Decision drivers

- All pages are behind a sign-in, so search engines do not matter
- The console talks only to the API, like any other client
- One person maintains it beside a phone app and a backend
- Nothing extra to run on the server if possible

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **React and TypeScript, built with Vite** | Plain files, served by the same web server as the rest. Large choice of components. Aniki already uses React | No ready-made structure: routing and data loading must be chosen |
| Next.js (February 2026) | Structure included. Aniki uses it in other projects | One more program to run and update. Its main strength, pages built on the server, is not needed here |
| Blazor | C# everywhere, rules shared with the backend | Smaller choice of components. Aniki's web experience is in React. July kept it only for a team that knows nothing but .NET |
| Compose Multiplatform for the web | Same code as the phone app | The console is made of large tables and forms, which is not what the phone app is |

## Decision

We choose **React and TypeScript, built with Vite**. It comes from Aniki's July 2026 architecture and is accepted.

- The console is static files. It has no server of its own and holds no secret.
- It has no rule of its own. It uses the API and shows what the API allows. Hiding a button is a comfort; the API decides.
- **One application, two separate areas:** the platform console ([[FP-192]]) and the web view of a farm ([[FP-253]]). They share components and translations. They have different addresses, sessions and API routes, so a right in one gives nothing in the other.
- The set of features of February 2026 is kept for the console: users, farms, audit log, platform figures, packs and message templates (FR-078 to FR-081).
- The code follows the [[Engineering Standards]] for TypeScript: strict types, folders by feature, no text outside the language files.
- French and English from the first page, WCAG 2.2 AA.

## Consequences

- Good: nothing more to run. Deploying the console means copying files.
- Good: the API stays complete, because the console cannot go around it. The public API of M6 benefits.
- Bad: a third language in the project, after C# and Kotlin.
- Bad: figures shown in the console come from the server, never calculated again in TypeScript. Otherwise a third version of each calculation would appear.
- Bad: the public website, if there is one, is a separate subject. This console is not made for search engines.

## Confirmation

- [[FP-192]] delivers the console with its sign-in, as static files.
- A review of the first pages finds no calculation of count, cost or profit in the browser.
- Reconsider if the console needs public pages that search engines must read.

## Links

- [[FarmPulse - DD-001 System Architecture|DD-001]] · [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]] · [[FP-193]] · [[FP-195]] · [[FP-196]] · [[FP-197]]
