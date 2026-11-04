---
type: research
project: "[[QR Platform]]"
created: 2026-11-04
tags: [qr-platform, research, features]
source: https://claude.ai/artifact/EisFHL5tQNtZxLg3sy4cEd
---
# QR Platform - Feature Catalog

Everything competitors offer on free and paid tiers, plus what they don't, all free here. Each section names its domain in [[QR Platform v1 - Specification#5. Feature domains|the spec]] and the priority it lands in. This catalog is the source for the feature notes in `Features/`. Back to [[QR Platform]].

Researched 2026-11-03 against QR Code Generator PRO, QR TIGER, Uniqode (formerly Beaconstac), QRCodeChimp, Flowcode, Bitly and QRStuff. Updated 2026-11-04 to match spec v2.3 privacy rules.

## QR code types — D01, P1 to P6

Target 45+ types (QRCodeChimp advertises 35+, QRFY 22).

| Category | Types | Priority |
| --- | --- | --- |
| Links | URL, multi-URL / smart link, short link, link-in-bio page, app store (iOS / Android / iPad auto-detect + fallback URL) | P1–P3 |
| Contact | vCard, vCard Plus / digital business card, MeCard, email, phone, SMS, WhatsApp, Telegram, Viber, Signal, Messenger | P1–P3 |
| Social | Instagram, Facebook, TikTok, X, LinkedIn, YouTube, Snapchat, Pinterest, Spotify, SoundCloud, multi-social page | P2–P3 |
| Reviews | Google review, Trustpilot, TripAdvisor, Yelp, generic review page | P3 |
| Files and media | PDF, image gallery, video, MP3 / audio, Word / Excel / PowerPoint, ZIP, 3D / AR viewer link | P3 |
| Business | Restaurant menu, coupon, event, product page, catalog, store hours, job posting, real estate listing | P3–P6 |
| Forms | Google Form, custom form, survey, poll, lead capture, RSVP, attendance check-in | P3–P6 |
| Payments | Mobile Money (MTN MoMo, Orange Money), PayPal, UPI, EMV merchant QR, crypto wallet, bank details, donation page | P3–P7 |
| Utility | Wi-Fi (WPA / WEP / open, hidden SSID), text, location, calendar event (iCal), geo coordinates | P1 |
| Identity | Pet ID tag, emergency info card, luggage tag, asset tag, student / staff badge | P6 |
| Commerce standards | GS1 Digital Link, EPC (SEPA) payment, Swiss QR-bill | P4–P7 |
| Advanced | Password-protected content, NFC companion link, AI art QR | P3–P7 |

## Static vs dynamic codes — D01, D04, P1–P2

Unlimited static codes; generous dynamic allowance; **scans never capped** ([[QR-ADR-006 - Limits on creation never on scans|ADR-006]]).

- Static codes: data encoded directly, work forever without the platform
- Dynamic codes: short redirect URL, destination editable after printing
- Convert static to dynamic (re-issue) and dynamic to static (export final destination)
- Edit destination anytime, with version history and rollback
- Clone a code with all settings
- Pause, resume, archive
- Scheduled activation and expiry
- Optional scan-count expiry set **by the owner** (e.g. a coupon for the first 100 scanners), with a custom expiry page
- Password / PIN protection
- Custom fallback page when paused or expired
- Custom slug (e.g. `/menu-mama-ngono`)
- Error correction level L / M / Q / H, raised automatically when a logo is added
- Notes and description per code
- Short IDs never reused after deletion ([[QR-ADR-007 - Short IDs are never reused|ADR-007]])

## Smart redirect rules — D04, P3

One code, different destinations by context ([QR TIGER](https://www.qrcode-tiger.com/en/about) routes by location, language, time, scan count and geofence).

- By device / OS
- By country or region (derived from transient IP, not stored)
- By geofence — **opt-in**, needs scanner GPS consent
- By browser language
- By time of day, weekday, date range
- By scan number
- A/B split with percentages
- Rule priority and default fallback

## Design and customization — D02, P1 / P3

Live scannability check, which [reviewers say Uniqode lacks](https://dupple.com/reviews/uniqode).

- Colors, linear and radial gradients, transparent background — P1
- Module shapes (square, rounded, dots, classy, extra-rounded) — P1
- Eye frame and ball shapes and colors per corner — P1
- Logo upload with size, padding, background — P1
- Frames with call-to-action text ("Scan me", "Menu", "Pay here") — P1
- Live scannability score and contrast warnings — P1
- Quiet zone control — P1
- Image-to-QR (logo or picture as the pattern) — P3
- Whole-code silhouettes (circle, heart, custom) — P3
- Sticker library (QRCodeChimp: 150+) — P3
- Background image behind the code — P3
- AI art QR and auto-design from a logo — P7
- Saved templates and brand kits — P3
- Edit design of an existing code without changing data — P2
- Mockup previews (card, poster, table tent, packaging) — P3

## Export, print and formats — D02, D12, P1 / P3

- PNG and SVG — P1
- JPG, WebP, PDF, EPS — P3
- Custom pixel size, DPI (72–600+), physical size in cm / inches — P3
- Print kits: stickers, table tents, A4 / A5 posters, flyers, business cards — P3
- Sticker sheets (many codes per page) — P3
- ZIP batch export with naming patterns — P3
- Embed snippet for websites — P3
- Apple Wallet and Google Wallet passes — P6

## Pages and engagement — D19, P2 / P3

The feature that started the project ([[QR-ADR-012 - Link-in-bio pages in the first account release|ADR-012]]).

- Link-in-bio page: links, social icons, profile photo, bio — **P2**
- Themes, custom background, fonts, dark mode — P2
- Widgets: video, gallery, store hours, map, contact buttons, text, countdown, FAQ, embedded music — P3
- Landing page builder with templates — P3
- Restaurant menu pages — P3
- Custom domain or subdomain — P3
- SEO meta tags and share preview image — P2
- Page analytics (views, clicks per link) — P2
- Lightweight pages for slow connections — P2

## Digital business cards — D11, P3

- Profile with photo, title, company, contact buttons, social links
- Save to contacts (.vcf)
- Apple Wallet and Google Wallet ([QRCodeChimp comparison](https://qrcodechimp.com/qrcodechimp-vs-qrcode-monkey))
- Two-way contact exchange
- NFC card compatibility (P7)
- Email signature and meeting background generator
- Password protection and shared edit access
- Bulk creation for teams from a spreadsheet

## Forms and feedback — D19, P3

- Form builder: text, email, phone, choice, rating, file upload, signature
- Forms inside landing pages
- Feedback pages routing happy customers to Google reviews
- Surveys and polls with live results
- RSVP and check-in with timestamps
- Email notification per submission
- Export to CSV / Excel; push to Google Sheets
- CAPTCHA and spam filtering

## Analytics — D05, P2 / P3

Default analytics follow [[QR Platform v1 - Specification#10. Analytics and privacy|spec §10]]. QR Code Generator PRO keeps detailed stats and CSV export for paid plans ([plan details](https://support.qr-code-generator.com/hc/en-us/articles/17981356503693-What-does-your-Professional-Plan-include)); here they are standard.

**Default (no consent needed)**
- Scan events and estimated unique visitors over time — P2
- Country and region (IP used transiently, then discarded) — P2
- Device, OS, browser categories — P2
- Time-of-day and weekday patterns — P3
- Link clicks on pages — P2
- UTM builder for URL codes — P3
- Folder and campaign dashboards; side-by-side comparison — P3
- Weekly email reports — P3
- CSV / Excel / PDF export — P2

**Opt-in per code, with scanner consent page** ([[QR-ADR-009 - Privacy-first analytics with opt-in tracking|ADR-009]]) — P3
- Precise GPS location (browser permission required)
- Meta Pixel, Google Ads tag, GA4 fired on scan
- Real-time scan notifications to the owner

Owner accepts controller responsibility in the terms; codes using these are labeled in the dashboard.

## Management and bulk — D04, D17, P2 / P3

- Dashboard search, filters, sort — P2
- Folders, nested folders, tags — P2
- Campaigns — P3
- Bulk creation from CSV / Excel for every type (QR TIGER caps one upload at 3,000; most rivals support 3–10 types) — P3
- Bulk edit (destination, design, folder, status) — P3
- Bulk download and delete — P3
- File manager for uploads, with size caps — P3
- Trash with restore window — P2
- Activity log — P3

## Teams and white label — D17, P3 / P6

- Unlimited members per workspace
- Roles: owner, admin, editor, viewer; per-folder permissions
- Sub-accounts for agencies
- Shared templates
- Approval before destination changes go live
- Custom short domain (`qr.yourbrand.com`)
- White-label dashboard and pages
- SSO (Google, Microsoft) and two-factor authentication (2FA from P2)

## Developer API and integrations — D13, P5

- REST API: codes CRUD, bulk, download, analytics
- Scoped API keys, fair rate limits
- Webhooks on scan, form submission, code change
- OpenAPI docs; SDKs for JavaScript, C#, Python
- Zapier, Make, n8n
- Google Sheets: a code per new row
- Canva, Figma, WordPress plugins
- Shopify / WooCommerce product codes
- HubSpot, Mailchimp, CRM sync
- Embeddable generator widget

## Security and abuse prevention — D06, P2

Rivals advertise SOC 2, GDPR, HIPAA, ISO 27001 ([Dupple](https://dupple.com/reviews/uniqode)); start with GDPR-grade practice, published openly.

- HTTPS everywhere, encrypted uploads
- 2FA, session management, login alerts
- URL reputation check (Google Safe Browsing) at save and periodically
- Report link on every redirect and page
- Admin queue and instant takedown
- Rule-based thresholds ([[QR-ADR-011 - Automatic abuse thresholds|ADR-011]])
- Rate limits and bot detection on redirects (per IP, never per code) and API
- Data export, account deletion, cookie-free default analytics
- Short privacy policy and public status page

## Scanner and utilities — D03, D07, D18, P1 / P4

- Camera scanner and image decode — P1
- Safety preview: shows destination and risk check before opening — P2
- Barcode generator (EAN, UPC, Code 128, Data Matrix) — P4
- Validator for codes made elsewhere — P1
- PWA, then React Native app — P1 / P8
- English and French interface first — P1
- Multilingual pages with auto language — P3
- Accessible UI, light and dark mode — P1

## Differentiators

What paid platforms cannot promise without breaking their model.

- Codes never stop because of a plan or scan limit
- No trials, no watermarks, no feature gates
- Full export of codes, pages and analytics
- Bring your own domain
- Monthly costs vs donations published
- Mobile Money among donation and payment-QR options
- Pages built for slow connections and older phones

## Sources

- [QR Code Generator PRO — Professional Plan](https://support.qr-code-generator.com/hc/en-us/articles/17981356503693-What-does-your-Professional-Plan-include)
- [QR Code Generator PRO on GetApp](https://www.getapp.com/all-software/a/qr-code-generator-pro/)
- [QR TIGER product updates](https://www.qrcode-tiger.com/qrtiger-product-updates)
- [QR TIGER — About](https://www.qrcode-tiger.com/en/about)
- [Uniqode on GetApp](https://www.getapp.ca/software/2074441/uniqode)
- [Uniqode app QR codes](https://www.beaconstac.com/qr-code-generator-for-apps)
- [Uniqode review — Dupple](https://dupple.com/reviews/uniqode)
- [QRCodeChimp competitive analysis](https://www.qrcodechimp.com/qr-code-competitive-analysis/)
- [QRCodeChimp vs QRCode Monkey](https://qrcodechimp.com/qrcodechimp-vs-qrcode-monkey)
- [QRCodeChimp vs Bitly](https://www.qrcodechimp.com/qrcodechimp-bitly-alternative/)
- [10 free QR code generators — QRCodeChimp](https://www.qrcodechimp.com/10-free-qr-code-generators/)
- [Flowcode on GetApp](https://www.getapp.co.nz/software/2066682/flowcode)
