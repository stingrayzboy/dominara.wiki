# Roadmap

What is missing, honestly, in rough order of importance.

| | Item | Why |
| :-: | --- | --- |
| [ ] | **Backups** with a tested restore | The only copy of my photos is on one SSD. See [Backups](Backups). |
| [ ] | **Alerts** (ntfy or Telegram) | SMART and container data is collected, but nothing tells me. |
| [ ] | **UPS** with a clean shutdown | A power cut can corrupt the databases. |
| [ ] | **Deploy the repo's units to the live server** | Healthchecks, pinned versions and Jellyfin auto-update are not applied yet. |
| [ ] | **A rebuild test** on a spare disk or VM | "Rebuildable from git" is untested. |
| [ ] | **Second disk**, data apart from the OS | Also makes a local backup easy. |
| [ ] | **SSH keys only** | Passwords are still accepted. |
| [ ] | **Pin the SMART exporter** | It runs on `:latest`. |
| [ ] | **Grafana dashboards as files** | They live in a database, not in git. |
| [ ] | **HTTPS** through Tailscale | The apps are plain HTTP on the LAN. |
| [ ] | **Nextcloud background jobs** via cron | Still on the default. |
| [x] | Services running: Jellyfin, Immich, Nextcloud, Samba | Verified up on 2 December 2026. |
| [x] | Disk health tests and metrics | `smartd` plus the exporter into Prometheus. |
| [x] | Repo with units, scripts, runbook and agent guide | Public on GitHub. |
