# Roadmap

What is missing, honestly, in rough order of importance.

| | Item | Why |
| :-: | --- | --- |
| [ ] | **Backups running on my real server** | The procedure is tested on a VM (backup, restore, checksums, database restore). The only copy of my photos is still on one SSD. See [Backups](Backups). |
| [ ] | **Apply the host-network changes to my real server** | Grafana and Jellyfin leave the host network (tested on a VM). Grafana's data source must be repointed to `host.containers.internal:9090`, then the 2 dashboards checked by eye. See the [Network Audit](Network-Audit). |
| [ ] | **Apply the tested units to my real server** | Healthchecks, `RestartSec`, pins and the drop-in layout have run on a clean VM, not on my server yet. Needs a fresh data copy first, taken with `podman unshare`. |
| [ ] | **Alerts** (ntfy or Telegram) | SMART and container data is collected, but nothing tells me. |
| [ ] | **UPS** with a clean shutdown | The VM survived a hard reset with no lost commits, but a virtual disk is not my consumer SSD. |
| [ ] | **Test Jellyfin's weekly auto-update and its rollback** | Configured, never run. |
| [ ] | **Test the real features** | I have not signed in to Immich or Nextcloud, uploaded anything, or played a video, on the VM or my server. |
| [ ] | **Second disk**, data apart from the OS | Also makes a local backup easy. |
| [ ] | **SSH keys only** | Passwords are still accepted. |
| [ ] | **Pin the SMART exporter** | It runs on `:latest`. |
| [ ] | **Grafana dashboards as files** | They live in a database, not in git. |
| [ ] | **HTTPS** through Tailscale | The apps are plain HTTP on the LAN. |
| [ ] | **Nextcloud background jobs** via cron | Still on the default. |
| [x] | Services running: Jellyfin, Immich, Nextcloud, Samba | Verified up on 2 December 2026. |
| [x] | Disk health tests and metrics | `smartd` plus the exporter into Prometheus (on real hardware only). |
| [x] | **Rebuild from a clean install** | Done on a VM on 3 December 2026: seven problems found and fixed. See the [report](Clean-Install-Test-Report). |
| [x] | **Crash and power-loss recovery** | Hard reset mid-write: no acknowledged commit lost, automatic recovery, 11 of 11 healthy in 166 s. |
| [x] | **Rollback rehearsed** | 33 s back, 32 s forward. |
| [x] | Repo with units, scripts, runbook and agent guide | Public on GitHub. |
