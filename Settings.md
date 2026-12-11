![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-operate.svg)

# ⚙️ Settings

> [!NOTE]
> **Status:** this page describes the settings system from [`docs/PLATFORM_PLAN.md`](https://github.com/stingrayzboy/homeserver/blob/main/docs/PLATFORM_PLAN.md). It is only true once the phase 1 to 3 pull requests are merged, so it was written first and published after.

Every number the scripts use (where the backup drive is, how many snapshots to keep, the free space the install needs, a memory limit, a web port, when the backup runs) is a **setting** with a default equal to what the scripts always did. You change nothing unless you want to.

```bash
scripts/config.sh show      # every setting, its value, and where the value came from
scripts/config.sh check     # find a typo or a wrong value: names the file and the line
```

## How to change one

Put one line in a file named after the group, in either place:

| Where | Used for |
| --- | --- |
| `~/.config/homeserver/<group>.conf` | this machine (survives re-cloning the repo) |
| `config/local/<group>.conf` | this checkout only (git ignores it) |

A value set in the environment (`RETAIN_DAILY=14 backup/backup.sh`) beats both. Later wins: defaults, the machine file, the checkout file, the environment. A file is **read, never run**: a line that is not `KEY=value` is an error that names the file and line, and a mistake stops the script before it changes anything. **Passwords never go in these files**: names that look like secrets are refused.

Then run `scripts/bootstrap.sh`. It writes small generated **drop-in** files next to the units and timers (only when a setting differs from git), and prints the one restart line that applies them. **It never restarts or stops anything itself.**

## The groups

| File | What it holds | Examples |
| --- | --- | --- |
| `host.conf` | who this machine is | `HOST_ADDRESS`, `HOST_HOSTNAME` (checked, never changed), `HOST_GPU=auto\|none\|intel\|amd`, `HOMESERVER` (for `deploy.sh` and `drift.sh`) |
| `storage.conf` | where things are, how much room | `BACKUP_MOUNT`, `PREFLIGHT_MIN_FREE_GB` (the install refuses with less than 20 GB free) |
| `backup.conf` | the backup policy | `RETAIN_DAILY/WEEKLY/MONTHLY` (7/4/12), `BACKUP_SCHEDULE`, `VERIFY_SCHEDULE`, the heat guard |
| `services.conf` | what runs, with what limits | `SERVICES_ENABLED`, `SERVICES_OPTIONAL`, `UPDATE_UNITS`, `UPDATE_SCHEDULE`, `SVC_<UNIT>_MEMORY_MAX` and `SVC_<UNIT>_CPUS` for each container |
| `network.conf` | ports and who can reach them | `PORT_JELLYFIN`, `PORT_IMMICH`, `PORT_NEXTCLOUD`, `PORT_GRAFANA`; `EXPOSE_<SERVICE>=lan\|localhost\|tailscale` |
| `monitoring.conf` | how long metrics and logs are kept | `PROM_RETENTION`, `LOKI_RETENTION`, `SCRAPE_INTERVAL` |

The full list, with each default and its type, is in `config/*.example.conf` in the repo.

## Things worth knowing

- **A limit or a port needs a restart** (a running container keeps what it started with). Bootstrap prints the exact line.
- **A web port is more than one line**, and every place that used the number follows it: `check.sh`, the address Jellyfin announces, `drift.sh`, the Kodi box's Jellyfin address. Apps that used the old port (the Immich phone app, Nextcloud clients, the Jellyfin add-on inside Kodi) need the new one typed once. The monitoring stack's own ports (Prometheus 9090, Loki 3100, Alloy 12345) are fixed.
- **`SERVICES_ENABLED` only decides what bootstrap starts.** A running service you take out of the list is left running, with a note and the command to stop it yourself.
- **`EXPOSE_*=tailscale` binds a port to the machine's Tailscale address only.** If there is none, bootstrap stops before changing anything. Loki and Alloy have no login: leave them on `localhost`.
- **`drift.sh` checks the server's drop-ins against the server's own settings**, so the settings live on the machine that runs `bootstrap.sh`.

Design, the reasons for each choice and what was measured: [`docs/PLATFORM_PLAN.md`](https://github.com/stingrayzboy/homeserver/blob/main/docs/PLATFORM_PLAN.md).
