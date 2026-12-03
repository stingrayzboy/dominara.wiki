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

## 🔔 The gap: alerts

Good first alerts: disk over 80% full, SMART status not passing, a container down, temperature, and
"no backup in 26 hours" once [backups](Backups) exist. Grafana can send them to a phone through
ntfy or Telegram. See the [Roadmap](Roadmap).
