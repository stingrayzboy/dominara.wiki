![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-learn.svg)

# 🔁 Docker to Podman Commands

If you know Docker, you already know most of Podman. This page maps the commands you use every day,
then covers the places where Podman behaves differently, which is where people get stuck.

> [!NOTE]
> **What I verified (3 December 2026, Podman 5.7.0, systemd 259, Ubuntu 26.04.1 LTS):** on my server I
> ran `podman ps`, `inspect`, `exec`, `logs`, `stats --no-stream`, `port`, `healthcheck run`,
> `system df`, `unshare`, `auto-update --dry-run` and `network inspect`, and tested `podman stop` on a
> Quadlet-managed container. The remaining commands are standard Podman commands from its documentation
> that I have **not** run here. Where a behaviour is my understanding and not something I tested, the
> page says so.

## 🧠 Muscle memory: three options

1. **Just type `podman`.** It accepts nearly the same options as `docker`.
2. **`alias docker=podman`** in your shell. Fine for typing; scripts that call `docker` ignore it.
3. **The `podman-docker` package** installs a real `docker` command that runs Podman. I have not installed it.

## ⌨️ The everyday commands

| Task | Docker | Podman | Note |
| --- | --- | --- | --- |
| Run a container | `docker run -d --name web -p 8080:80 nginx` | `podman run -d --name web -p 8080:80 docker.io/library/nginx` | Use the full image name (see below) |
| List running | `docker ps` | `podman ps` | Shows **your user's** containers only |
| List all | `docker ps -a` | `podman ps -a` | |
| Nice listing | `docker ps --format '{{.Names}}\t{{.Status}}'` | `podman ps --format '{{.Names}}\t{{.Status}}'` | Same Go templates |
| Logs | `docker logs -f --tail 100 web` | `podman logs -f --tail 100 web` | Quadlet units also log to the journal |
| Shell inside | `docker exec -it web sh` | `podman exec -it web sh` | |
| Stop, start, restart | `docker stop web` | `podman stop web` | For Quadlet units use `systemctl --user` |
| Kill | `docker kill web` | `podman kill web` | |
| Remove | `docker rm -f web` | `podman rm -f web` | |
| Inspect | `docker inspect web` | `podman inspect web` | |
| Health status | `docker inspect -f '{{.State.Health.Status}}' web` | `podman inspect --format '{{.State.Health.Status}}' web` | |
| Run the health check now | n/a | `podman healthcheck run web` | |
| Resource use | `docker stats` | `podman stats --no-stream` | |
| Processes | `docker top web` | `podman top web` | |
| Copy files | `docker cp web:/f .` | `podman cp web:/f .` | |
| Port mappings | `docker port web` | `podman port web` | |
| Pull an image | `docker pull nginx` | `podman pull docker.io/library/nginx` | |
| List images | `docker images` | `podman images` | |
| Remove an image | `docker rmi nginx` | `podman rmi docker.io/library/nginx` | |
| Build | `docker build -t app .` | `podman build -t app .` | Same Dockerfile |
| Log in to a registry | `docker login` | `podman login docker.io` | |
| Networks | `docker network ls` / `create` | `podman network ls` / `create` | |
| Volumes | `docker volume ls` | `podman volume ls` | |
| Disk use | `docker system df` | `podman system df` | |
| Clean up | `docker system prune` | `podman system prune` | **Deletes unused data.** Read the prompt |
| Daemon and host info | `docker info` | `podman info` | There is no daemon, so it reports the host |
| Events | `docker events` | `podman events` | |

## 📄 Compose files

| Docker | Podman |
| --- | --- |
| `docker compose up -d` | `podman compose up -d`, or `podman-compose up -d` (a separate tool; installed on my server, **not used** for this project) |
| `docker compose logs`, `ps`, `down` | the same subcommands |
| (a Compose stack) | **In this project:** one Quadlet file per container, started with `systemctl --user start <name>` |

See [Why Podman and Quadlet](Why-Podman-and-Quadlet) for how a Compose service maps to a unit.

## 🔄 In this project: the Compose habits and their replacements

| You would type | Here, type |
| --- | --- |
| `docker compose up -d` | `systemctl --user daemon-reload && systemctl --user start immich-server` (starts its database and cache too) |
| `docker compose down` | `systemctl --user stop immich-server` (stopping the app does not stop its database) |
| `docker compose restart web` | `systemctl --user restart web` |
| `docker compose logs -f web` | `journalctl --user -u web -f` |
| `docker compose ps` | `podman ps` |
| `docker compose pull && up -d` | change the tag in `quadlet/`, validate, then deploy. See [Updating and Rollback](Updating-and-Rollback) |

## ⚠️ Where Podman behaves differently

### 1. Containers belong to a user

`podman ps` shows only the containers of the user running it. Containers run by root (`sudo podman ps`)
are a separate set. On my server the 11 app containers are under my user, but the SMART exporter is a
root-level unit (active, and absent from my user's `podman ps`), so it appears **only** under
`sudo podman ps`.

### 2. Let systemd manage Quadlet containers

For a Quadlet unit, use `systemctl --user stop|start|restart <name>`. The unit and the container have
the same name.

**I tested what happens if you use `podman stop` instead.** On `node-exporter` (`Restart=always`),
`podman stop` made the unit exit, and systemd restarted it about a second later:

```text
node-exporter.service: Main process exited, code=exited, status=2/INVALIDARGUMENT
node-exporter.service: Scheduled restart job, restart counter is at 1.
Started node-exporter.service - Prometheus Node Exporter.
```

So `podman stop` does not keep a Quadlet container stopped. To stop it for good, use
`systemctl --user stop <name>`.

**Beware `Requires=`.** `prometheus.service` requires `node-exporter.service`, so
`systemctl --user stop node-exporter` would stop Prometheus too (and Grafana, which requires
Prometheus). The `podman stop` test left both running. I did not run the `systemctl stop` version.

### 3. Image names: spell them out

Docker silently assumes `docker.io`. Podman searches the registries in `/etc/containers/registries.conf`
and may ask which one to use. Write `docker.io/library/nginx` or `ghcr.io/...`. Auto-update also needs
fully qualified names, and every unit here has them.

### 4. No daemon, and no Docker socket

Tools that expect `/var/run/docker.sock` (some dashboards and CI tools) need Podman's API socket
instead: `systemctl --user enable --now podman.socket`. It lives under `$XDG_RUNTIME_DIR/podman/`, and
you point the tool at it with `DOCKER_HOST`. On my server `podman.socket` is **disabled**, and I have not
set it up.

### 5. Where the data lives

Rootless images and volumes are stored under `~/.local/share/containers/storage`, not `/var/lib/docker`.
On my server the store is `/home/<user>/.local/share/containers/storage` and `~/.local/share/containers`
was 15.8 GB on 3 December (it was 7.8 GB the day before) and **8.7 GB on 8 December** after old images were removed. `podman system df` showed 15 images on 3 December (11 in use, 8.0 GB, 2% reclaimable; on 8 December it shows 17 images, 13 in use, 8.9 GB, 2% reclaimable;
I believe the extra four are the old tag names, which share their layers) and 11 containers (1.5 MB), with no named volumes, because every service
uses bind mounts. Rootless is confirmed: `podman info` reports
`rootless=true`.

### 6. Networking

- Containers on a **custom network** resolve each other by name. I confirmed DNS is on for the `immich`
  and `nextcloud` networks.
- Ports below 1024 need a system setting (`net.ipv4.ip_unprivileged_port_start`). Every service here
  listens on a port above 1024 (2283, 3000, 8081, 8096, 9090, 9100, 9633), so it never came up.
- The rootless network driver depends on the Podman version (newer releases use `pasta`, older ones
  `slirp4netns`). Mine reports the `netavark` backend with `pasta` for rootless traffic. `podman info`
  tells you which one you have.

### 7. Volume labels and ownership

- Bind mounts here end in `:Z`, which relabels files for SELinux. It is harmless on Ubuntu and needed on
  Fedora or RHEL.
- Rootless containers map their users into a range of your own IDs, so a file a container user owns can
  look like it belongs to a strange number on the host. On my server the Immich database folder is owned
  by `100998` on the host, and by `999` (the `postgres` user) inside the container's view. Files owned
  by container root show as my own ID (`1000`) on the host and `0` in the view:

  ```text
  $ ls -ln ~/homeserver/appdata/immich        # host           $ podman unshare ls -ln ...   # container view
  drwx------ 20 100998 1000 ... postgres                      drwx------ 20 999 0 ... postgres
  -rw-------  1   1000 1000 ... postgres.env                  -rw-------  1   0 0 ... postgres.env
  ```

  Use `podman unshare` when you need to `chown` or inspect files the way the container sees them.

### 8. Restart policy

`docker run --restart=always` has a Quadlet equivalent: `Restart=always` in the `[Service]` section.
`podman inspect` shows a policy of `no` for these containers, which is expected: systemd does the restarting.

### 9. What does not exist

- **Docker Swarm** (`docker swarm`, `docker service`): Podman has none.
- **`podman generate systemd`:** the older way to make units, now deprecated in favour of Quadlet.
- **Docker Desktop on a Mac:** Podman uses `podman machine`, a small Linux VM.

## ✨ Podman-only commands worth knowing

| Command | What it does |
| --- | --- |
| `podman auto-update --dry-run` | Shows which labelled containers have a newer image, without changing anything. On my server it now lists Jellyfin, the only container with the `AutoUpdate=registry` label (`UPDATED false`: no newer image). Nothing has actually been updated |
| `podman auto-update` | Updates them, and rolls back one that fails to come up healthy |
| `podman healthcheck run <name>` | Runs a container's health check once. Exits 0 when healthy. It exits `125` for a container with **no** healthcheck defined: until 3 December that was every container but Jellyfin on my server, and all 11 have one now |
| `podman unshare` | Runs a command inside the rootless user namespace |
| `podman pod` | Groups containers that share a network, like a Kubernetes pod |

## 🆘 When something is confusing

1. `podman ps -a`, with and without `sudo`. Is it under the other user?
2. `systemctl --user status <name>` and `journalctl --user -u <name> -n 100`.
3. `podman inspect <name> --format '{{.State.Health.Status}}'`.
4. [Troubleshooting](Troubleshooting).

Related: [Podman and Quadlet](Podman-and-Quadlet).
