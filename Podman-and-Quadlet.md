# Podman and Quadlet

> **Verified:** all 11 containers run this way on my server, and the repo's units pass Podman's own
> Quadlet dry run. **Not yet applied to the live server:** the repo's healthchecks, pinned versions
> and weekly Jellyfin auto-update.

> Why this project uses Podman and Quadlet instead of Docker Compose: [Why Podman and Quadlet](Why-Podman-and-Quadlet).

## The idea

Each service is one small text file in `quadlet/`. Podman's **Quadlet** turns it into a systemd
service. You get restart on failure, start at boot, logs in the journal, and dependency ordering,
without writing a systemd unit by hand.

**Rootless** means the containers run as your normal user, not root, so a compromised container has
far less power. The cost: you use `systemctl --user` instead of `systemctl`, and you need
[linger](Base-Setup).

## Anatomy of a unit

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

## Where files go

| What | Where |
| --- | --- |
| Unit files | `~/.config/containers/systemd/` |
| Networks | `immich.network`, `nextcloud.network` in the same folder |
| Secrets | `~/homeserver/appdata/**/*.env`, mode 600 |

## Everyday commands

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

## Validate before you install (read-only)

```bash
D=$(mktemp -d); cp quadlet/* "$D"/
QUADLET_UNIT_DIRS="$D" /usr/lib/systemd/system-generators/podman-system-generator -dryrun -user 2>&1 \
  | grep -a -i -E 'warn|error|invalid|unsupported' || echo "no problems found"
rm -rf "$D"
```

Nothing is installed or restarted. Use `grep -a` because the output contains bytes grep treats as binary.

## Healthchecks

Every unit in the repo has a `HealthCmd`, and I ran each command with `podman exec` against the
running containers first. Test yours the same way, because not every image has `curl` or `wget`.

Next: pick a service: [Jellyfin](Jellyfin), [Immich](Immich), [Nextcloud](Nextcloud).
