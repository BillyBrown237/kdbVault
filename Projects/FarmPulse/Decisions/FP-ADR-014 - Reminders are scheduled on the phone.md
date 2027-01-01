---
type: adr
project: "[[FarmPulse]]"
adr: "014"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-014 · Reminders are scheduled on the phone

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

Vaccines and treatments are due on certain days, and a busy day makes them easy to forget. The farmer must be reminded before the day and on the day, even when the phone has had no internet for a week (FR-033).

In February 2026 the server sent the reminders. A server cannot reach a phone without internet, and it does not know what was recorded on that phone since the last sync.

Android and iPhone also limit what an app can do while it is closed. These limits decide how many reminders can be promised.

**Where the decision comes from.** Proposed by Claude on 2027-01-01, from the need to work offline and from the official documents listed below. **It waits for Aniki's yes or no.**

## Decision drivers

- Works without internet
- Still works when the phone limits the app
- Does not annoy the farmer with many messages
- No permission that Google Play could refuse
- The same behaviour on Android and iPhone, as far as possible

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **One grouped reminder a day, scheduled on the phone** | Works offline. Knows what was just recorded. Fits the strictest limit of Android, one alarm a day | It can be late, usually up to an hour. Not for an exact time |
| One exact alarm per treatment, scheduled on the phone | Rings at the exact minute | Android 14 refuses the permission to most new apps by default. The farmer would have to find a setting. Many alarms are lost when Android limits the app |
| Push messages from the server (February) | One place to manage. Easy to change | Nothing arrives without internet. Wrong when the phone holds records not sent yet |
| SMS from the server | Reaches any phone with a network | Costs money for each message. Same problem of records not sent yet. Possible later as an extra (FR-086, M4) |

## Decision

We choose **One grouped reminder a day, scheduled on the phone** because it is the only option that works without internet and survives the limits of the phone.

- At the farm's hour (08:00 by default), one message lists the work of the day, the work of tomorrow, and what is late.
- With a single task, the message names the vaccine and the batch, and a tap opens it.
- The app promises "in the morning", not an exact minute.
- **The home screen is the reliable list.** A reminder is a help, never the only sign.
- The schedule is rebuilt after each record, each sync, a restart, an update, and a change of clock or time zone.
- On iPhone, the next 30 days are scheduled in advance and refilled each time the app runs.

If Aniki prefers an exact time, the second option can be added later as a choice in the settings, for farmers who accept to change a permission.

## Consequences

- Good: no server, no internet and no cost for a reminder.
- Good: one calm message a day, even with five batches.
- Bad: after long periods without opening the app, Android may delay or stop reminders. Nothing in the app can prevent it.
- Bad: a second phone of the farm that is offline can still announce a treatment already done on the first. Accepted.
- Bad: phone makers add their own limits, so it must be tested on the farmers' real phones.
- Bad: the evening summary of [[FP-190]] (M3) is a second message a day. On a phone that Android limits to one alarm a day, it can come late or not at all. Test both together in that story.

## Confirmation

- [[FP-149]]: a low-end phone, closed for 24 hours in airplane mode with battery saving on, and the time of the reminder written down.
- The app compares the planned and the real time of each reminder during the pilot. If fewer than 9 in 10 arrive before 10:00 (proposed limit), look at this decision again.

## Links

- Design: [[FarmPulse - DD-008 Mobile App and User Experience|DD-008]], sections 4.4 and 4.5
- Sources, all read on 2027-01-01:
  - [Exact alarms are refused by default on Android 14](https://developer.android.com/about/versions/14/changes/schedule-exact-alarms) and [schedule alarms](https://developer.android.com/develop/background-work/services/alarms)
  - [Google Play policy](https://support.google.com/googleplay/android-developer/answer/16558241): the other exact alarm permission is for alarm and calendar apps
  - [App Standby Buckets](https://developer.android.com/topic/performance/appstandby): one alarm a day in the most limited state, reached after 8 days without use on Android 13 and later
  - [Apple](https://developer.apple.com/documentation/uikit/uilocalnotification): at most 64 waiting notifications per app, confirmed by an [Apple engineer in January 2026](https://developer.apple.com/forums/thread/811171)
