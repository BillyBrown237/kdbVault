---
type: dpia
project: "[[Site Checker]]"
status: draft
version: 0.1
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [site-checker, dpia]
---
# Site Checker - Data Protection Impact Assessment

| | |
| --- | --- |
| **Status** | Draft; legal review needed before launch |
| **Owner** | Aniki (controller) |
| **Frameworks** | Applicable laws for the users' countries (verify), GDPR as design baseline |

> Engineering assessment, not legal advice.

## 1. Processing overview

The tool reads public websites and records, for each one, measurements and the contact routes the site itself publishes. Aniki uses the result to decide whom to contact about [[AI-Built Site Fixes]]. Everything runs on Aniki's laptop; results are files in his vault or next to the tool.

## 2. Data subjects

| Subject | Relationship |
| --- | --- |
| Site owners (prospects) | Creators and small-business owners whose public sites are checked |
| Clients | Owners who hired Aniki and signed a scope file (M2) |

## 3. Data inventory

| Data | Subject | Purpose | Lawful basis | Retention | Stored where | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Site URL and measurements | Prospect | Decide whether to contact; write the finding | Legitimate interest (verify) | 6 months after last contact if no reply | CSV and report files; vault Leads note after verification | Aniki |
| Owner name as shown on the site | Prospect | Address the message | Legitimate interest (verify) | As above | As above | Aniki |
| Published contact routes (contact page URL, business email, social profile URLs) | Prospect | Send one message and one follow-up | Legitimate interest (verify) | As above | As above | Aniki |
| Masked secret prefix (first 6 characters) | Prospect | Tell the owner what is exposed | Legitimate interest (verify) | Deleted once reported or not pursued | Report files | Aniki |
| Scope file and findings | Client | Authorized checks and monthly care | Contract | Length of contract plus a period to decide (open question) | Client folder | Aniki |

## 4. Recipients and processors

| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| None in M1 | — | Everything runs locally | The vault's git is local for now. Once it is pushed, the remote host stores the Leads note: use a private repository |

## 5. Risks to individuals

| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| Unwanted contact | Medium | Low | One message and one follow-up, then stop; honor any request to stop at once | Low |
| A found secret leaks from the report files | Low | High for the owner | Store masked only (NFR-002); never use or test it | Low |
| Laptop or vault exposed | Low | Medium | Store business contact routes only; delete on the retention date | Low |
| Profiling beyond what the site publishes | Low | Medium | No enrichment from other sources in M1 | Low |

## 6. Data subject rights

| Right | How |
| --- | --- |
| Access and portability | Send the person their row and report file on request |
| Erasure | Delete their row and report files on request, and add the host to a do-not-contact list |

## 7. Conclusion

Low risk, provided secrets are masked, the contact limit is kept and retention is applied. Rules on unsolicited business messages differ by country (for example the UK and the US): check them before the first email, which is why the plan prefers the site's own contact form.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Retention for prospects who never reply? **Answered 2026-11-14:** 6 months | Aniki | Done |
| 2 | Is the vault's git backup pushed to a remote? **Answered 2026-11-14:** local for now, will be pushed. Which host, and is the repository private? | Aniki | Before the first push |
| 3 | Which country rules apply to contacting UK and US site owners by contact form and by email? | Aniki | Before the first email |

## 8. Review log

| Date | Change |
| --- | --- |
| 2026-11-14 | First draft, written with Claude |
| 2026-11-14 | Retention set to 6 months; git remote noted as planned |
