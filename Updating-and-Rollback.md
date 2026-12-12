![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-operate.svg)

# 🔄 Updating and Rollback

> [!NOTE]
> **Status (re-checked 8 December 2026):** the policy below is in the repo and **applied to my server** (3 December): exact pins, healthchecks, `RestartSec`. Jellyfin's weekly
> auto-update is **configured but not enabled**: the timer is off. `podman auto-update --dry-run` does recognise Jellyfin (policy `registry`, no newer
> `12.4` image), but no real update or rollback has run anywhere.

## 🤖 What updates itself

| What | How |
| --- | --- |
| Ubuntu security updates | `unattended-upgrades` (verified enabled) |
| Jellyfin | Weekly (Sunday, about 04:00) on the `12.4` tag. It is meant to count as updated only once healthy, otherwise roll back. **Configured but never run:** the timer and the rollback are untested. |

## ✋ What you update on purpose

| Image | Why not automatic |
| --- | --- |
| Immich server and machine learning | Migrates its database. Pinned to `v3.4.2`. |
| Nextcloud | Migrates its database, one major version at a time. Pinned to `35.0.3-apache`. |
| Databases, Valkey, Grafana, Prometheus, node-exporter | Stateful, or no floating tag to follow. |

## 🪜 How to update one

1. Read the release notes.
2. Make sure a backup exists that you could restore. If not, stop.
3. Check the new tag exists (quay.io, ghcr.io, or Docker Hub).
4. Change the tag in `quadlet/<service>.container`, then run the dry run in
   [Podman and Quadlet](Podman-and-Quadlet).
5. Commit, deploy (`scripts/deploy.sh`, then `--apply`), and watch `podman ps` until it is healthy.

## 🚀 What `scripts/deploy.sh --apply` does

![The steps deploy.sh takes, in order](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/deploy-flow.svg)


Run on your own computer with `export HOMESERVER=<user>@<server-ip>`. In order: it checks that every env file exists on the
server, **backs up the current units** to `~/.config/containers/systemd.bak-<time>`, copies the changed ones (never touching
`*.d` override folders), **pulls the images first** (so a registry outage can't stop a service coming back), reloads systemd,
and restarts the changed units **in one command** (so a database and the app that needs it restart once, in order).
It stops at the first failure. Without `--apply` it only shows what would change.

On the test VM, deploying all 11 units took about 32 seconds. Measured outages are in the
[Clean-Install Test Report](Clean-Install-Test-Report).

## 🔍 Has the server drifted from git?

`scripts/drift.sh` is read-only and answers that in six groups:

| # | Checks | Fails when |
| :-: | --- | --- |
| 1 | Container units against `quadlet/` | A unit was edited on the server (shown as a diff, secrets masked) |
| 2 | Files copied by hand: Prometheus, Loki and Alloy config, the GPU script and timers, the auto-update schedule | One differs or is missing (the GPU files are optional on a machine with no GPU) |
| 3 | Running state | A container is not running, runs a different image than its unit pins, or **started before its unit file changed** (a restart is pending) |
| 4 | Secret files | One is missing, not mode 600, or still contains `CHANGE_ME`. Their contents are never read |
| 5 | The root-level SMART exporter unit | It differs from the repo copy, with the disk name filled in |
| 6 | Grafana | A dashboard was edited in the browser or is missing, or a data source points elsewhere |

It exits 1 on any drift. Not checked, on purpose: data (Grafana's database, Prometheus and Loki storage, media, photos). **Not covered either:** the Kodi TV box's files, which live at root level (`/etc/systemd/system/kodi-appliance.service`, `/usr/local/lib/kodi-appliance/`); update those by `git pull` and `scripts/setup-kodi.sh`, which is safe to re-run.

> [!NOTE]
> **Tested by planting problems on a test VM, one per group**: an edited unit, an edited config, a stopped container, two pending restarts, a loosened env-file mode
> and a hand-edited dashboard. Each was caught, the two fake secrets I planted were masked and never appeared in the output, and the exit code was 1. The real server reported clean on 4 December (not re-run since).
> One false alarm in my first version: Podman drops the tag from an image name that is pinned by tag **and** digest, so two healthy containers looked wrong. The check now compares the normalised form.

## 🆕 Updating Dominara itself

Run the one-line installer again (see the [README](https://github.com/stingrayzboy/dominara#-install-in-one-line)). It asks GitHub for the **latest release**, checks the download, moves the earlier release in `~/homeserver-config` aside (your settings and data live elsewhere and are never touched) and starts the guided setup, which shows what is already installed. To stay on a specific release: `install.sh --version v2.2`. Automatic container updates are **off** unless you choose them in the setup (the "keep Jellyfin up to date" question).

Images come from each project's own registry first (quay.io, then ghcr.io), Docker Hub only when there is no other.

## 📺 Updating the Kodi TV box

Update Dominara (below), then `dominara add settop` again (or `scripts/setup-kodi.sh`). It is safe to repeat: it reinstalls the small scripts and the service, never overwrites Kodi's own settings, and never touches Jellyfin. Kodi itself comes from Ubuntu's packages, so `sudo apt update && sudo apt upgrade` updates it (the automatic security updates cover only security fixes). To undo everything: `scripts/setup-kodi.sh --undo`.

## ⏪ Rolling back

- A bad deploy, fastest: put the backed-up units back and restart them. On the test VM this took 33 seconds:
  `rsync -a --delete --exclude='*.d' ~/.config/containers/systemd.bak-<time>/ ~/.config/containers/systemd/`, then
  `systemctl --user daemon-reload` and `systemctl --user restart <the units>`.
- A bad tag: `git revert <commit>`, then redeploy.
- A bad Jellyfin auto-update: check `journalctl --user -u podman-auto-update.service -n 50`.
- A database that already migrated forward (Immich, Nextcloud) cannot go back. Restore a backup.

See [Backups](Backups).
