# Backups

> **Status: not implemented.** Everything lives on one SSD. If it fails, the photos, files and
> databases are gone. This page is a plan, and nothing here has been run on my server.

## What is irreplaceable

| What | Where | Back up? |
| --- | --- | --- |
| Photos | `~/homeserver/data/photos` | **Yes** |
| Nextcloud files | `~/homeserver/data/nextcloud` | **Yes** |
| Databases | `~/homeserver/appdata/{immich,nextcloud}/postgres` | **Yes**, as dumps |
| Secrets | `~/homeserver/appdata/**/*.env` | **Yes**, in a password manager |
| Home videos | `~/homeserver/media/homevideos` | **Yes** |
| Movies, TV, music | `~/homeserver/media` | Only if you can't re-get them |
| Grafana | `~/homelab/monitoring/grafana` | Nice to have |

## The 3-2-1 rule

Three copies of your data, on two kinds of storage, with one copy offsite.

1. The live copy on the server.
2. A nightly copy to an **external USB drive**.
3. A copy **offsite**: Backblaze B2, or another machine on your Tailscale network.

## A plan, using restic (untested here)

```bash
restic init --repo /mnt/backup/restic            # once
restic backup --repo /mnt/backup/restic ~/homeserver/data ~/homeserver/appdata
restic forget --repo /mnt/backup/restic --keep-daily 7 --keep-weekly 4 --keep-monthly 12 --prune
restic restore latest --repo /mnt/backup/restic --target /tmp/restore-test
```

Databases: copying a running Postgres folder can produce a broken backup. Use Immich's own dumps
(in `data/photos/backups`) and add a `pg_dump` of the Nextcloud database before the file copy.
Run it nightly from a systemd timer, and alert if the last success is more than a day old.

## Restore drills

A backup you have never restored is a guess.

- [ ] Restore one photo folder to a temporary place and open a file.
- [ ] Restore the Immich database dump into a test container.
- [ ] Note how long it took: ______

See the [Roadmap](Roadmap).
