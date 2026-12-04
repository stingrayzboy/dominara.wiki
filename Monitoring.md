![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-services.svg)

# 📈 Monitoring

> [!NOTE]
> **Verified:** Prometheus scrapes five targets (itself, node-exporter, the SMART exporter, Loki and Alloy); `smartd` is active; the SMART exporter reports the
> disk as passing at 43 degrees C. **Not set up:** alerts. Nothing tells you when something fails.

## 🏃 What runs

| Piece | Job |
| --- | --- |
| node-exporter (9100) | CPU, memory, disk and network numbers |
| Prometheus (9090) | Collects and stores them, 30 days of history |
| Grafana (3000) | Dashboards |
| Loki (3100, local only) | Stores logs, 30 days |
| Alloy (12345, local only) | Reads the systemd journal and ships it to Loki |
| `smartd` | Runs disk self-tests |
| smartctl-exporter (9633, local only) | Gives disk health to Prometheus |

Prometheus scrapes itself, node-exporter, the SMART exporter, Loki and Alloy (`monitoring/prometheus.yml`).

## 💽 Disk tests

The sample `smartd` config runs a short test daily at 02:00 and a long test on Saturdays at 03:00,
and warns on temperature. It mails `root`, which goes nowhere without a mail setup. So the tests run,
but you are not told.

## 🔑 Folder ownership (the step people miss)

Prometheus runs as user 65534 and Grafana as 472 inside their containers, and neither can write to a folder you just created.
Run the two `podman unshare chown` lines in [Base Setup](Base-Setup), or Prometheus crashes with
`Unable to create mmap-ed active query log` and Grafana goes down with it.

## 🖥️ The web console (Cockpit)

A browser console for the server: live graphs, logs, services, storage and SMART health, updates, a terminal, and my Podman containers. It listens on **9091**, because Cockpit's default port 9090 is Prometheus's here, and the port setting is installed **before** the package so Cockpit can never take 9090 at boot ahead of Prometheus.
Treat it like SSH: it can run commands as root for a user with sudo. It is open to my LAN and Tailscale only in `ufw`, never forwarded on the router, signs out after 15 idle minutes, and uses a self-signed certificate (accept the warning once). Steps are in the README, "A web console for the server".
The Quadlet services restart themselves, so I start and stop them from Cockpit's Services page (User services), not from the Podman page.

**Status:** installed and running on my server. Checked after the install: it answers on 9091 from the LAN, Prometheus kept 9090 with all five scrape targets up, the Podman, storage and update modules are there, and my rootless Podman socket is enabled so the Podman page sees my containers.

## 🖱️ Tried and removed: a desktop in the browser (Webtop)

I tried a full Linux desktop (XFCE) in a container, reachable in the browser with mouse and keyboard, and **removed it the same day: I had no use for it.** What I learned:
- It is a **separate, sandboxed account** (`abc`, the image's built-in user), not my server login, so it could only see the two folders I mounted, and my real shell was an `ssh` away in its own terminal. That is the opposite of what "a desktop for my server" suggests, and it cannot be renamed: 14 of the image's start-up scripts name `abc`.
- By default it sizes itself to the browser at full pixel count (**2944x1600** on a Retina Mac): tiny text and a lot for the server to encode on its CPU, on a machine that has tripped its thermal protection twice. Fixing that meant a fixed 1600x900 screen, set with `SELKIES_*` variables.
- **Cockpit already covers what I actually need** from a browser: graphs, logs, services, storage health, updates, a terminal and my containers.

**Three bugs it exposed in my own tooling, all fixed and worth keeping:**
1. `deploy.sh` used one variable name (`units`) for the staging folder and for the restart list. The second use emptied the first, the image lookup failed, and the script stopped after copying the unit but before pulling the image or starting the service.
2. A unit whose mounted host folder does not exist will not start (`statfs ...: no such file or directory`). `deploy.sh` now creates every host folder a changed unit mounts.
3. `Environment=TITLE=Home Server` was split at the space into two settings. Podman's unit generator showed it in a read-only dry run before anything was deployed. Values with spaces need quotes.

The reusable part stayed: optional services can live in `optional/` and deploy only if named in a local `optional/enabled` file. There are none today.

## 📊 Set up Grafana

1. Run `scripts/install-grafana-provisioning.sh` from the repo, then start Grafana. It loads both data sources and both dashboards from files, so a rebuilt server needs no clicking. (Prometheus is at `http://host.containers.internal:9090`, **not `localhost`:** Grafana is on its own network. See the [Network Audit](Network-Audit).)
2. Open `http://<server-ip>:3000`.
3. Import dashboard ID **1860**, "Node Exporter Full" by hand: it is the only one not kept in git.
4. Disk health is already inside the Performance dashboard.

**A trap found the day after:** the dashboards used to have a "Data source" picker. When the data sources were recreated from files, their IDs changed, and a bookmark or open tab from before (its address carries `var-ds=<old id>`) turned **every panel into "No data"** with a red warning triangle. It looked like the server was broken when only the link was stale, and it showed up on a phone over Tailscale while the browser on the LAN was fine. The dashboards now point straight at the two fixed data sources and the picker is gone, so an old link is simply ignored. (Node Exporter Full, imported by hand, keeps its own picker: if its panels go blank, choose Prometheus in the box at the top.)

Provisioned dashboards cannot be saved from the browser. To change one, edit `make_performance_dashboard.py`, regenerate, and run the script again.
One trap, found on the test VM: a data source made by hand with the same name as a provisioned one made Grafana exit at start-up ("data source not found"). The provisioning file now deletes same-named sources first.

## 🖥️ The Performance dashboard (like Task Manager)

> [!NOTE]
> **Two dashboards, on purpose.** *Home Server – Performance* is the home page: everything at a glance. *Node Exporter Full* (Grafana dashboard 1860) stays for deep dives, and the Performance page links to it. The old hand-built SSD dashboard (copy kept in the repo under `monitoring/grafana/dashboards/retired/`) and the GPU dashboard were retired, because every panel moved into Performance.

![The Home Server Performance dashboard](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/performance-dashboard.png)

One page, top to bottom: six **tiles** (CPU, memory, GPU, disk, network, hottest core), a **status strip** (uptime, load per core, free space,
SSD verdict, SSD life left, sources up), then a section each for CPU, memory (with kernel "stall" pressure), GPU (CPU against GPU, to see who is
doing the work), disk (activity, throughput, response time, space, SSD wear counters), network, temperatures and the health of the monitoring itself.
Every query was checked against live data before import. It is generated by `monitoring/grafana/make_performance_dashboard.py`.

> [!TIP]
> Reading it: the 18:50 to 19:15 bump in disk throughput, network-in (about 80 GiB over the 6 hours) and "Free space change" (-78.7 GiB)
> are the same event, a large copy onto the server. One page told that story without hunting across dashboards.

> [!NOTE]
> Found while building it: the SSD reports **148 unexpected power losses** and **33 cable (CRC) errors**, both lifetime counts, and 85% life left.
> Watch whether either number grows. A straight-line "disk full in N days" forecast was left out on purpose: one big copy makes it lie.

## 📜 Logs (Loki and Alloy)

Every container already logs to the systemd journal, because Podman uses the `journald` driver. So collecting logs needs **no change to any service**:
**Alloy** reads the journal and ships it to **Loki**, and **Grafana** searches it. The *Home Server – Logs* dashboard has counters (errors, warnings,
failed SSH logins, kernel trouble, service failures), log volume and errors by source, a search box over everything, and panels for problems, SSH sign-ins,
kernel hardware events, updates and the SSD's self-tests.

| | |
| --- | --- |
| Cost | Loki about 90 MB of memory, Alloy about 70 MB, around 1% CPU each. Both are capped (1 GB and 384 MB) so a runaway query cannot starve the other services. |
| Kept | 30 days, like Prometheus. About 40 lines a minute now, so a few MB a day. |
| Exposure | Neither is on the LAN. They sit on the private `monitoring` network and answer on the server's own loopback for Prometheus. |
| One label | `unit` is the thing to filter on: the container name for a container, otherwise the service or program (`ssh.service`, `kernel`...). |
| No healthcheck | These two images have no shell, so Prometheus watches them instead. |

> [!WARNING]
> **A label trap I hit.** Podman runs every healthcheck as a transient unit named after the container's 64-character ID plus a counter. Used as a label, each run
> would create a brand-new value and bloat Loki's index. Alloy folds them into one name (`podman-healthcheck`), and the same for Podman scope units.

> [!NOTE]
> **The first hour of logs found three real problems that metrics could not.** Each was fixed and checked before and after.
>
> 1. **The node-exporter healthcheck wrote about 30,000 log lines an hour (88% of everything).** `wget --spider` hangs up after the headers, and node-exporter then logs one complaint per metric family, 276 per check. Fix: read the whole response. It now writes **0 lines** in steady state, and the whole journal fell from about 34,000 to about 2,300 lines an hour.
> 2. **node-exporter reported duplicate filesystem series** (`/run`, `/tmp` and a few more) about 400 times an hour, because the container's own mounts share names with the host's. Fix: exclude those mount points. The real disks are unchanged.
> 3. **Both Postgres databases logged `FATAL: role "root" does not exist` every 30 seconds.** Their healthcheck, a bare `pg_isready`, never named a user. Fix: name the role and database. The FATAL lines stopped at the restart.
>
> A fourth finding is left as it is: the SMART exporter warns once a minute (`smartctl` exit status 4, an optional command the drive refuses). The health verdict still reads PASSED and the attributes are collected.

> [!TIP]
> **"Service failures" looked scary and was not.** My first selector counted every stop of a container as a failure (a stopping container exits with code 143, 137 or 2).
> It now looks for restart loops, failed starts, timeouts and kills, and reads 0.

## 🔗 Traces: not built, on purpose

A trace follows one request through several services. That needs the apps to **emit** traces, and none of this stack does: Jellyfin, Immich and Nextcloud expose
metrics and logs, not traces, and I found no tracing setting in Immich's environment. A Tempo data source would be empty. If one day something here is worth tracing
(a service I write myself, or an eBPF auto-instrumentation tool that I have not tried), adding Tempo takes one more container and one data source.

> [!WARNING]
> **A lesson in one dashboard: doubled numbers.** When I replaced `prometheus.yml` on 3 December, the node target's `instance` label changed from
> `192.168.1.111:9100` to `localhost:9100`. Every metric's history split in two, and for about 5 minutes after the restart both answered. One query failed with
> "many-to-one matching must be explicit", and stat panels could show **two values under the same name**. My tests only ran instant queries, which passed.
> Fixes: every Performance query now drops the `instance` label (totals such as "Moved in this period" are summed across the old and new series, gauges take the larger),
> two gauges that repeated a tile were removed (a tile and a gauge read at slightly different moments, so they disagreed under load), and dashboard queries are
> now tested as range queries over the full window.

## 🌡️ Heat and throttling

The same script also exports the kernel's **thermal-throttle counters** (how often, and for how long, the CPU slowed itself down because it was too hot).
node-exporter does not export them from inside a container, so without this a throttling CPU looks like nothing more than a hot line.
They appear as three panels at the bottom of the Temperatures section.

> [!NOTE]
> **What 51 hours of data showed.** Idle, the hottest core sits near 50 °C and stays under 61 °C 95% of the time, but under real load it climbs
> to about 95 °C, close to the chip's own limits (**high 94 °C, critical 100 °C**). Since boot the package has throttled about 20,000 times, but only about
> 55 seconds in total (the longest event 0.47 s), so heat has cost little speed so far.
>
> A 3-billion-parameter language model run (a one-off test, since removed) pushed the cores to about 95 °C **without** any throttling showing, while a
> deliberate 2-minute all-core load did throttle: 1,479 more events. So treat 95 °C under load as "close to the edge", not "already slow".

The temperature colours follow the chip: green under 70 °C, yellow 70 to 85, orange 85 to 94, red from 94. Alerts, when they exist, should fire on
**94 °C or more for five minutes, or throttle time rising**, not at 80 °C, which this machine reaches during every busy Immich job.

## 🎞️ GPU metrics (Intel)

> [!NOTE]
> Verified on the real server: **about 0% busy at idle, 99.7% during a 1080p hardware encode**, clock 350 to 1100 MHz.

A small script (`monitoring/gpu-metrics.sh`) runs every 15 seconds from a user timer. It reads two things the kernel already
exposes under `/sys/class/drm`: how long the GPU has been **asleep** (`rc6_residency_ms`) and its clock. It writes them to a folder
that node-exporter's textfile collector serves, so there is no extra container and no root. Busy % is computed in the dashboard:
`100 * (1 - rate(homeserver_gpu_rc6_seconds_total[1m]))`, clamped to 0 to 100.

- **Dashboard:** the GPU section of the Performance dashboard above (busy against CPU, clock, busy gauge). The separate GPU dashboard was retired.
- **How to read it:** a stream is playing and busy stays near 0%? Jellyfin is using the CPU, so hardware transcoding is off.
- **Limit:** it shows *that* the GPU works, not *which* engine (video, render). Per-engine needs `intel_gpu_top` with `CAP_PERFMON`: not built.
- **AMD and NVIDIA:** the script writes nothing there. Upstream options are node-exporter's amdgpu collectors and NVIDIA's `dcgm-exporter`: untested.
- **A trap I hit:** the node-exporter unit now mounts `~/homelab/monitoring/textfile`. If that folder does not exist, node-exporter does not start, and Prometheus and Grafana go with it.

## 🔔 The gap: alerts

Good first alerts: disk over 80% full, SMART status not passing, a container down, temperature, and
"no backup in 26 hours" once [backups](Backups) exist. Grafana can send them to a phone through
ntfy or Telegram. See the [Roadmap](Roadmap).
