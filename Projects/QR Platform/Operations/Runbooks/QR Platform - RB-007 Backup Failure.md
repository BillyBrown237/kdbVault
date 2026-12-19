---
type: runbook
project: "[[QR Platform]]"
id: RB-007
status: draft
owner: Aniki
created: 2026-12-19
updated: 2026-12-19
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-007 Backup Failure

| | |
| --- | --- |
| **Severity** | SEV-3 for one failed or late backup; SEV-2 if backups fail 2 days in a row or no usable backup is within 48 hours |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
The nightly backup timer alerts on failure; no new off-site dump exists by 06:00 UTC; the latest backup is older than 24 hours; the encryption or upload step failed.

## Diagnose
1. Check the timer and the last run: `systemctl status qrp-backup.timer`, `journalctl -u qrp-backup.service --since "24 hours ago"`.
2. Check host space: `df -h` (a full disk is handled with [[QR Platform - RB-005 Disk Full|RB-005]]).
3. Check PostgreSQL: is it running and accepting connections? See [[QR Platform - RB-001 Redirect Errors or Latency|RB-001]].
4. Check the upload: `rclone about remote:qrp-backups` and the bucket listing; confirm the remote configuration and credentials still work, and that the `age` key is readable on the host.
5. Check the network and the provider status (Cloudflare R2 or Backblaze B2).

## Mitigate
1. Fix the cause found in Diagnose: free disk, start PostgreSQL, renew credentials, or retry after a provider outage.
2. Run the backup by hand: `systemctl start qrp-backup.service`. Run the files and configuration backups too if they failed.
3. Confirm the fresh dump is encrypted and off-site: `rclone ls remote:qrp-backups/pg | tail`, and that the file size is plausible; test decryption to `/dev/null`: `age -d -i key.txt <dump>.age > /dev/null`.
4. If two nights failed and the provider outage continues, write a local encrypted dump on the host as a stopgap and record in the incident note that the RPO is at risk.
5. If credentials may be exposed, follow [[QR Platform - RB-006 Leaked Secret|RB-006]].

## Verify and close
The next scheduled backup succeeds and is off-site by 06:00 UTC; the decryption check passes; the last restore drill is recent enough (run one if it is older than 30 days or the backup format changed). Record the missed nights in the incident note.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
