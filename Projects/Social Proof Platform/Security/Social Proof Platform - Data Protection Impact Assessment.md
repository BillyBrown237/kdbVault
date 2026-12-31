---
type: dpia
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-31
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
| Visitors | People viewing a wall or widget |
| Reporters | People who report content |

## 3. Data inventory

| Data | Subject | Purpose | Lawful basis (proposed) | Retention | Stored where | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Name, words, optional rating, role, company, photo, voice recording | Author | Publish the testimonial | Consent | Until withdrawn or deleted; withdrawn content 30 days; rejected 90 days | Database, storage, CDN once approved | Business; public once approved |
| Email (optional) | Author | Send the manage link | Consent | Until the link is sent, usually within a minute | Database | Nobody; never shown to the business or the public |
| Tags the business puts on a testimonial (free text, can say something about the author) | Author | Let the business sort its testimonials | Legitimate interest | Until the tag, the testimonial or the account is deleted | Database | Business only; not on the author's page, so part of a copy on request |
| Recipient email (optional) | Recipient | At most two reminders | Legitimate interest | Until the second reminder, the answer, a refusal or the owner's stop; at most 90 days | Database | Business |
| Fingerprint of a refused email | Recipient | Respect the refusal with every business | Legitimate interest | No end date | Database; list of erasures beside the backups for 36 days | Nobody |
| Consent record | Author | Prove permission | Legal claims or obligation | Same as the testimonial, then a record without identity | Database | Business, operator |
| Recipient name | Recipient | Track a request | Legitimate interest | 90 days if unanswered | Database | Business |
| Email, password hash, language | Owner | Provide the service | Contract | Life of the account; erased within 24 hours of deleting it | Database | Operator |
| Network address, browser type | All page users | Security and spam limits | Legitimate interest | Up to 10 minutes; not in our logs. Suppliers keep their own | Memory | Nobody |
| Report and email | Reporter | Handle abuse | Legitimate interest | 12 months after closing | Database | Operator |

Visitors are not tracked: no cookies or identifiers in widgets and walls. We keep only daily totals per business of how often pages and widgets were opened, erased with the business. The CDN processes their network address to deliver files.

## 4. Recipients and processors

| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| Server and database host (to choose) | All | Hosting | EU proposed; authorisation question for Cameroon |
| Cloudflare | Photos, voice recordings, snapshots, network addresses | Storage and delivery | Global network; agreement needed |
| Email provider (to choose) | Email, name | Messages | Prefer an EU region |
| Error monitoring (to choose) | Identifiers only | Operations | No personal content allowed |

## 5. Risks to individuals

| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| Published without real agreement | Medium | High | Unticked box, clear wording, stored version, no manual entry in M1 | Low |
| Author cannot get content removed | Medium | High | Manage link, report form, removal within minutes | Low |
| Private data exposed to another business | Low | High | Two isolation layers and tests | Low |
| Copies remain elsewhere after withdrawal | High | Medium | Explained before consent; caches purged | Medium |
| Sensitive details in free text (health, for example) | Medium | High | Hint on the page, approval step, quick removal | Medium |
| Photo reveals a location | Medium | Medium | Location data removed | Low |
| Reminders to someone who does not want them | Medium | Medium | Two at most; one click refuses all, from every business; limits for each business and mailbox; address erased early | Low |
| A voice says more than words: who it is, an accent, a state of health, or other people in the room | Medium | Medium | Recorded only after pressing a button; the author listens first and can choose to write; the business listens before publishing; the voice is never used to recognise someone; the owner can switch voice notes off | Medium |
| A published voice is copied to imitate the person | Low | High | The permission text names the recording; two minutes at most; removal within minutes. A copy that someone has already made cannot be called back | Medium |
| A child submits | Low | High | Service not aimed at children; confirmation of age in the consent text | Low |

## 6. Data subject rights

| Right | How |
| --- | --- |
| Information | Short notice above the permission box naming the business, with a link to the full notice |
| Access and portability | Manage page shows everything held; copy on request; CSV for the business |
| Correction | Withdraw or delete, then submit again |
| Withdraw consent | Manage page, as easy as giving it |
| Erasure | Manage page or report form; live systems within 24 hours, backups within 35 days |
| Complaint | Contact address and the relevant authority in the notice |

**Proposed consent wording (version 4, to be reviewed):**

> I agree that {business} may publish my testimonial, with my name and the voice recording, photo, role and company I have given, on its website and marketing pages. I am at least 18. I can withdraw this at any time using my private link. Copies already shared elsewhere may remain.

> J'accepte que {business} publie mon témoignage, avec mon nom ainsi que l'enregistrement de ma voix, la photo, la fonction et l'entreprise que j'ai donnés, sur son site et ses supports marketing en ligne. J'ai au moins 18 ans. Je peux retirer cet accord à tout moment avec mon lien privé. Des copies déjà partagées ailleurs peuvent subsister.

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

## Sources
- [LEX Africa on compliance with the Cameroonian law](https://lexafrica.com/2025/10/cameroon-data-protection-law-compliance/), read 2026-12-29. This is a law firm's commentary; the text of the law itself was not read.
