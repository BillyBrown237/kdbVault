---
type: capability-map
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2027-01-01
tags: [social-proof-platform, capability-map]
---
# Social Proof Platform - Capability Map

| | |
| --- | --- |
| **Status** | Draft, for review |
| **Owner** | Aniki |
| **Purpose** | Every capability the project may offer, by milestone; not a commitment to dates |
| **Detailed requirements** | [[Social Proof Platform - PRD]] |

Numbers are those of the [[Social Proof Platform - Competitor Research|Competitor Research]] inventory, so "63" means the same thing in both documents.

| Milestone | Meaning | Items |
| --- | --- | --- |
| **M1** | First version: collect, approve, embed. Free closed beta | 20 |
| **M2** | Paid launch: voice notes, reminders, billing | 29 |
| **M3** | WhatsApp inbound, video, imports, teams, public API | 21 |
| **Later** | Reasonable, but only when customers ask | 117 |
| **No** | Not planned, with the reason | 12 |
| **Practice** | A way of working or marketing, not software | 12 |

An item enters M1 only if a business cannot collect, approve or show a testimonial without it, or if leaving it out would break trust or the law.

## Our own additions

These come from the G1 selling-point candidates and the privacy design, and are not in the 211.

| Capability | Milestone | Notes |
| --- | --- | --- |
| Share a request through WhatsApp | M1 | Opens WhatsApp on the owner's phone with the message ready. No Meta account needed |
| Low-bandwidth collection page | M1 | Data budget in NFR-002 |
| Author's private page to view, withdraw or delete a testimonial | M1 | FR-015 |
| Voice-note testimonials recorded in the browser | M2 | The first real differentiator. Built as SPP-030, without transcription |
| Owner settings: name, contact details on the public page, choice of emails, search engines, download of the account's data | M2 | Built in SPP-040 |
| Welcome page for new owners, and the menu in groups | M2 | Built in SPP-047 |
| Account security: signed-in devices, recent activity, two-step sign-in with recovery codes, change of the sign-in address | M2 | Built in SPP-041 |
| Administration page: two-step sign-in compulsory for everybody, or each person's choice | M2 | Built in SPP-042 |
| Social proof score: a quiz of six questions on the home page, with the score by email and a list of those who agreed to tips | M2 | Built in SPP-043 |
| Mobile Money billing (MTN, Orange) | M2 | Built in SPP-036 against a pretend provider. Cards come later |
| Connect your payments: ask for a testimonial after a payment with the business's Mobile Money provider | M3 | Future version, see the Roadmap |
| WhatsApp inbound: customers reply with text or a voice note | M3 | Needs Meta Business verification. Start the verification during M1 |

## A. Collection

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 1 | Branded collection page | M1 | Hosted page with logo, colour and welcome message |
| 2 | Embeddable collection form | M2 | Built in SPP-034 |
| 3 | Collect buttons popup | M3 |  |
| 4 | Multistep forms | Later |  |
| 5 | Text testimonials | M1 | Rating is optional |
| 6 | In-browser video recording | M3 | Needs bandwidth and storage costs measured first |
| 7 | Video length limits | M3 |  |
| 8 | Personal intro video on form | Later |  |
| 9 | Custom question sets | M1 | Up to 5 questions |
| 10 | Question library | M2 | Short curated list in French and English. Built in SPP-037 |
| 11 | Custom data fields | M1 | Fixed fields only: name, photo, email, role, company |
| 12 | Marketing consent checkbox | M1 | Core of the design: explicit, versioned, withdrawable |
| 13 | AI collection page generator | Later |  |
| 14 | AI writing help for customers | Later |  |
| 15 | Custom domain | M3 |  |
| 16 | Form performance stats | M2 | Views, starts, submissions. Built in SPP-033 |
| 17 | In-app collection widget | Later |  |

## B. Invites & automation

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 18 | One-click invite of paying customers | Later |  |
| 19 | Individual and bulk invites | M1 | Individual requests in M1. A whole list, sent one by one by the owner, was built in SPP-035 |
| 20 | Automatic follow-up reminders | M2 | Email only, at most two reminders. Built in SPP-032 |
| 21 | Email assistant (BCC trigger) | Later |  |
| 22 | Invitation tracking log | M2 | Built in SPP-032 |

## C. Rewards & incentives

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 23 | Rewards for testimonials | Later | If built, a reward may never depend on a positive testimonial |
| 24 | Spin the Wheel | No | A prize draw adds legal risk and weakens trust in the testimonial |
| 25 | eGift card rewards | Later | Same rule as 23 |
| 26 | Word of Mouth sharing | Later |  |

## D. Import

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 27 | Social and review platform import | M3 | Google first; check each platform's terms |
| 28 | CSV import | M2 | With source and permission declared per row. Built in SPP-035, with Excel files since SPP-048 |
| 29 | Screenshot import | M2 | The words are read on the device, and the picture stays private. Built in SPP-048 |
| 30 | Autosync | Later |  |
| 31 | Browser extension capture | Later |  |
| 32 | Free concierge migration | Later |  |

## E. Management

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 33 | Central inbox | M1 | Read, approve, reject, unpublish; replying comes later |
| 34 | Tagging | M2 |  |
| 35 | Natural-language search | Later |  |
| 36 | Advanced filters | M2 | Status, tag, rating, language |
| 37 | Transcript search | M3 | Follows transcription |
| 38 | Automatic topic grouping | Later |  |
| 39 | Testimonial highlights | Later |  |
| 40 | Testimonial editing | M2 | Typos and excerpts only, original kept and shown to the author. Built in SPP-038 |
| 41 | Translation | M3 | French and English first |
| 42 | Export | M1 | CSV export; media export arrives with voice and video |
| 43 | Projects / spaces | M3 | The data model already allows several workspaces per user |

## F. AI & safety

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 44 | Sentiment tagging | M3 |  |
| 45 | Spam filter | M1 | Rate limits, honeypot and challenge; no AI |
| 46 | Video content moderation | M3 |  |
| 47 | AI reply drafts | Later |  |
| 48 | Testimonial analysis | Later |  |
| 49 | AI Wall of Love summary | Later |  |
| 50 | Marketing copy from testimonials | Later |  |

## G. Verification

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 51 | Verified purchase badge | Later | Strong trust signal; needs a payment integration first |
| 52 | Verified import badge | Later | Follows imports |
| 53 | Public verification page | Later | Follows 51 and 52 |
| 54 | Automatic badge removal | Later |  |

## H. Video tools

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 55 | Automatic transcription | M2 | Voice notes first (French and English; Pidgin after testing) |
| 56 | Video trimming | M3 |  |
| 57 | AI video editor | Later |  |
| 58 | Reels / clips | Later |  |
| 59 | AI testimonial videos | No | Generated video undermines proof |
| 60 | Social video export | Later |  |
| 61 | Ad-free unlimited video hosting | M3 |  |
| 62 | Video analytics | Later |  |

## I. Display & widgets

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 63 | Public Wall of Love page | M1 | Hosted wall of approved testimonials |
| 64 | Wall of Love embed | M1 | Same snippet as the widgets |
| 65 | Wall of Love CTA and filters | Later |  |
| 66 | Widget template library | M1 | Three layouts only: grid, carousel, single quote |
| 67 | Visitor filters in widgets | Later |  |
| 68 | Globe map widget | Later |  |
| 69 | Rating and avatar badges | M2 | Faces and a number, without an average (SR-5). Built in SPP-034 |
| 70 | Single video embed | M3 |  |
| 71 | Single text review embed | M1 | The single quote layout |
| 72 | Popups | Later |  |
| 73 | AI widget style generator | Later |  |
| 74 | Widget auto-sync | M1 | Within 5 minutes |
| 75 | Remove platform branding / Brand Kit | M2 | Paid plans remove the 'Powered by' link. Built in SPP-036 |
| 76 | White-label widgets | Later |  |
| 77 | Theme color customization | M1 | Accent colour, light or dark, corner style |
| 78 | No-code embeds on any site builder | M1 | One generic HTML snippet, tested on WordPress, Shopify and plain HTML |
| 79 | Google rich snippets | No | Google does not show stars for a business's own site when it controls the reviews about itself, including through an embedded widget. Do not promise this |
| 80 | Widget analytics | M2 | Simple daily counts, no visitor tracking. Built in SPP-033, all widgets together |

## J. Marketing assets

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 81 | Testimonial images (Studio) | M3 |  |
| 82 | Custom image templates | Later |  |
| 83 | Review GIFs | Later |  |
| 84 | Shareable testimonial links | M2 | Built in SPP-034 |
| 85 | AI case study generator | Later |  |
| 86 | Case study collection | Later |  |

## K. NPS

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 87 | NPS surveys | Later |  |
| 88 | Auto-routing by score | Later |  |
| 89 | NPS dashboard | Later |  |
| 90 | NPS widget | Later |  |

## L. Brand monitoring

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 91 | Mention listening | Later |  |
| 92 | Mention sentiment and one-click save | Later |  |

## M. Customer success & gifting

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 93 | Stripe customer sync | Later |  |
| 94 | Find customers to thank | Later |  |
| 95 | Gift types | No | Same |
| 96 | Personal thank-you media | Later |  |
| 97 | Automatic gifts on feedback | No | Automatic gifts for feedback; see the incentive rule in the threat model |
| 98 | Gift redemption tracking | Later |  |
| 99 | Churn alerts | No | Customer success tool, a different product |
| 100 | Slack reactions and daily recaps | Later |  |
| 101 | Customer success CRM stages | No | Same |
| 102 | Daily outreach shortlist | No | Same |
| 103 | Outreach campaigns | Later |  |
| 104 | Offline delight actions | No | Same |
| 105 | Proof audit and done-for-you setup | Later |  |

## N. Integrations & developer

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 106 | Zapier | M3 |  |
| 107 | Make | Later |  |
| 108 | REST API | M3 | The internal API is already designed to the same rules |
| 109 | Webhooks | M3 |  |
| 110 | MCP server for AI assistants | Later |  |
| 111 | Automated routes | Later |  |
| 112 | Slack app and bot | Later |  |
| 113 | Platform script for other apps | Later |  |
| 114 | Community platform integrations | Later |  |

## O. Teams, security & accounts

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 115 | Team seats | M3 | Owner and editor roles |
| 116 | Agency mode and project transfer | Later |  |
| 117 | Single sign-on (SSO) | Later |  |
| 118 | SOC 2 Type II compliance | Later |  |
| 119 | Public status page | M2 | Hosted away from the main server |

## P. Billing & plans

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 120 | Free forever plan | M2 | Limits to be set from beta data. Built in SPP-036 with example limits |
| 121 | Hidden, not blocked, over the limit | M2 | Submissions are never lost. Built in SPP-036 |
| 122 | 7-day free trial | Later |  |
| 123 | Monthly or yearly billing | M2 | Mobile Money is prepaid by period. Built in SPP-036 with example prices |
| 124 | Paid add-ons | Later |  |
| 125 | Invoices and PO billing | M2 | Invoices built in SPP-036, with the buyer's own reference |
| 126 | Discounts | Later |  |
| 127 | Downgrade grace period | M2 | 14 days. Built in SPP-036 |
| 128 | Clear refund policy | M2 | 14 days, in the terms and on the plan page. Built in SPP-036 |

## Q-R. Support & growth programs

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 129 | Tiered support | Later |  |
| 130 | Affiliate program | Later |  |
| 131 | Agency reseller program | Later |  |
| 132 | Partnership pitch form | Later |  |

## S. Free tools & lead magnets

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 133 | Fake review detector | Later |  |
| 134 | Request email generator | Later |  |
| 135 | Video script generator | Later |  |
| 136 | Testimonial questions generator | Later |  |
| 137 | Email signature generator | Later |  |
| 138 | Trust badge generator | Later |  |
| 139 | Testimonial HTML generator | Later |  |
| 140 | Google/Yelp Wall of Love | Later |  |
| 141 | Video embed tool | Later |  |
| 142 | Review-to-image tool | Later |  |
| 143 | Free case study generator | Later |  |
| 144 | Social Proof Score quiz | Later |  |
| 145 | Testimonial examples gallery | Later |  |
| 146 | Template galleries | Later |  |
| 147 | Swipe files and teardowns | Later |  |

## T. Trust & community (not features)

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 148 | Build-in-public reports | Practice |  |
| 149 | Real team page | Practice |  |
| 150 | Public changelog and feedback board | Practice |  |
| 151 | Honest comparison pages | Practice |  |
| 152 | World tour and meetups | Practice |  |
| 153 | Office hours and webinars | Practice |  |
| 154 | Dogfooding | Practice |  |
| 155 | Audience-specific landing pages | Practice |  |
| 156 | Education content | Practice |  |
| 157 | Human, funny brand voice | Practice |  |
| 158 | Big-brand customer logos | Practice |  |

## U. Proof types (Aniki's additions)

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 159 | Recommendations | Later | Confirm the meaning first (open question in the research) |
| 160 | References | Later | Same; needs its own consent for contact sharing |
| 161 | Endorsements | Later | Same |
| 162 | Proof type labels | M1 | Stored on every testimonial; only 'testimonial' is used in M1 |

## V. Forms & surveys

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 163 | One form, many products | M2 | Uses tags. Built in SPP-037, without widgets for one service only |
| 164 | Multi-level segmentation | Later |  |
| 165 | NPS question inside the testimonial form | Later |  |
| 166 | Per-question form analytics | Later |  |
| 167 | Custom field types with private answers | Later |  |
| 168 | Photo attachments | M3 |  |
| 169 | Video upload | M3 |  |
| 170 | Form text in any language | M2 | One language besides French and English, written by the owner; the permission stays in French or English. Built in SPP-037 |
| 171 | 3-in-1 survey | Later |  |
| 172 | CSAT surveys | Later |  |
| 173 | Star rating surveys | Later |  |
| 174 | Employee surveys (eNPS) | No | Different buyer |
| 175 | AI conversational surveys | Later |  |
| 176 | AI survey insights report | Later |  |
| 177 | On-page feedback widget | Later |  |
| 178 | Resume where they stopped | Later |  |

## W. Public review generation

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 179 | Review Booster page | Later |  |
| 180 | Review site prompt after feedback | Later | Must be offered to every customer, not only happy ones |
| 181 | SMS and QR distribution | M1 | QR code and link only; SMS is not planned |
| 182 | Email campaigns with statistics | Later |  |
| 183 | Google review link generator | Later |  |
| 184 | Google review QR code generator | Later |  |

## X. Display & AI visibility

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 185 | Dynamic targeted widgets | M3 | Uses tags |
| 186 | NPS badge | Later |  |
| 187 | Lead generation widgets | No | Lead generation is a different product |
| 188 | AI-search optimised profile page | Later |  |
| 189 | Free AI visibility report | Later |  |

## Y. Insights & reporting

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 190 | Satisfaction trend tracking | Later |  |
| 191 | Custom report builder and dashboards | Later |  |
| 192 | Report sharing | Later |  |
| 193 | Third-party review monitoring | Later |  |
| 194 | Contact-level tracking | Later |  |
| 195 | Multi-channel alerts | Later |  |

## Z. Integrations (additional)

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 196 | CRM integrations | Later |  |
| 197 | QuickBooks and Google Sheets | No | No demand evidence |
| 198 | Google Reviews API | Later |  |

## AA. Policies, pricing & trust (additional)

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 199 | Review integrity policy | M2 | Public page on honest testimonials. Built in SPP-039 |
| 200 | GDPR compliance and DPA | M2 | Needed before charging businesses outside Cameroon |
| 201 | Usage-based pricing | Later |  |
| 202 | Onboarding on every plan | M1 | Self-service guided checklist |
| 203 | Multilingual website (non-feature) | M1 | Home page in French and English. Built in SPP-039 |
| 204 | Public rights charter (non-feature) | Practice |  |

## AB. Senja, seen from inside

| # | Capability | Milestone | Notes |
| --- | --- | --- | --- |
| 205 | Website scan at sign-up | Later |  |
| 206 | Private feedback forms | M2 | Built in SPP-046, with up to 20 forms for a business |
| 207 | Form templates | M2 | 13 templates. Built in SPP-046 |
| 208 | Automations by event | M2 | Ask some days after the service (SPP-044) and thank in the owner's words (SPP-045): built, in review. No purchase trigger; the others later |
| 209 | Recent sales popups | Later | Needs payments and shows who bought |
| 210 | Questions to your testimonials | Later | Most small businesses will have too few testimonials |
| 211 | Customers can react to a thank-you | Later |  |

## Sources
- [[Social Proof Platform - Competitor Research]] (researched 2026-11-03 and 2027-01-01)
- [Google review snippet rules](https://developers.google.com/search/docs/advanced/structured-data/review-snippet), read 2026-12-29, for item 79
- [FTC questions and answers on reviews and testimonials](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers), read 2026-12-29, for items 23 and 25
