---
type: prfaq
project: "[[QR Platform]]"
status: in-review
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, strategy, prfaq]
---
# QR Platform - PR/FAQ

| | |
| --- | --- |
| **Status** | In review |
| **Owner** | Aniki |
| **Purpose** | Decide whether the product is worth building, and for whom, before investing in design and code |
| **Read next** | [[QR Platform - PRD]] · [[QR Platform - Roadmap]] |

> **How to read this document.** The press release below is written as if the first public release had already shipped. If the release isn't compelling, the product isn't worth building. The FAQs then answer the hard questions a customer, and a sceptical reviewer, would ask. Product name, dates and quotes are placeholders; quotes from customers are illustrative, not real.

---

## Press release

### A free QR code platform where your codes never stop working

*Douala, Cameroon — [launch date]* — **[Product name]** launches today: a QR code platform where every feature competitors sell on subscription is free, with no trial, no paywall and no codes that stop working when a plan ends. Anyone can create, design, scan and download QR codes without an account. With a free account, they get dynamic codes they can edit after printing, a link-in-bio page, and scan analytics.

QR codes now sit on restaurant tables, shop counters, business cards, product packaging and posters everywhere. The most useful kind, a *dynamic* code, can be edited after it is printed. But the leading platforms charge for it, typically between about $7 and $35 a month and far more for business plans, and many start with a short free trial. When the trial or subscription ends, the codes already printed stop working until the owner pays. For a market vendor in Douala, a student in Lagos or a small NGO in Nairobi, that is not a fair trade: they pay every month, forever, for a redirect that costs a fraction of a cent to serve.

[Product name] removes that trade. Dynamic codes, design customization with logos and frames, scan analytics, bulk creation, link-in-bio pages and, later, a developer API are all free. Codes are never disabled because of a plan, a scan count or a missed payment. People can export everything at any time. The platform is funded by voluntary donations, and publishes what it costs to run and what it receives every month.

"I built this after paying about $30 a month from Cameroon to keep one social-links QR code alive, after a seven-day trial," said Aniki, the founder. "I only used one feature. It felt like my code was being held hostage. Nobody should have to pay rent on a link they already printed."

Creating a code takes under a minute. Visitors choose what the code should do (open a website, join a Wi-Fi network, start a WhatsApp chat, save a contact), customize colors, shapes and a logo, and download it. The platform checks that every design still scans before it can be downloaded. Signing up adds dynamic codes, a personal link-in-bio page, folders and analytics that show how often each code is scanned, from which countries and on which devices, without tracking individual people.

"I printed QR codes on our menus and table stickers last year and the subscription went up twice," said an illustrative restaurant owner in Bonabéri. "Now I change the menu link myself, for free, and I know which tables people scan from."

[Product name] is available today at [domain] in English and French. Everything is free. People who want to help keep it that way can contribute through the Support page.

---

## Customer FAQ

**Is it really free? What's the catch?**
Every feature is free, for everyone, with no tiers. There is no paid plan to upgrade to. Running costs are covered by voluntary donations, and the monthly costs and donations are published on the site. Donations never unlock features.

**Will my dynamic code stop working one day?**
Not because of a plan, a limit or a payment, because there are none. A dynamic code stops only if you pause it, give it an expiry date, delete it or delete your account, or if it is blocked for sending people to a harmful site. Scans are never capped.

**What happens to my printed codes if I delete my account?**
Everything you created is deleted, as you'd expect. Your codes then open a neutral page saying there's no content here. Before you confirm, you see how many active codes will stop and can export everything.

**What do you know about the people who scan my codes?**
By default: how many scans, roughly how many distinct visitors per day, from which countries, and on what kinds of devices and browsers. We never store IP addresses or track individuals across codes. If you need precise location or your own advertising pixels, you can switch them on per code; scanners are then asked for consent first.

**Do I need an account?**
No, to create, design, download and scan codes. Yes, for anything saved and managed later: dynamic codes, link-in-bio pages, folders and analytics.

**Can I use my own domain?**
Yes, from a later release. Codes on your own domain keep working even if you leave the platform.

**How is this different from other free generators?**
Most free generators offer static codes only, or a small allowance of dynamic codes that ends with a trial, and keep analytics, logos, bulk creation and the API for paid plans. Here, nothing is held back.

**Is it safe to scan codes made on this platform?**
Every destination is checked against known phishing and malware lists when it's saved and regularly afterwards. Anyone can report a code. Harmful codes show a warning instead of redirecting.

**Can businesses and developers use it?**
Yes. Bulk creation, teams and a public API are on the roadmap, under the same free rules with fair-use protection against abuse.

---

## Internal FAQ

**Who exactly is the customer for the first release?**
People who need one or a few QR codes that must keep working: small business owners (restaurants, shops, salons, market vendors), freelancers and creators sharing their links, event organizers, NGOs and students. They are price-sensitive, mostly on mobile, often on slow connections, and many are outside the markets competitors design for. Businesses at scale and developers come later; they benefit from the same core.

**Why will people switch from the tools they already use?**
Three reasons, strongest first: their codes stop working or cost more when a trial or plan ends; the features they need (logo, analytics, editing) are paywalled; and existing tools are designed for North American and European budgets. The founder's own story is the typical case.

**Why is nobody already doing this?**
Because dynamic codes are the competitors' business model. A free, permanent dynamic code removes their main reason to pay. Free generators exist, but they make money with ads, upsells or expiring trials, and make the same compromises.

**How can this be free? What does it cost to run?**
The work that costs money elsewhere happens in the visitor's browser: generating, designing, bulk creation and decoding. The server stores codes, serves redirects and aggregates analytics. A redirect is a cache lookup and a 302 response; one small VPS can serve on the order of a thousand per second. The initial server is already paid for. The main growth costs are storage for uploaded files and, later, a larger database server. See [[QR Platform - Capacity Plan]].

**What if donations don't cover costs?**
Costs grow with usage, so the plan is to keep cost per thousand scans very low and publish the ratio of donations to costs every month. Migration to bigger infrastructure only happens once six months of costs are funded. If donations fall short for long, the fallback order is: slow down feature work, tighten fair-use limits on creation (never on scans of existing codes), seek sponsors who receive no special access. Charging users is not on the list.

**What could kill this project?**
1. Abuse: phishers using free dynamic codes, getting the short domain blacklisted by browsers and email providers. This is the top risk and gets its own design ([[QR Platform - DD-007 Trust and Safety]]).
2. Reliability: printed codes that stop working once destroy trust permanently. Hence a separate redirect service with its own SLO.
3. Founder capacity: a solo developer with a full-time job. Hence a narrow first release and boring technology.
4. Costs outgrowing donations. Hence browser-side processing and published finances.
See [[QR Platform - Risk Register]].

**Why proprietary if it's free?**
To keep control of quality, security and direction, and to avoid funding a paid clone of our own work. Trust comes from public commitments instead: codes never break, data export, published finances. See [[QR-ADR-001 - Proprietary, free-to-use platform|ADR-001]].

**What does success look like after the first year?**
The north-star metric is the number of codes and pages scanned at least once in the past 7 days (*live codes*). Targets are set in the PRD once a baseline exists; the qualitative goal is that a small business owner can rely on the platform as much as on a paid one, and recommends it.

**What are we explicitly not doing?**
No paid tiers, no ads, no selling data, no payment processing, no generic file hosting, no open-source release by default. NFC, RFID, IoT and identity features are long-term options, not commitments.

**What has to be true for this to work?** (riskiest assumptions, tested first)
- People trust a free service with codes they print. *Test:* M1 visitors convert to M2 sign-ups.
- Abuse can be kept below a level that endangers the domain with automated rules alone. *Test:* flagged-code rate and blacklist checks during M2.
- A meaningful share of users donates. *Test:* donation conversion from the Support page in M1–M2.
- One VPS handles the first year of traffic. *Test:* load test before M2 launch.
