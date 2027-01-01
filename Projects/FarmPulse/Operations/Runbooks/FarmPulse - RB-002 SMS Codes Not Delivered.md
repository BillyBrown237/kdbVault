---
type: runbook
project: "[[FarmPulse]]"
id: RB-002
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, runbook]
---
# FarmPulse - RB-002 SMS Codes Not Delivered

| | |
| --- | --- |
| **Severity** | SEV-2 if an operator or everyone is affected; SEV-3 for one person |
| **Process** | [[FarmPulse - Incident Response]] |
| **Design** | [[FP-ADR-017 - Sign in with a phone number and an SMS code\|ADR-017]] · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] |
| **Last tested** | Not yet: nothing is built and no supplier is chosen |

> Commands, dashboards and supplier contacts do not exist yet. Each line marked **To add** must be completed by [[FP-116]], before the pilot.

## When to use
- SLO-3 alert: too few codes are entered after being requested
- A farmer says that the code does not arrive
- The cost or the number of SMS jumps

People who are already signed in are **not** affected. Even with an expired session, they keep recording on the phone ([[FP-117]]); only sync waits.

## Diagnose
1. **One person or many? Which operator?** Compare MTN, Orange and Camtel. *To add: the view by operator*
2. **One person:** is the number right, with the country code? Is the phone able to receive any SMS? Did they ask for too many codes and reach the limit? Did they type an older code?
3. **Many people:** is the supplier reporting a problem? Is the account out of credit? *To add: the supplier's status page, account and contact*
4. **One operator only:** is the sender name still registered? For one supplier, Twilio, sender names must be registered with the operators in Cameroon and this takes about 3 weeks ([Twilio's page on Cameroon](https://www.twilio.com/en-us/guidelines/cm/sms), read 2027-01-01). Register it long before the pilot
5. **Many requests, few correct entries, unusual numbers or countries:** probably fraud to earn SMS fees, threat T2 of the [[FarmPulse - Threat Model|Threat Model]]
6. **Codes arrive late, after 10 minutes:** the codes are expired when they arrive. This is a delivery problem, not a wrong code

## Mitigate
1. One person: wait for the limit to end, check the number, ask for **one** new code and use only the last one received
2. Supplier down or one operator failing: send through the second supplier. *To add: how to switch. A second supplier is a proposal from the February 2026 document, not chosen yet*. From M3, if WhatsApp is open for codes, also put it first in the table of channels ([[FP-259]]), and put SMS back first when the incident ends
3. No credit: add credit, then set the alert earlier
4. Fraud: block the countries that are not open, lower the limits, block the source. Do not remove the limits to "help" real users
5. Codes late: make them valid for longer only for the time of the incident, and note when it ends. Never longer than 30 minutes (proposed)
6. **Never** ask for a code, read one from the system, or sign in for a farmer. There is no secret way in, and none should be built in a hurry
7. Tell the farmers who are waiting to keep recording. A person on a **new** phone cannot do this: they use the notebook meanwhile

## Verify and close
- A real code arrives in less than 1 minute on a phone of each operator. *To add: who holds the test numbers*
- The share of codes entered is back to its usual level for 1 hour
- Temporary changes are removed: validity, limits, blocked countries

## After
Record the timeline in the incident note; postmortem if SEV-1/2; follow-ups become stories. Note the cost of the incident in SMS, and update the [[FarmPulse - Capacity Plan|Capacity Plan]] if the price or the supplier changed.
