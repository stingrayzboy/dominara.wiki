![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-build.svg)

# 📦 Podman and Quadlet

> [!TIP]
> **The whole idea:** each service is one small text file. Edit it, run `systemctl --user daemon-reload`, restart the unit. That is all of the day-to-day work.


> [!NOTE]
> **Verified (8 December 2026):** all 13 containers run this way on my server, 17 images (8.9 GB), no named volumes, Podman 5.7.0 and systemd 259, with the repo's healthchecks, exact version pins and `RestartSec`
> (applied 3 December: see the [deploy log](Real-Server-Deploy-Log)), and the units pass Podman's own Quadlet dry run.
> **Configured but not enabled:** Jellyfin's weekly auto-update. The timer is off, and no update or rollback has ever run.

> Why this project uses Podman and Quadlet instead of Docker Compose: [Why Podman and Quadlet](Why-Podman-and-Quadlet).

## 💡 The idea

Each service is one small text file in `quadlet/`. Podman's **Quadlet** turns it into a systemd
service. You get restart on failure, start at boot, logs in the journal, and dependency ordering,
without writing a systemd unit by hand.

**Rootless** means the containers run as your normal user, not root, so a compromised container has
far less power. The cost: you use `systemctl --user` instead of `systemctl`, and you need
[linger](Base-Setup).

## 🧬 Anatomy of a unit

```ini
[Unit]
Description=Jellyfin Media Server
After=network-online.target

[Container]
Image=docker.io/jellyfin/jellyfin:12.4      # a pinned tag, never :latest for stateful apps
ContainerName=jellyfin
Volume=%h/homeserver/media:/media:Z         # %h is your home directory
EnvironmentFile=%h/homeserver/appdata/...   # secrets live here, never in git
HealthCmd=curl -fsS -o /dev/null http://localhost:8096/health
AutoUpdate=registry                         # only for units you trust to update themselves

[Service]
Restart=always
TimeoutStartSec=900

[Install]
WantedBy=default.target
```

## 🗂️ Where files go

| What | Where |
| --- | --- |
| Unit files | `~/.config/containers/systemd/` |
| Networks | `immich.network`, `nextcloud.network` in the same folder |
| Secrets | `~/homeserver/appdata/**/*.env`, mode 600 |

## 🔐 Secrets: asked for, or generated and shown once

The units read passwords from private env files that never go in git. `scripts/setup-secrets.sh` creates them on the server:

| You do | It does |
| --- | --- |
| Type your own password (12+ characters, confirmed, never shown) | Saves it |
| Just press **Enter** | Generates a strong random password and **shows it to you once**: copy it into a password manager |
| Run it with no terminal (an AI agent, a script) | Generates quietly and does **not** print the passwords; it tells you where to read them. `--print` overrides |

Safety rules built in: it **never overwrites** an existing env file (a database password is fixed when the database is first created, so changing it afterwards
locks the service out), it **refuses a half-finished set** instead of guessing, it keeps each pair of matching passwords identical, files are mode 600, and the
passwords are typed or generated on the server itself, never in a command line. `scripts/deploy.sh --apply` offers the same flow automatically when the files are missing.

> [!NOTE]
> **Tested** with a real terminal on a test VM: too-short and unsafe passwords rejected, a mismatched confirmation retried, a typed password never echoed,
> three generated passwords shown once each and matching the files, a re-run changing nothing, and a half-finished set refused. Also tested through a real
> `deploy.sh --apply` both with a terminal and without one. My first interactive run found a bug (address detection exited silently on a machine without `hostname -I`), now fixed.

## ⌨️ Everyday commands

Coming from Docker? See [Docker to Podman Commands](Docker-to-Podman-Commands).

| Task | Command |
| --- | --- |
| Reload after editing a unit | `systemctl --user daemon-reload` |
| Start or restart | `systemctl --user start jellyfin` / `restart jellyfin` |
| What is running, and healthy? | `podman ps` |
| A service's logs | `journalctl --user -u immich-server -n 100` |
| A container's logs | `podman logs --tail 100 immich-server` |
| Health status | `podman inspect jellyfin --format '{{.State.Health.Status}}'` |

`podman inspect` shows a restart policy of `no` for Quadlet containers. That is expected: systemd
does the restarting.

## ✅ Validate before you install (read-only)

```bash
D=$(mktemp -d); cp quadlet/* "$D"/
QUADLET_UNIT_DIRS="$D" /usr/lib/systemd/system-generators/podman-system-generator -dryrun -user 2>&1 \
  | grep -a -i -E 'warn|error|invalid|unsupported' || echo "no problems found"
rm -rf "$D"
```

Nothing is installed or restarted. Use `grep -a` because the output contains bytes grep treats as binary.

## 🩺 Healthchecks

Every unit has a `HealthCmd`. **`podman exec` is not enough to test one.** `exec` skips the shell step Quadlet adds, so a
command with nested quotes passes under `exec` and then fails as a real healthcheck (`Unterminated quoted string`). That
happened to the machine-learning container. Prefer commands with no quoting (the Immich ML image ships its own checker,
`python3 /usr/src/healthcheck.py`), and after deploying check `podman inspect <name> --format '{{.State.Health.Status}}'`.

## 🔁 Restarts: always set `RestartSec`




With `Restart=always` and no delay, a container that crashes at start is retried instantly, hits systemd's start limit
within seconds, and the unit **stays dead** (`Start request repeated too quickly`). Every unit here has `RestartSec=5`.
Tested: with Prometheus deliberately broken it retried about every 5 seconds for over a minute, and when I repaired it, it
recovered by itself in 5 seconds.

## 🔗 Who restarts with whom

Units that `Require` each other restart together. Measured, not guessed:

![Which units restart together because of Requires](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/requires-chains.svg)

## 🧩 Machine-specific settings: drop-ins

Put things that differ per machine in a drop-in folder next to the unit, `~/.config/containers/systemd/jellyfin.container.d/`: `10-local.conf` for
Jellyfin's public address, and at most one `20-gpu.conf` for your graphics (see [Hardware Acceleration](Hardware-Acceleration)).
`scripts/deploy.sh` never touches `*.d` folders.
**Drop-ins add to list settings** (`AddDevice`, `GroupAdd`, `Volume`), they don't replace them, so never repeat a line from
the base unit. A repeated `GroupAdd=keep-groups` makes Podman refuse to start the container.

Next: pick a service: [Jellyfin](Jellyfin), [Immich](Immich), [Nextcloud](Nextcloud).
