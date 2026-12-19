---
type: capability-map
project: "[[QR Platform]]"
status: approved
version: 2.1
owner: Aniki
created: 2026-11-03
updated: 2026-12-19
tags: [qr-platform, product, research]
---
# QR Platform - Capability Map

| | |
| --- | --- |
| **Status** | Approved as the long-term scope; not a commitment to dates |
| **Owner** | Aniki |
| **Purpose** | Every capability the platform intends to offer, which milestone it belongs to, and what competitors charge for it |
| **Upstream** | [[QR Platform - PRFAQ]] |
| **Detailed requirements** | M1–M2 in [[QR Platform - PRD]]; later milestones get their own PRD section when they are next |

Milestones: **M1** public tools · **M2** accounts, dynamic codes, link-in-bio · **M3** professional tools · **M4** barcodes · **M5** developer platform · **M6** business solutions · **M7** extended technologies (NFC, credentials, IoT, AI) · **M8** scale. See [[QR Platform - Roadmap]].

Competitive research done on 2026-11-03 against QR Code Generator PRO, QR TIGER, Uniqode (formerly Beaconstac), QRCodeChimp, Flowcode, Bitly and QRStuff. Competitor facts come from their public pages and review sites at that date and should be rechecked before being quoted publicly.

## QR code types — M1 to M6

Target 45+ types (QRCodeChimp advertises 35+, QRFY 22).

| Category | Types | Priority |
| --- | --- | --- |
| Links | URL, multi-URL / smart link, short link, link-in-bio page, app store (iOS / Android / iPad auto-detect + fallback URL) | M1–M3 |
| Contact | vCard, vCard Plus / digital business card, MeCard, email, phone, SMS, WhatsApp, Telegram, Viber, Signal, Messenger | M1–M3 |
| Social | Instagram, Facebook, TikTok, X, LinkedIn, YouTube, Snapchat, Pinterest, Spotify, SoundCloud, multi-social page | M2–M3 |
| Reviews | Google review, Trustpilot, TripAdvisor, Yelp, generic review page | M3 |
| Files and media | PDF, image gallery, video, MP3 / audio, Word / Excel / PowerPoint, ZIP, 3D / AR viewer link | M3 |
| Business | Restaurant menu, coupon, event, product page, catalog, store hours, job posting, real estate listing | M3–M6 |
| Forms | Google Form, custom form, survey, poll, lead capture, RSVP, attendance check-in | M3–M6 |
| Payments | Mobile Money (MTN MoMo, Orange Money), PayPal, UPI, EMV merchant QR, crypto wallet, bank details, donation page | M3–M7 |
| Utility | Wi-Fi (WPA / WEP / open, hidden SSID), text, location, calendar event (iCal), geo coordinates | M1 |
| Identity | Pet ID tag, emergency info card, luggage tag, asset tag, student / staff badge | M6 |
| Commerce standards | GS1 Digital Link, EPC (SEPA) payment, Swiss QR-bill | M4–M7 |
| Advanced | Password-protected content, NFC companion link, AI art QR | M3–M7 |

## Static vs dynamic codes — M1–M2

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

## Smart redirect rules — M3

One code, different destinations by context ([QR TIGER](https://www.qrcode-tiger.com/en/about) routes by location, language, time, scan count and geofence).

- By device / OS
- By country or region (derived from transient IP, not stored)
- By geofence — **opt-in**, needs scanner GPS consent
- By browser language
- By time of day, weekday, date range
- By scan number
- A/B split with percentages
- Rule priority and default fallback

## Design and customization — M1 / M3

Live scannability check, which [reviewers say Uniqode lacks](https://dupple.com/reviews/uniqode).

- Colors, linear and radial gradients, transparent background — M1
- Module shapes (square, rounded, dots, classy, extra-rounded) — M1
- Eye frame and ball shapes and colors per corner — M1
- Logo upload with size, padding, background — M1
- Frames with call-to-action text ("Scan me", "Menu", "Pay here") — M1
- Live scannability score and contrast warnings — M1
- Quiet zone control — M1
- Image-to-QR (logo or picture as the pattern) — M3
- Whole-code silhouettes (circle, heart, custom) — M3
- Sticker library (QRCodeChimp: 150+) — M3
- Background image behind the code — M3
- AI art QR and auto-design from a logo — M7
- Saved templates and brand kits — M3
- Edit design of an existing code without changing data — M2
- Mockup previews (card, poster, table tent, packaging) — M3

## Export, print and formats — M1 / M3

- PNG and SVG — M1
- JPG, WebP, PDF, EPS — M3
- Custom pixel size, DPI (72–600+), physical size in cm / inches — M3
- Print kits: stickers, table tents, A4 / A5 posters, flyers, business cards — M3
- Sticker sheets (many codes per page) — M3
- ZIP batch export with naming patterns — M3
- Embed snippet for websites — M3
- Apple Wallet and Google Wallet passes — M6

## Pages and engagement — M2 / M3

The feature that started the project ([[QR-ADR-012 - Link-in-bio pages in the first account release|ADR-012]]).

- Link-in-bio page: links, social icons, profile photo, bio — **M2**
- Themes, custom background, fonts, dark mode — M2
- Widgets: video, gallery, store hours, map, contact buttons, text, countdown, FAQ, embedded music — M3
- Landing page builder with templates — M3
- Restaurant menu pages — M3
- Custom domain or subdomain — M3
- SEO meta tags and share preview image — M2
- Page analytics (views, clicks per link) — M2
- Lightweight pages for slow connections — M2

## Digital business cards — M3

- Profile with photo, title, company, contact buttons, social links
- Save to contacts (.vcf)
- Apple Wallet and Google Wallet ([QRCodeChimp comparison](https://qrcodechimp.com/qrcodechimp-vs-qrcode-monkey))
- Two-way contact exchange
- NFC card compatibility (M7)
- Email signature and meeting background generator
- Password protection and shared edit access
- Bulk creation for teams from a spreadsheet

## Forms and feedback — M3

- Form builder: text, email, phone, choice, rating, file upload, signature
- Forms inside landing pages
- Feedback pages routing happy customers to Google reviews
- Surveys and polls with live results
- RSVP and check-in with timestamps
- Email notification per submission
- Export to CSV / Excel; push to Google Sheets
- CAPTCHA and spam filtering

## Analytics — M2 / M3

Default analytics follow [[QR Platform - DD-004 Scan Analytics and Privacy|DD-004]]. QR Code Generator PRO keeps detailed stats and CSV export for paid plans ([plan details](https://support.qr-code-generator.com/hc/en-us/articles/17981356503693-What-does-your-Professional-Plan-include)); here they are standard.

**Default (no consent needed)**
- Scan events and estimated unique visitors over time — M2
- Country and region (IP used transiently, then discarded) — M2
- Device, OS, browser categories — M2
- Time-of-day and weekday patterns — M3
- Link clicks on pages — M2
- UTM builder for URL codes — M3
- Folder and campaign dashboards; side-by-side comparison — M3
- Weekly email reports — M3
- CSV / Excel / PDF export — M2

**Opt-in per code, with scanner consent page** ([[QR-ADR-009 - Privacy-first analytics with opt-in tracking|ADR-009]]) — M3
- Precise GPS location (browser permission required)
- Meta Pixel, Google Ads tag, GA4 fired on scan
- Real-time scan notifications to the owner

Owner accepts controller responsibility in the terms; codes using these are labeled in the dashboard.

## Management and bulk — M2 / M3

- Dashboard search, filters, sort — M2
- Folders, nested folders, tags — M2
- Campaigns — M3
- Bulk creation from CSV / Excel for every type (QR TIGER caps one upload at 3,000; most rivals support 3–10 types) — M3
- Bulk edit (destination, design, folder, status) — M3
- Bulk download and delete — M3
- File manager for uploads, with size caps — M3
- Trash with restore window — M2
- Activity log — M3

## Teams and white label — M3 / M6

- Unlimited members per workspace
- Roles: owner, admin, editor, viewer; per-folder permissions
- Sub-accounts for agencies
- Shared templates
- Approval before destination changes go live
- Custom short domain (`qr.yourbrand.com`)
- White-label dashboard and pages
- SSO (Google, Microsoft) and two-factor authentication (2FA from M2)

## Developer API and integrations — M5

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

## Security and abuse prevention — M2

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

## Scanner and utilities — M1 / M4

- Camera scanner and image decode — M1
- Safety preview: shows destination and risk check before opening — M2 (Could; PRD FR-074)
- Barcode generator (EAN, UPC, Code 128, Data Matrix) — M4
- Validator for codes made elsewhere — M1
- PWA, then React Native app — M1 / M8
- English and French interface first — M1
- Multilingual pages with auto language — M3
- Accessible UI, light and dark mode — M1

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

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 2.1 | 2026-12-19 | Marked the scanner safety preview as Could to match PRD FR-074 |
