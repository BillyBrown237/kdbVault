---
type: adr
project: "[[URL Shortener]]"
adr: "012"
status: accepted
date: 2026-12-28
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-012 · Organise the web app by feature with next-intl and Zustand

**Status:** accepted · **Date:** 2026-12-28 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

The website gets a second language ([[URL-119]], FR-013). Until now its texts were in one file that the pages imported directly, and its code was spread over `src/server`, `src/features` and `src/app` with no written rule. The state of the form was held by several React hooks that had to agree with each other.

On 2026-12-28 Aniki asked for official packages to translate the site instead of code of our own, the visitor's language sent to the API on every call, a real architecture and coding standards for the frontend, and proper state management. This ADR records which ones.

## Decision drivers

- Established packages before code of our own (Aniki, 2026-12-28)
- The site opens in the browser's language, and in English when it does not have that language (Aniki, 2026-12-28)
- The root of the site belongs to the short links (FR-002)
- [[Engineering Standards]] §3.2: feature folders, input validated at the boundary, no text outside the message files
- Rules a tool can check, so that they last

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Translation:** next-intl | Listed in the internationalization guide of Next.js. Works with server components, chooses the language and remembers it. MIT licence | One more package, run on every request |
| **Translation:** code of our own over two message files, as Next.js shows in the same guide | No package | We would write and maintain the choice of the language, the cookie, plurals and typed keys. Aniki asked not to |
| **Address of a page:** the same in every language | The root stays free for short links. A link sent to someone opens in their own language | Search engines see one language only |
| **Address of a page:** `/en` and `/fr` | Search engines find both languages | A longer address for every page, on a site whose purpose is short ones |
| **State:** Zustand, one store per form | Small. The state is written and tested apart from React. No global shared between visitors on the server. MIT licence | One more package, for one form today |
| **State:** React's own hooks only | No package | The form had four hooks to keep in agreement, one of them a workaround |
| **State:** Redux Toolkit | The most widespread | Much more to write for one form |
| **Structure:** folders by feature, with imports that go one way | What belongs together is together. ESLint can check it | A few more folders |
| **Structure:** folders by kind (`server`, `hooks`, `components`) | Familiar | One change touches every folder, which is what made the code feel scattered |

## Decision

We choose **next-intl**, **the same address in every language**, **Zustand with one store per form** and **folders by feature, with imports that go one way**. zod checks what comes from outside: the settings, the form and the answers of the API.

- A visitor gets the language they chose, or else the one of their browser, or else English. A choice is kept for a year in the cookie `NEXT_LOCALE`.
- Every call to the API goes through one function, which sends `Accept-Language`.
- ESLint fails on an import that goes the wrong way, on a feature that uses another feature, and on a text written in a component.

How the folders are laid out and where new code goes is in the README of the web repository, not here.

## Consequences

- Good: a new page or feature has one obvious place, and a third language is a file and two lines.
- Good: a reason for a refusal that the website does not know yet is explained by the API, in the visitor's language.
- Bad: the proxy now runs for every address, not only for short links. It adds no call to the API.
- Bad: the not-found page uses `global-not-found.tsx`, which Next.js 16.5 still marks experimental. The stable `not-found.tsx` was tried: with the language as the first folder, the page reached the visitor empty and only filled in once its scripts had run.
- Bad: search engines see the English website only. To look at again if the French one has to be found by search.

## Confirmation

- `npm run lint` fails on each forbidden import (tried with nine planted ones on 2026-12-28).
- Tests check which language a visitor gets, that both languages hold the same texts, and that every call to the API names the language.
- On each update of Next.js: the not-found page still answers `404` with its text in the HTML, on the production build.

## Links

- [[URL-119]] · [[URL-109]] · [[URL-118]] · [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]] · [[URL Shortener - Engineering Notes|Engineering Notes]] · [[URL Shortener - Brief]] (FR-002, FR-013)
- Read on 2026-12-28: [Next.js, Internationalization](https://nextjs.org/docs/app/guides/internationalization) · [next-intl, Routing](https://next-intl.dev/docs/routing) · [Next.js, not-found](https://nextjs.org/docs/app/api-reference/file-conventions/not-found) · [Zustand](https://zustand.docs.pmnd.rs)
