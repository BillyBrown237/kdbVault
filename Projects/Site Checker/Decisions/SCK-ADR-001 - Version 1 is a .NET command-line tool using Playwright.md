---
type: adr
project: "[[Site Checker]]"
adr: "001"
status: proposed
date: 2026-11-14
deciders: [Aniki]
tags: [site-checker, adr]
---
# ADR-001 · Version 1 is a .NET command-line tool using Playwright

**Status:** proposed · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Site Checker - Decision Log|Decision log]]

## Context and problem

The tool must fetch a page's server HTML, render the same page in a real browser, compare them, and write reports. It has to be usable within days, alongside daily outreach. Aniki's own projects use ASP.NET on the backend and React/Next.js on the frontend.

## Decision drivers

- Usable within about 2 days of work
- Needs a real browser engine to render client-side pages
- Fits Aniki's stack and the [[Engineering Standards]] (C# rules, allowed licences)
- Can grow into the monthly-care service and a dashboard later without a rewrite

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| .NET console app with Playwright for .NET and AngleSharp | Aniki's backend stack; the check logic moves unchanged into an ASP.NET service later; one language | Playwright needs its browser downloaded once; console output only |
| Node.js script with Playwright | Playwright's main platform; many examples | A second backend language to maintain; logic must be rewritten for an ASP.NET service |
| ASP.NET API plus Next.js dashboard from the start | The end shape; nicer to use | Several days of setup before the first useful run; delays outreach |

## Decision

We choose **.NET console app with Playwright for .NET and AngleSharp**, because it is the fastest route to a useful run in Aniki's own stack, and its check library can be hosted by an ASP.NET service later. A Next.js dashboard waits until the command line is the bottleneck.

## Consequences

- Good: one language; the checks live in a class library that a later API or worker reuses.
- Good: no server to host for M1; everything runs on the laptop.
- Bad: no user interface; results are files.
- Bad: Playwright's Chromium download (one-time, a few hundred MB) on Aniki's connection.

## Confirmation

- Before adding them, confirm the licences of Microsoft.Playwright and AngleSharp are on the allowed list in [[Engineering Standards#6. Dependencies|Engineering Standards]].
- M1 is done when the success criteria in the [[Site Checker - Brief|Brief]] pass.
- Review this decision when M2 starts.

## Links

- [[Site Checker - Brief]]
- [[AI-Built Site Fixes]]
