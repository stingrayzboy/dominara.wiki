# Updating and Rollback

> **Status:** the policy below is in the repo. The pinned versions, healthchecks and weekly Jellyfin
> update are **not yet applied** to my live server.

## What updates itself

| What | How |
| --- | --- |
| Ubuntu security updates | `unattended-upgrades` (verified enabled) |
| Jellyfin | Weekly (Sunday, about 04:00) on the `12.4` tag. It only counts as updated once healthy, otherwise it rolls back. |

## What you update on purpose

| Image | Why not automatic |
| --- | --- |
| Immich server and machine learning | Migrates its database. Pinned to `v3.4.2`. |
| Nextcloud | Migrates its database, one major version at a time. Pinned to `35.0.3-apache`. |
| Databases, Valkey, Grafana, Prometheus, node-exporter | Stateful, or no floating tag to follow. |

## How to update one

1. Read the release notes.
2. Make sure a backup exists that you could restore. If not, stop.
3. Check the new tag exists (Docker Hub or ghcr.io).
4. Change the tag in `quadlet/<service>.container`, then run the dry run in
   [Podman and Quadlet](Podman-and-Quadlet).
5. Commit, deploy (`scripts/deploy.sh`, then `--apply`), and watch `podman ps` until it is healthy.

## Rolling back

- A bad tag: `git revert <commit>`, then redeploy.
- A bad Jellyfin auto-update: check `journalctl --user -u podman-auto-update.service -n 50`.
- A database that already migrated forward (Immich, Nextcloud) cannot go back. Restore a backup.

See [Backups](Backups).
