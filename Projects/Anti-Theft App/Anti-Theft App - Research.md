---
type: research
project: "[[Anti-Theft App]]"
created: 2026-10-29
tags: [anti-theft, research]
---
# Anti-Theft App - Research

Working notes for November and December: fill these before the January sprint plan. Back to [[Anti-Theft App]] · [[Anti-Theft App - Backlog]].

## Play Store policies

Every row flagged Policy in the backlog maps to one of these. The "Verify" column is written from general knowledge, not checked against today's Play Console Help, so confirm each one before January.

| Policy area | Backlog rows | Verify | Mitigation |
| --- | --- | --- | --- |
| Device Admin API | [[AT-D1\|D1]], [[AT-T1\|T1]], [[AT-R4\|R4]], [[AT-R7\|R7]] | Whether anti-theft still qualifies, and that the failed-password callback works on your target SDK | Request only the admin policies you use (watch login, lock, wipe); explain each in onboarding |
| Camera foreground service | [[AT-E1\|E1]], [[AT-E7\|E7]], [[AT-R5\|R5]] | Foreground service type declaration (Android 14+) and background camera start limits | Capture from a lock-screen activity; test on Android 14, 15 and 16 |
| Background location | [[AT-A11\|A11]], [[AT-D13\|D13]], [[AT-R1\|R1]] | Prominent disclosure + Play Console declaration form | Not needed in P1a: location is read while the capture screen is visible ([[AT-ADR-013 - Capture launch path\|ADR-013]]). Needed from P2 for trail, geofence and remote locate |
| SMS permissions | [[AT-A5\|A5]], [[AT-R9\|R9]], [[AT-D12\|D12]] | Restricted permission with a declaration; check if anti-theft is an allowed use | Fallback: server-side SMS gateway instead of sending from the phone |
| Accessibility API | [[AT-L1\|L1]], [[AT-T11\|T11]], [[AT-L4\|L4]] | Non-accessibility use is heavily restricted | Prefer Usage Access for detecting app opens; avoid Accessibility unless approved |
| Usage Access | [[AT-L1\|L1]], [[AT-D20\|D20]], [[AT-E10\|E10]] | User grants it in system settings; disclosure needed | Clear in-app explanation screen before sending the user to settings |
| Microphone / audio | [[AT-E8\|E8]], [[AT-R6\|R6]] | Microphone foreground service type + disclosure; local recording-consent laws | Off by default; Pro opt-in with a warning |
| Stalkerware / hidden apps | [[AT-T8\|T8]], [[AT-T9\|T9]], [[AT-T10\|T10]], [[AT-E11\|E11]] | Rules for apps that hide their icon or notification, or monitor activity | Keep the Play build visible; put full stealth in a separate sideload build if at all |
| Display over other apps (`SYSTEM_ALERT_WINDOW`) | [[AT-E1\|E1]], [[AT-D1\|D1]] | How Play treats this permission for a security app; disclosure wording | Explain in onboarding why it is needed (open the capture screen over the lock screen); show it in the health check |
| Full-screen intent (`USE_FULL_SCREEN_INTENT`) | [[AT-E1\|E1]] | Granted by default only to calling/alarm apps since Android 14; Play declaration | Fallback path only; ask the user to enable it when path 1 fails |
| Data safety form | All | Declare photos, location, device IDs collected and why | Fill it from this table on day one; update it with each new data type |

## Competitors

Install each for a week in November and fill a row from use plus their Play reviews; the last column feeds new backlog rows. Android's own Theft Detection Lock and Find My Device are the free baseline every paid app must beat.

| App | Price | Reviews praise | Reviews complain about | Gap to exploit |
| --- | --- | --- | --- | --- |
| Android Theft Detection Lock + Find My Device | Free, built in | | | |
| Lockwatch | | | | |
| Third Eye | | | | |
| Hammer Security | | | | |
| Prey | | | | |
| CrookCatcher | | | | |
