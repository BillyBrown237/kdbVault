---
type: runbook
project: "[[QR Platform]]"
id: RB-002
status: draft
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-002 Restore From Backup

| | |
| --- | --- |
| **Severity** | SEV-1 |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
Database corrupted or lost, accidental destructive change, or the VPS is gone.

## Diagnose
1. Decide the restore point: latest nightly dump, or the one before the bad change (check the incident timeline).
2. If the VPS is gone, provision a new Ubuntu 24.04 server and apply the infra repository's provisioning script; create the `qrp-edge` network; restore `.env` files from the encrypted configuration backup.

## Mitigate
1. Stop writers: `docker compose -p qrp-backend stop api worker` (keep `redirect` running if it still serves from cache).
2. Download and decrypt: `rclone copy remote:qrp-backups/pg/<date>.dump.age .` then `age -d -i key.txt <file> > restore.dump`.
3. Restore into a fresh database: `pg_restore --clean --if-exists -d qrplatform restore.dump` (inside the postgres container).
4. Restore files: `rclone sync remote:qrp-backups/files /var/lib/docker/volumes/qrp-backend_files/_data` (decrypt per the backup script).
5. Start `api` and `worker`; flush Redis (`FLUSHALL`) so routes rebuild from PostgreSQL.
6. Re-point DNS in Cloudflare if the server's IP changed.

## Verify and close
Canary 302; sign in and open a known code; row counts match the dump's; run the deletion-verification job. Record RPO and RTO achieved in the postmortem and in the restore-drill log.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
