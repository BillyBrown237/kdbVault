---
type: dpia
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2027-01-01
tags: [social-proof-platform, dpia]
---
# Social Proof Platform - Data Protection Impact Assessment

| | |
| --- | --- |
| **Status** | Draft; legal review needed before real beta data is collected |
| **Owner** | Aniki |
| **Frameworks** | Cameroon Law No. 2024/017 of 23 December 2024, GDPR as design baseline; other countries to be verified |

> Engineering assessment, not legal advice.

## 1. Processing overview

Businesses invite their customers to leave a testimonial. We store it, and publish it on the business's site only if the author agreed and the business approved.

**Proposed roles, to be confirmed by a lawyer:** each business is the controller for its testimonials and we act as its processor. We are the controller for business accounts, security logs and abuse reports.

Cameroon's law gave organisations until 23 June 2026 to comply, so it already applies. A law firm summary says that transfers abroad need prior authorisation and adequate safeguards. This directly affects EU hosting and every foreign supplier below.

## 2. Data subjects

| Subject | Relationship |
| --- | --- |
| Authors | Customers of the business; no account with us |
| Business owners | Our customers |
| Request recipients | People named in a request who may never answer |
| Visitors | People viewing a wall or widget, or taking the quiz on our home page |
| Reporters | People who report content |

## 3. Data inventory

| Data | Subject | Purpose | Lawful basis (proposed) | Retention | Stored where | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Name, words, optional rating, role, company, photo, voice recording | Author | Publish the testimonial | Consent | Until withdrawn or deleted; withdrawn content 30 days; rejected 90 days | Database, storage, CDN once approved | Business; public once approved |
| Imported testimonial: name, words, optional date, rating, role, company; its source and the owner's declaration | Author who never used our form | Publish a testimonial the business received elsewhere | Consent given to the business, declared by it | As above; the declaration goes with the testimonial | Database, CDN once approved | Business; public once approved, with the source |
| Screenshot of a message, and photo of the author, added by the owner (SPP-048) | Author who never used our form; perhaps other people in the message | The owner's proof (screenshot); show the testimonial (photo) | Consent given to the business, declared by it | With the testimonial; 24 hours if never used | Database, storage; CDN for an approved photo | Screenshot: business only, never public. Photo: public once approved |
| Email (optional) | Author | Send the manage link | Consent | Until the link is sent, usually within a minute | Database | Nobody; never shown to the business or the public |
| Tags the business puts on a testimonial (free text, can say something about the author) | Author | Let the business sort its testimonials | Legitimate interest | Until the tag, the testimonial or the account is deleted | Database | Business only; not on the author's page, so part of a copy on request |
| Service used: chosen by the author (kept as a tag) or named by the business in a request | Author, recipient | Sort testimonials by service | Consent (author); legitimate interest (request) | As the testimonial or the request | Database | Business only, never published. Can say something sensitive, for example the service of a clinic |
| Private feedback (SPP-046): answers, language, date; optional rating, name, role, company and service; optional phone number or email for a reply | Customer who answers a private form | Pass their words to the business | Consent, given by sending them | 365 days, or until the owner erases it or deletes the account | Database | Business only, never published |
| Recipient email (optional) | Recipient | The request itself when the owner gives a day of service (SPP-044), and at most two reminders | Legitimate interest | Until the second reminder, the answer, a refusal or the owner's stop; at most 90 days | Database | Business |
| Day of the service (SPP-044) | Recipient | Ask at the right moment | Legitimate interest | Name and day: 90 days after the day planned for the request | Database | Business. For some trades it can say something sensitive |
| Recipient phone number (optional) | Recipient | Open the right conversation in the owner's WhatsApp | Legitimate interest | Until the answer or the deletion of the request; at most 90 days | Database | Business |
| Fingerprint of a refused email | Recipient | Respect the refusal with every business | Legitimate interest | No end date | Database; list of erasures beside the backups for 36 days | Nobody |
| Consent record | Author | Prove permission | Legal claims or obligation | Same as the testimonial, then a record without identity | Database | Business, operator |
| Recipient name | Recipient | Track a request | Legitimate interest | 90 days if unanswered | Database | Business |
| Email, password hash, language | Owner | Provide the service | Contract | Life of the account; erased within 24 hours of deleting it | Database | Operator |
| Own name (optional) and choice of emails (SPP-040) | Owner | Address the person, send only the emails they want | Contract | As above | Database | Operator; the name is never shown to the public |
| Website, WhatsApp number, town (all optional; can be personal data of someone who works alone) (SPP-040) | Owner | Let a visitor of the public page contact the business | Contract; the owner enters them to be published | Until the owner empties them or deletes the account | Database | Public on the public page, and in search engines unless the owner switches that off |
| Signed-in devices: browser, system, times of signing in and of the last visit, and a mark in the browser that it is known (SPP-041) | Owner | Sign a device out, warn about a new one | Legitimate interest: security | 14 days without a visit, 12 hours on a shared computer, 90 days at most; all end after a restore. The mark stays in the browser for a year | Database; the owner's browser | The owner; operator through the database |
| Recent activity of the account: kind of event, browser, system, time; never a network address (SPP-041) | Owner | Let the owner notice misuse | Legitimate interest: security | 90 days | Database | The owner; operator through the database |
| Two-step sign-in: the secret shared with the phone app, encrypted, and fingerprints of the recovery codes (SPP-041) | Owner | Ask for a code from the phone. We learn nothing about the phone, not even its number | Contract; legitimate interest: security | Until it is switched off, replaced or the account is deleted | Database, sealed with a key outside it | Nobody |
| New sign-in address that waits for confirmation (SPP-041) | Owner | Change the address safely | Contract | Until it is confirmed or cancelled, or the account is deleted | Database | Operator |
| Mark that somebody is an administrator, and since when (SPP-042) | People who run the platform | Open the administration page to them only | Legitimate interest | Until the operator removes it or the account is deleted | Database | Operator |
| Quiz on the home page: email address, six answers, language, dates, and when they agreed to tips (SPP-043) | Visitor who takes the quiz | Send the score; send tips if they agreed | The person's request (score); consent, in a separate box that is not ticked (tips) | 30 days for the score alone; 24 months after the last quiz with tips; until the link in the email is pressed | Database | Administrators |
| Fingerprint of an address that wants no more emails about the quiz (SPP-043) | Visitor, or whoever owns the address | Never write to it again | Legitimate interest | No end date | Database | Nobody |
| Network address, browser type | All page users | Security and spam limits | Legitimate interest | Up to 10 minutes; not in our logs. Suppliers keep their own | Memory | Nobody |
| Report and email | Reporter | Handle abuse | Legitimate interest | 12 months after closing | Database | Operator |
| Mobile Money number | Owner, or whoever pays for them | Ask for a payment | Contract | Until the payment has ended, usually minutes; then only the last two digits | Database | Payment provider |
| Payments and invoices: business name, optional address, tax number and reference, amounts, dates | Owner | Contract and accounts | Legal obligation | Ten years, also after the account is deleted | Database | Business, operator |

Visitors are not tracked: no cookies or identifiers in widgets and walls. We keep only daily totals per business of how often pages and widgets were opened, erased with the business. The CDN processes their network address to deliver files.

## 4. Recipients and processors

| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| Server and database host (to choose) | All | Hosting | EU proposed; authorisation question for Cameroon |
| Cloudflare | Photos, voice recordings, snapshots, network addresses | Storage and delivery | Global network; agreement needed |
| Email provider (to choose) | Email, name | Messages | Prefer an EU region |
| Error monitoring (to choose) | Identifiers only | Operations | No personal content allowed |
| Mobile Money provider (to choose) | Number that pays, amount, our number for the payment | Collect payments | Not connected yet; agreement needed |

## 5. Risks to individuals

| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| Published without real agreement | Medium | High | Unticked box, clear wording, stored version, no manual entry in M1. Imports: see the next line | Low |
| An owner imports words whose author did not agree, or changes them (SPP-035) | Medium | High | Agreement ticked for each author and a declaration that is kept; never shown as our own proof of consent; the source is public; report form; 2,000 a day at most | Medium |
| Author cannot get content removed | Medium | High | Manage link, report form, removal within minutes | Low |
| Private data exposed to another business | Low | High | Two isolation layers and tests | Low |
| Copies remain elsewhere after withdrawal | High | Medium | Explained before consent; caches purged | Medium |
| Sensitive details in free text (health, for example) | Medium | High | Hint on the page, approval step, quick removal | Medium |
| Photo reveals a location | Medium | Medium | Location data removed | Low |
| Reminders to someone who does not want them | Medium | Medium | Two at most; one click refuses all, from every business; limits for each business and mailbox; address erased early | Low |
| A first request by email to a customer who never agreed to one (SPP-044) | Medium | Medium | 3 emails at most, the reminders included; a refusal counts for every business; 50 first messages a day for a business and 3 a week for a mailbox; no web addresses in the owner's text | Medium until the lawyer answers |
| A voice says more than words: who it is, an accent, a state of health, or other people in the room | Medium | Medium | Recorded only after pressing a button; the author listens first and can choose to write; the business listens before publishing; the voice is never used to recognise someone; the owner can switch voice notes off | Medium |
| A published voice is copied to imitate the person | Low | High | The permission text names the recording; two minutes at most; removal within minutes. A copy that someone has already made cannot be called back | Medium |
| A child submits | Low | High | Service not aimed at children; confirmation of age in the consent text | Low |

## 6. Data subject rights

| Right | How |
| --- | --- |
| Information | Short notice above the permission box naming the business, with a link to the full notice |
| Access and portability | Manage page shows everything held; copy on request; CSV for the business. Account holders download the data of their account themselves (SPP-040): a file made at that moment, of which we keep no copy |
| Correction | The manage page shows the original and the version shown. The author agrees to or refuses a proposed correction, or asks for exactly their own words. To change their words: delete, then submit again |
| Withdraw consent | Manage page, as easy as giving it |
| Erasure | Manage page or report form; live systems within 24 hours, backups within 35 days |
| Complaint | Contact address and the relevant authority in the notice |

**Proposed consent wording (version 5, to be reviewed):**

> I agree that {business} may publish my testimonial, with my name and the voice recording, photo, role and company I have given, on its website and marketing pages, whole or as an excerpt marked as such, with spelling corrected. I am at least 18. I can withdraw this at any time using my private link. Copies already shared elsewhere may remain.

> J'accepte que {business} publie mon témoignage, avec mon nom ainsi que l'enregistrement de ma voix, la photo, la fonction et l'entreprise que j'ai donnés, sur son site et ses supports marketing en ligne, en entier ou par un extrait signalé, orthographe corrigée. J'ai au moins 18 ans. Je peux retirer cet accord à tout moment avec mon lien privé. Des copies déjà partagées ailleurs peuvent subsister.

## 7. Conclusion

The design keeps the risks manageable, but **no real author data should be collected until a lawyer answers these questions**:
1. Which declaration or authorisation does this processing need in Cameroon, and from whom while the authority is being set up?
2. May the data be hosted in the EU, and under what conditions?
3. Are the controller and processor roles right, and what agreement must businesses accept?
4. Are the consent wording and retention periods acceptable?

The draft texts (SPP-027) also make these choices, for the lawyer to check:
- We tell a business about a data incident within 48 hours of learning of it
- A business removes its own copies within 7 days after an author withdraws
- We answer people's requests within 30 days
- Important changes, new suppliers and the end of the service are announced 30 days ahead
- Creating an account accepts the terms and the data agreement. The accepted version is not stored; only the account's date is

And three facts to judge:
- The internal log of actions has no end date
- An account whose email was never confirmed is kept until someone asks for its removal
- If the email with the private link cannot be sent, the address stays until the testimonial is erased

Email reminders (SPP-032) add these for the lawyer:
- Is legitimate interest enough for a business to give us a customer's email for two reminders, or is the customer's agreement needed first?
- A refusal is kept as a fingerprint without an end date, also after the business has gone. Someone who already knows an address could recompute its fingerprint

Asking after the service (SPP-044) adds these for the lawyer:
- May a business have us send a first request by email to its own customer without earlier consent, under Cameroon's rules on electronic communication and the 2024 data protection law?
- Is the refusal link in that first email enough?
- Is the business's promise in the data agreement (the customer gave the address and can expect this request) the right basis?

Importing and lists of customers (SPP-035) add these for the lawyer:
- Is the business's declaration enough for us to publish an imported testimonial, or must we see the author's agreement?
- Must the author of an imported testimonial be told that we keep it? We have no address to write to them
- May a business give us the phone numbers of its customers for this purpose?

Importing from a screenshot or by hand (SPP-048) adds these for the lawyer:
- Is the new declaration about the author's photo enough?
- May we keep a screenshot that can show other people, if the owner is asked to cover them?

Plans and payments (SPP-036) add these for the lawyer, and an accountant:
- Must invoices be kept for ten years, as the OHADA accounting act says for books and documents, also when they name a person whose account is deleted?
- Which taxes and details must an invoice show, and does the new electronic invoicing in Cameroon apply to us?
- Is a refund within 14 days enough, and does the law ask for more?

Voice recordings (SPP-030) are covered above. Two questions about them for the lawyer:
- Is a recording of a voice, never used to recognise someone, ordinary personal data under the Cameroonian law? We assume so
- Turning recordings into text is **not** built. It would send voices to one more supplier, probably abroad, so it first needs an agreement with that supplier, a new consent wording, and a change of this document and the privacy notice

## 8. Review log

| Date | Change |
| --- | --- |
| 2026-11-04 | Template |
| 2026-12-29 | First full draft for M1 |
| 2026-12-30 | As built: the author's email is erased once the link is sent, and an owner's account within 24 hours. Both are stricter than planned. The wording below is version 3 in the code |
| 2026-12-30 | Draft texts written (SPP-027); their choices added to section 7 |
| 2026-12-31 | Voice recordings added (SPP-030): inventory, recipients, two risks, consent wording version 4, questions for the lawyer |
| 2026-12-31 | Email reminders to invited customers (SPP-032): two new kinds of data, one risk, two questions. Draft texts now version 0.2 |
| 2026-12-31 | Link to one testimonial, badge and embedded form (SPP-034): no new kind of data and no new recipient chosen by us. The owner can now send an approved testimonial by messenger; the preview (name, first words, stars, no photo) stays in chats after a withdrawal, which the privacy notice now says. The badge's file holds only names and photos that are already public |
| 2026-12-31 | Import of testimonials and lists of customers (SPP-035): two new kinds of data, one risk, three questions. Both draft texts completed |
| 2026-12-31 | Corrections and excerpts (SPP-038): one new kind of data, the corrected or shortened version of an author's answers, erased with the testimonial. Consent wording version 5. Draft texts now version 0.4. Question for the lawyer: may excerpts and spelling corrections be used for testimonials given under version 4 or earlier? |
| 2026-12-31 | Plans and payments (SPP-036): two new kinds of data, one recipient, three questions. Draft texts now version 0.5. Nothing is sent to a real provider yet |
| 2027-01-01 | Services in the form (SPP-037): one new kind of data, the service an author used. Draft texts now version 0.6. The permission is never translated: a page in a language the owner wrote still shows it in French or English. Question for the lawyer: is that enough for an author who reads neither well? |
| 2027-01-01 | Settings of owners (SPP-040): two new kinds of data, no new recipient chosen by us. An owner can put a phone number on a public page; the screen says so beside the field, and the public page can be kept out of search engines. New emails: a withdrawal of an approved testimonial (on), a weekly summary (off until chosen). Draft privacy notice now version 0.7 |
| 2027-01-01 | Protection of accounts (SPP-041): four new kinds of data, all about account holders and only for security, no new recipient. No network address is kept. All of it is in the file the owner can download, except the secret and the codes. Draft privacy notice now version 0.8 |
| 2027-01-01 | Two-step sign-in for everybody (SPP-042): an administrator can require it. Owners then need a phone or a computer with an authenticator app; they choose which, and we send nothing to its maker. The administration page shows totals, no names. Question for the lawyer: may a service require this without offering another way in? |
| 2027-01-01 | Social proof score (SPP-043): two new kinds of data, about visitors who are not customers yet. Tips need their own agreement, and the download for a mailing service holds only those who gave it. The browser remembers for 30 days, or a year, that the quiz was shown. Draft privacy notice now version 0.9 |
| 2027-01-01 | Asking after the service and the owner's thank-you (SPP-044, SPP-045): one new kind of data, the day of the service; the customer's address now also serves for the request itself; one risk and three questions for the lawyer. Draft texts now version 0.11 |
| 2027-01-01 | Several forms and private feedback (SPP-046): one new kind of data. A customer can stay anonymous, but with a personal link the business can work out whose answer it is, and the privacy notice says so. Draft texts now version 0.12 |
| 2027-01-01 | Import page (SPP-048): one new kind of data, screenshots, kept as the owner's private proof, and photos that the owner adds. What is cut or covered never leaves the device, and no outside service reads the words. Came with draft texts 0.10 |

## Sources
- [LEX Africa on compliance with the Cameroonian law](https://lexafrica.com/2025/10/cameroon-data-protection-law-compliance/), read 2026-12-29. This is a law firm's commentary; the text of the law itself was not read.
