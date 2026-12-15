![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-operate.svg)

# ⚙️ Settings

> [!NOTE]
> **Status (15 December 2026):** this page describes the settings system in [`docs/PLATFORM_PLAN.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/PLATFORM_PLAN.md). The settings system is merged and running on the owner's server.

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

Then run `dominara apply`. It writes small generated **drop-in** files next to the units and timers (only when a setting differs from git), and prints the one restart line that applies them. **It never restarts or stops anything itself.**

## The groups

| File | What it holds | Examples |
| --- | --- | --- |
| `host.conf` | who this machine is | `HOST_ADDRESS`, `HOST_HOSTNAME` (checked, never changed), `HOST_GPU=auto\|none\|intel\|amd`, `HOMESERVER` (for `deploy.sh` and `drift.sh`) |
| `storage.conf` | where things are, how much room | `BACKUP_MOUNT`, `PREFLIGHT_MIN_FREE_GB` (the install refuses with less than 20 GB free) |
| `backup.conf` | the backup policy | `RETAIN_DAILY/WEEKLY/MONTHLY` (7/4/12), `BACKUP_SCHEDULE`, `VERIFY_SCHEDULE`, the heat guard |
| `services.conf` | what runs, with what limits | `SERVICES_ENABLED`, `SERVICES_OPTIONAL`, `UPDATE_UNITS`, `UPDATE_SCHEDULE`, `SVC_<UNIT>_MEMORY_MAX` and `SVC_<UNIT>_CPUS` for each container, `AI_SERVER_URL` |
| `network.conf` | ports and who can reach them | `PORT_JELLYFIN`, `PORT_IMMICH`, `PORT_NEXTCLOUD`, `PORT_GRAFANA`, `PORT_AI_CLIENT`; `EXPOSE_<SERVICE>=lan\|localhost\|tailscale`, including `EXPOSE_AI_SERVER` and `EXPOSE_AI_CLIENT` |
| `monitoring.conf` | how long metrics and logs are kept | `PROM_RETENTION`, `LOKI_RETENTION`, `SCRAPE_INTERVAL` |

The full list, with each default and its type, is in `config/*.example.conf` in the repo.

## Things worth knowing

- **A limit or a port needs a restart** (a running container keeps what it started with). Bootstrap prints the exact line.
- **A web port is more than one line**, and every place that used the number follows it: `check.sh`, the address Jellyfin announces, `drift.sh`, the Kodi box's Jellyfin address. Apps that used the old port (the Immich phone app, Nextcloud clients, the Jellyfin add-on inside Kodi) need the new one typed once. The monitoring stack's own ports (Prometheus 9090, Loki 3100, Alloy 12345) are fixed.
- **`SERVICES_ENABLED` only decides what bootstrap starts.** A running service you take out of the list is left running, with a note and the command to stop it yourself. To take a service **off the server** properly, use `scripts/module.sh remove` (next section).
- **`EXPOSE_*=tailscale` binds a port to the machine's Tailscale address only.** If there is none, bootstrap stops before changing anything. Loki and Alloy have no login: leave them on `localhost`.
- **`drift.sh` checks the server's drop-ins against the server's own settings**, so the settings live on the machine that runs `bootstrap.sh`.

## Modules: choosing, adding and removing

The server is built from **modules**: media (Jellyfin), photos (Immich), files (Nextcloud), monitoring, AI server and AI chat interface, and the extras (TV box, shared folders, web console, remote access, backups).

```bash
scripts/module.sh list                    # what each module is and needs
scripts/module.sh select media files      # install only these next
scripts/module.sh install photos          # add a module (keeps what is installed)
scripts/module.sh status                  # installed and running, per module
scripts/module.sh remove photos --dry-run # the plan, nothing changed
scripts/module.sh remove photos --yes     # remove it, KEEP its data (the default)
scripts/module.sh remove photos --delete-data --confirm-delete photos --yes   # also DELETE its data
```

- **Removal always shows the plan first.** It stops the containers, removes the unit files and generated drop-ins, the images (and older layers) no other module uses, the module's network, and takes the module out of what bootstrap installs so it does not come back.
- **Your data is kept unless you ask.** Deleting needs the module's name typed (or `--confirm-delete`); `--copy-to DIR` makes a checked copy first. Links and mounted drives are never followed.
- **A module another installed module needs is refused** (for example, nothing that Photos needs can be removed while Photos stays). `--all` removes dependents first.
- **Interrupted? Run the same command again.** It finishes the job.
- Every module can be removed, container or system; removal keeps your data unless you ask to delete it.

Design, the reasons for each choice and what was measured: [`docs/PLATFORM_PLAN.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/PLATFORM_PLAN.md).
