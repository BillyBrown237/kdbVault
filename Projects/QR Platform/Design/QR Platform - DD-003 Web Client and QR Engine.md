---
type: design-doc
project: "[[QR Platform]]"
doc: DD-003
status: in-review
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, design-doc]
---
# QR Platform - DD-003 Web Client and QR Engine

| | |
| --- | --- |
| **Status** | In review |
| **Author** | Aniki |
| **Reviewers** | Wanted: one experienced .NET or SRE reviewer outside the project |
| **Implements** | FR-001–FR-012, FR-016, FR-030–FR-032, FR-050–FR-052 (editor), NFR-004, NFR-007, NFR-008, NFR-012 in [[QR Platform - PRD]] |
| **Related** | [[QR Platform - Decision Log\|Decisions]] · [[QR Platform - Glossary\|Glossary]] |

## 1. Context and scope

The web client is the whole product for anonymous visitors, and the generator is the page most people will ever see. It must produce codes that always scan, look good, load fast on a mid-range Android over a weak connection, and work in English and French. This doc covers the Next.js application and the `qr-engine` package that encodes, renders, checks and decodes codes. The dashboard's screens follow the same structure; their product behavior is in the PRD.

## 2. Goals and non-goals

**Goals**
- A design that passes the scannability check always decodes to exactly the input (enforced by golden tests).
- Generator page ≤ 200 KB of JavaScript on first load; LCP ≤ 2.5 s on a mid-range Android over 4G.
- Identical output in the browser and, from M5, on the server.
- WCAG 2.2 AA; complete English and French.

**Non-goals**
- Server-side image generation before M5.
- Native apps (React Native, M8); the web app is installable as a PWA.
- Supporting browsers without WebAssembly for the scanner (they get image upload with a clear message).

## 3. Design

### 3.1 Application structure

```text
apps/web/src/
├─ app/[locale]/
│  ├─ (marketing)/            # home, about, support, transparency
│  ├─ (tools)/                # one route per public tool, statically generated
│  │  ├─ qr-code-generator/
│  │  ├─ wifi-qr-code/  ├─ whatsapp-qr-code/  ├─ qr-code-scanner/ …
│  ├─ (app)/dashboard/        # codes, folders, pages, analytics, account (client-rendered)
│  └─ docs/
├─ features/                  # feature folders: generator, scanner, codes, pages, analytics, account
├─ lib/                       # api client setup, i18n, auth session helpers
└─ messages/ (en.json, fr.json)
```

- **Rendering:** tool, marketing and docs pages are statically generated for SEO and speed, with the generator as a client component. The dashboard is client-rendered behind auth.
- **Data:** TanStack Query over the generated `api-client` (openapi-typescript + openapi-fetch). Forms with react-hook-form and zod; zod schemas for QR payloads come from `qr-engine`, which also exports them as JSON Schema so the backend validates the same rules ([[QR Platform - DD-001 System Architecture|DD-001]]).
- **Styling:** Tailwind CSS with design tokens in `packages/ui`.
- **i18n:** next-intl, English and French from P1, localized tool URLs.
- **Performance budget:** generator page under 200 KB of JavaScript; the decoder (WebAssembly) loads only on the scanner page.

### 3.2 QR engine package

The single source of truth for what a code looks like ([[QR-ADR-014 - Shared TypeScript QR engine, browser-first|ADR-014]]).

| Part | Responsibility |
| --- | --- |
| `content/` | Builders and zod schemas per type: URL, Wi-Fi (`WIFI:T:WPA;S:…;P:…;;` with escaping), vCard, MeCard, email, SMS, phone, WhatsApp, geo, iCal event |
| `encode/` | Wraps a maintained open-source QR encoder; picks version and error correction; raises EC to H when a logo is present |
| `render/` | Own SVG renderer driven by a versioned design document; PNG via canvas |
| `check/` | Scannability: contrast ratio, logo coverage vs EC capacity, then render → decode round trip with zxing-wasm in a Web Worker |
| `decode/` | zxing-wasm wrapper for the scanner (QR and common barcodes, for P4) |
| `bulk/` | CSV parsing, rendering in Web Workers, ZIP creation in the browser; capped by configuration (e.g. 5,000 rows) |

Design document stored in `codes.design`:

```json
{
  "version": 1,
  "errorCorrection": "M",
  "modules": { "shape": "rounded", "fill": { "type": "linear", "stops": ["#111827", "#2563EB"], "angle": 45 } },
  "eyes": { "frame": { "shape": "rounded", "color": "#111827" }, "ball": { "shape": "dot", "color": "#2563EB" } },
  "background": { "color": "#FFFFFF" },
  "logo": { "asset": "files:…", "sizeRatio": 0.2, "padding": 4 },
  "frame": { "id": "scan-me-bottom", "text": "Scan me", "color": "#111827" },
  "quietZone": 4
}
```

Server-side rendering is only needed for the public API (P5). The backend stack then adds a small Node sidecar that installs the published `@qrp/qr-engine`, so API output matches the browser exactly.

### 3.3 Generator flow

```mermaid
flowchart LR
  IN[Form input] -->|zod validate| P[Payload string]
  P --> E[Encode: version + EC level]
  D[Design document] --> R[Render SVG]
  E --> R
  R --> PV[Live preview]
  R -->|debounced 300 ms| CK[Scannability check<br/>Web Worker: rasterize + decode]
  CK -->|pass| DL[Download enabled]
  CK -->|fail| W[Explain why + confirm to download]
```

- Encoding and rendering run on the main thread (sub-millisecond for typical payloads); rasterizing and decoding run in a Web Worker so typing never stutters.
- The check compares decoded text with the payload byte for byte; contrast uses the WCAG relative-luminance formula with a minimum ratio of 4:1 between dark modules and background, and rejects light-on-dark unless the user confirms (many older scanners fail on inverted codes).
- Logo coverage is computed from the logo's bounding box against the error correction capacity, keeping a safety margin of a third (for H at 30%, the logo may cover at most 20% of modules).

### 3.4 Performance

| Technique | Why |
| --- | --- |
| Tool pages statically generated; the generator is one client component | No server work per visit; HTML arrives with content for SEO |
| zxing-wasm loaded only on scanner and check (in the worker) | The 1 MB-class WebAssembly file never blocks first paint |
| No UI component library beyond `packages/ui`; Tailwind with purge | Keeps the JavaScript budget |
| Fonts: system font stack for body text | Avoids font downloads on slow networks |
| Lighthouse CI budget on every pull request | Regressions fail the build |

### 3.5 Accessibility and localization

- Every control labeled; color pickers have text inputs; the preview has a text alternative describing the content and the check result.
- Keyboard-only flow tested in Playwright; axe checks in CI.
- next-intl with ICU messages; missing keys fail the build; localized slugs (`/fr/generateur-qr-code-wifi`).
- Error messages from zod schemas are message keys, not English strings.

### 3.6 Security

- Logos and inputs never leave the browser in M1; nothing is uploaded to generate a code.
- Strict Content-Security-Policy on `APP_DOMAIN` (no inline scripts except Next.js hashes, `wasm-unsafe-eval` only where the decoder needs it).
- The scanner never navigates automatically; it shows the full decoded URL first (FR-010).

## 4. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Framework | Next.js; Angular (the founder's daily framework); Astro + islands | **Next.js** ([[QR-ADR-003 - Next.js frontend\|ADR-003]]): static generation for SEO, React ecosystem shared with a future React Native app. Angular was a strong option for speed of delivery; the founder chose React/Next.js for personal projects |
| Renderer | Use `qr-code-styling`; own renderer on a plain encoder | **Own renderer.** The library's design model can't be versioned as our contract, isn't maintained at the pace we need, and can't guarantee identical server output |
| Where to render | Browser; .NET (QRCoder + SkiaSharp); both | **Browser, plus the same package in Node for the API** ([[QR-ADR-014 - Shared TypeScript QR engine, browser-first\|ADR-014]]). Two renderers would drift |
| Decoder | Native `BarcodeDetector`; jsQR; zxing-wasm | **zxing-wasm.** `BarcodeDetector` is missing on iOS Safari and Firefox; jsQR is QR-only and less robust; zxing also covers barcodes for M4 |
| Bulk creation | Server job; browser workers | **Browser** up to a configured size; server only via the API (M5) |

## 5. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Reliability | Tools work offline once loaded (service worker caches the generator); no server dependency for M1 tools |
| Privacy | No analytics scripts; usage counters are anonymous beacons ([[QR Platform - DD-004 Scan Analytics and Privacy\|DD-004]]) |
| Observability | Client errors reported to a minimal endpoint (message, route, browser family; no user data), rate-limited |
| Contracts | zod schemas exported as JSON Schema with `@qrp/qr-engine`; the backend validates against them ([[QR Platform - DD-001 System Architecture#4.3 Contracts between the repositories\|DD-001 §4.3]]) |

## 6. Testing and rollout

Golden render-and-decode tests for every content type × design preset; Playwright journeys J1 and J2 in both languages on Chromium and WebKit; Lighthouse CI budgets; manual check on two real mid-range Android phones and one iPhone before M1 launch. See [[QR Platform - Test Strategy]].

## 7. Open questions

| # | Question | Status |
| --- | --- | --- |
| 1 | Which open-source encoder to wrap (maintenance, licence, size) | Spike in M1, first story of the engine epic |
| 2 | Offer light-on-dark designs at all, given older scanners? | Allowed with confirmation |

## 8. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | From TAS §9 (archived); added generator flow, check rules, performance, accessibility, alternatives |
