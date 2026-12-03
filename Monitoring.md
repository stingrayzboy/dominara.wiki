![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-services.svg)

# 📈 Monitoring

> [!NOTE]
> **Verified:** Prometheus scrapes three targets; `smartd` is active; the SMART exporter reports the
> disk as passing at 43 degrees C. **Not set up:** alerts. Nothing tells you when something fails.

## 🏃 What runs

| Piece | Job |
| --- | --- |
| node-exporter (9100) | CPU, memory, disk and network numbers |
| Prometheus (9090) | Collects and stores them, 30 days of history |
| Grafana (3000) | Dashboards |
| `smartd` | Runs disk self-tests |
| smartctl-exporter (9633, local only) | Gives disk health to Prometheus |

Prometheus scrapes itself, node-exporter and the SMART exporter (`monitoring/prometheus.yml`).

## 💽 Disk tests

The sample `smartd` config runs a short test daily at 02:00 and a long test on Saturdays at 03:00,
and warns on temperature. It mails `root`, which goes nowhere without a mail setup. So the tests run,
but you are not told.

## 🔑 Folder ownership (the step people miss)

Prometheus runs as user 65534 and Grafana as 472 inside their containers, and neither can write to a folder you just created.
Run the two `podman unshare chown` lines in [Base Setup](Base-Setup), or Prometheus crashes with
`Unable to create mmap-ed active query log` and Grafana goes down with it.

## 📊 Set up Grafana

1. Open `http://<server-ip>:3000`.
2. Add a Prometheus data source at `http://host.containers.internal:9090`. **Not `localhost`:** Grafana is on its own network, so `localhost` is Grafana itself. (See the [Network Audit](Network-Audit).)
3. Import dashboard ID **1860**, "Node Exporter Full".
4. For disk health, search Grafana's dashboards for "smartctl exporter".

## 🎞️ GPU metrics (Intel)

> [!NOTE]
> Verified on the real server: **about 0% busy at idle, 99.7% during a 1080p hardware encode**, clock 350 to 1100 MHz.

A small script (`monitoring/gpu-metrics.sh`) runs every 15 seconds from a user timer. It reads two things the kernel already
exposes under `/sys/class/drm`: how long the GPU has been **asleep** (`rc6_residency_ms`) and its clock. It writes them to a folder
that node-exporter's textfile collector serves, so there is no extra container and no root. Busy % is computed in the dashboard:
`100 * (1 - rate(homeserver_gpu_rc6_seconds_total[1m]))`, clamped to 0 to 100.

- **Dashboard:** `monitoring/grafana/dashboards/gpu.json` ("Home Server – GPU": busy gauge, busy over time, clock, CPU temperature for comparison).
- **How to read it:** a stream is playing and busy stays near 0%? Jellyfin is using the CPU, so hardware transcoding is off.
- **Limit:** it shows *that* the GPU works, not *which* engine (video, render). Per-engine needs `intel_gpu_top` with `CAP_PERFMON`: not built.
- **AMD and NVIDIA:** the script writes nothing there. Upstream options are node-exporter's amdgpu collectors and NVIDIA's `dcgm-exporter`: untested.
- **A trap I hit:** the node-exporter unit now mounts `~/homelab/monitoring/textfile`. If that folder does not exist, node-exporter does not start, and Prometheus and Grafana go with it.

## 🔔 The gap: alerts

Good first alerts: disk over 80% full, SMART status not passing, a container down, temperature, and
"no backup in 26 hours" once [backups](Backups) exist. Grafana can send them to a phone through
ntfy or Telegram. See the [Roadmap](Roadmap).
