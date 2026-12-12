![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-learn.svg)

# 🐳 Why Podman and Quadlet (and not Docker Compose)

> [!NOTE]
> **Verified on my server (re-checked 8 December 2026):** Podman 5.7.0 and systemd 259 on Ubuntu 26.04.1 LTS; no Docker
> is installed; 13 containers run rootless; every unit in the repo passes Podman's Quadlet dry run. **Not measured:** speed,
> memory or power. This page is about design fit, not benchmarks. Comparisons with Docker and Compose
> are from their documented behaviour, not from running Docker here.

## ⚡ The short version

- **Podman** runs the same container images as Docker, but with no always-on root daemon, and as a
  normal user by default.
- **Quadlet** describes each container as a systemd unit. The server's own service manager then starts,
  orders, restarts, logs and health-gates the containers, the same way it does for everything else.
- **Compose** is the better tool for quick, portable, one-file setups. A home server that must come
  back by itself after a power cut is where systemd-managed units earn their keep.

## 🧰 The four tools in one line each

| Tool | What it is |
| --- | --- |
| **Docker** | The best-known container engine. By default a root-owned daemon (`dockerd`) runs all containers. |
| **Docker Compose** | One YAML file that describes a set of containers, started with `docker compose up`. |
| **Podman** | A container engine with a Docker-compatible command line, no central daemon, and rootless by default. |
| **Quadlet** | Part of Podman. You write a small `.container` file; systemd turns it into a service. |

## 🐳 Podman vs Docker

| | Docker (default install) | Podman |
| --- | --- | --- |
| **Daemon** | One long-running root daemon that every container depends on | None. Each container is an ordinary process, supervised by systemd |
| **Privileges** | Containers run through a root daemon. Being in the `docker` group is effectively root on the host. Docker also has a rootless mode, which is not the default | Rootless by default: containers run as your own user |
| **Images** | OCI images from Docker Hub, ghcr.io and others | **The same images.** This project pulls from `quay.io` and `ghcr.io` (each project's own registry) and uses `docker.io` only for the few images published nowhere else (Grafana, Loki, Alloy, Nextcloud, PostgreSQL). It is a community-run, open-source project and avoids depending on Docker Hub where it can |
| **Commands** | `docker run`, `docker ps`... | `podman run`, `podman ps`... almost identical |
| **systemd** | Works, but the daemon sits between systemd and your container | First-class: containers are units |
| **Ecosystem** | Larger. Most tutorials assume Docker | Smaller, but growing, and compatible with most Docker instructions |

**What this buys a home server:** a bug in one container does not hand an attacker a root daemon, and
there is no single daemon whose restart stops every container. (Docker stops them by default when its
daemon stops, though it has a `live-restore` option to change that.)

## ⚖️ Quadlet vs Compose

| | Docker Compose | Quadlet |
| --- | --- | --- |
| **Shape** | One YAML file for the whole stack | One small file per container, plus `.network` files |
| **Start at boot** | Needs the Docker daemon to start, then a `restart:` policy | systemd starts each unit itself. Rootless units also need [linger](Base-Setup) |
| **Ordering** | `depends_on` (optionally waiting for a healthcheck) | `Requires=` and `After=`, using systemd's dependency engine |
| **Restart on failure** | `restart: always` (daemon does it) | `Restart=always` (systemd does it) |
| **Logs** | `docker compose logs` | `journalctl --user -u <name>`: the same journal as the rest of the OS |
| **Health** | `healthcheck:` | `HealthCmd=`, and `Notify=healthy` makes systemd wait until it is healthy |
| **Auto-update** | Not built in (people add a tool such as Watchtower) | `AutoUpdate=registry` with `podman auto-update`, and it **rolls back** if the new image is not healthy |
| **Check before use** | `docker compose config` | A read-only generator dry run (see [Podman and Quadlet](Podman-and-Quadlet)) |
| **In git** | One big file; diffs mix services | One file per service; each change is a small, readable diff |
| **Portability** | Runs on Linux, Mac and Windows | **Linux with systemd only** |
| **Examples online** | Nearly every self-hosted app ships a compose file | Few. You translate it |

## 🎯 Why it fits this project

These are things this repo does that depend on Quadlet.

> Healthchecks and the "wait until healthy" restart have **run on a clean test VM and on my own server** ([report](Clean-Install-Test-Report),
> [deploy log](Real-Server-Deploy-Log)). The weekly auto-update and its rollback have **not been exercised anywhere**: the label is in the
> unit and `podman auto-update --dry-run` sees it, but the timer is not enabled.

1. **It comes back by itself.** After a power cut, systemd starts each unit in order, with long
   `TimeoutStartSec` values for first image pulls. No daemon has to come up first.
2. **Jellyfin updates safely.** `AutoUpdate=registry` plus `Notify=healthy` means a bad image rolls back
   instead of leaving the media server dead.
3. **Health decides readiness.** Every unit has a `HealthCmd`, and each one was tested with
   `podman exec` before it went in.
4. **Immich and Nextcloud are ordered correctly.** The app `Requires=` its database and cache, so it
   never starts first.
5. **Changes are reviewed in git.** Sixteen small files (13 containers and 3 networks), `scripts/drift.sh` to detect hand edits, and a
   dry run that catches mistakes before anything restarts.
6. **Less privilege.** Rootless containers, no Docker socket to protect. **One exception:** the SMART
   exporter is a root-level Quadlet unit, because reading disk health needs raw device access.

## 👯 The same service in both worlds

Immich's database, as a Compose service (my translation, not tested) and as the Quadlet unit in this repo:

```yaml
# docker-compose.yml
services:
  immich-database:
    image: ghcr.io/immich-app/postgres:14-vectorchord0.4.3-pgvectors0.2.0@sha256:<digest>
    container_name: immich-database
    networks: [immich]
    env_file: ./appdata/immich/postgres.env
    volumes:
      - ./appdata/immich/postgres:/var/lib/postgresql/data
    shm_size: 128mb
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -q"]
    restart: always
```

```ini
# quadlet/immich-database.container
[Unit]
Description=Immich PostgreSQL Database
After=network-online.target
Wants=network-online.target

[Container]
Image=ghcr.io/immich-app/postgres:14-vectorchord0.4.3-pgvectors0.2.0@sha256:<digest>
ContainerName=immich-database
Network=immich.network
EnvironmentFile=%h/homeserver/appdata/immich/postgres.env
Volume=%h/homeserver/appdata/immich/postgres:/var/lib/postgresql/data:Z
ShmSize=128m
HealthCmd=pg_isready -q

[Service]
Restart=always
TimeoutStartSec=300

[Install]
WantedBy=default.target
```

## 📋 Compose to Quadlet cheat sheet

| Compose | Quadlet |
| --- | --- |
| `image` | `Image=` |
| `container_name` | `ContainerName=` |
| `ports: "8081:80"` | `PublishPort=8081:80` |
| `volumes` | `Volume=` (add `:Z` to relabel for SELinux) |
| `env_file` / `environment` | `EnvironmentFile=` / `Environment=` |
| `networks` | `Network=name.network`, plus a `name.network` file |
| `network_mode: host` | `Network=host` |
| `devices` | `AddDevice=` |
| `group_add` | `GroupAdd=` |
| `cap_add` | `AddCapability=` |
| `shm_size` | `ShmSize=` |
| `command` | `Exec=` |
| `healthcheck.test`, `interval`, `timeout`, `retries`, `start_period` | `HealthCmd=`, `HealthInterval=`, `HealthTimeout=`, `HealthRetries=`, `HealthStartPeriod=` |
| `depends_on` | `Requires=` and `After=` in `[Unit]` |
| `restart: always` | `Restart=always` in `[Service]` |
| `read_only: true` | `ReadOnly=true` |
| (none) | `AutoUpdate=registry`, `Notify=healthy` |

## 💸 The costs, honestly

I also tested one thing this page implies. `podman stop` on a Quadlet-managed container does **not** keep
it stopped: systemd restarted `node-exporter` about a second later. See [Docker to Podman Commands](Docker-to-Podman-Commands).

- **Linux only.** Quadlet needs systemd. If you develop on a Mac or Windows PC, Compose runs there and Quadlet does not.
- **You translate every app.** Immich and Nextcloud document Compose as their main route. I rewrote
  each by hand and have not run a fresh install from the repo.
- **`Requires=` propagates stops and restarts.** Restarting `immich-database` also restarts
  `immich-server`, and stopping `node-exporter` would stop Prometheus, because Prometheus requires it
  (I checked that `systemctl show` lists `prometheus.service` under `RequiredBy`). That is what you want
  for a dependency, but it surprises people.
- **Networks must be written down.** I originally created the `immich` and `nextcloud` networks by hand,
  and they appeared in no file. Now `immich.network` and `nextcloud.network` hold them.
- **Healthcheck commands must exist inside the image.** Not every image has `curl` or `wget`. Test with `podman exec`.
- **Rootless has edges.** Ports below 1024 need a system setting, and you use `systemctl --user`,
  never `sudo systemctl`, for these units.
- **Rootless services need linger.** See [Base Setup](Base-Setup), or nothing starts after a reboot.
- **`podman inspect` says the restart policy is `no`.** It is expected: systemd restarts the unit.
- **Smaller community.** Fewer blog posts and answers. Podman's own documentation is good.

## 🤝 When Compose is the better choice

- You run Docker Desktop on a Mac or Windows PC.
- You want to follow an app's official Compose file today, with no translating.
- Your team already knows Docker and has no use for systemd.
- You want a throwaway stack: `up`, test, `down`.

You can also start with Compose on Podman: `podman-compose` was in my package list (installed, not used for
this project), and Podman has a `podman compose` command. Move to Quadlet when you want boot-time
ordering, health-gated updates and per-service units.

## 🧭 Choosing, in four questions

1. Is the machine Linux with systemd? **No: use Compose.**
2. Must it recover unattended after a power cut? **Yes: Quadlet.**
3. Do you want safe automatic image updates with rollback? **Yes: Quadlet.**
4. Do you need it on a Mac or Windows PC too? **Yes: Compose, and perhaps Quadlet on the server only.**

Next: [Podman and Quadlet](Podman-and-Quadlet) for the day-to-day commands, or [Docker to Podman Commands](Docker-to-Podman-Commands) if you know Docker.
