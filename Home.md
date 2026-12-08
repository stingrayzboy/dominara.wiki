![Home Server](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/banner.svg)

# 🏠 Home Server Wiki

Keep your **🎬 movies, 📸 photos and ☁️ files on hardware you own**, and reach them from any device. This wiki goes deeper than the
[README](https://github.com/stingrayzboy/homeserver#readme): how to build it, how each part works, what to do when something breaks, and
what was actually tested.

> [!TIP]
> **Building one? Start with the [README Quick start](https://github.com/stingrayzboy/homeserver#-quick-start):** five short steps, copy-paste, about 1 to 2 hours. This wiki is the deeper material: how each part works, what to do when something breaks, and what was actually tested.

The README has the package list, the setup script and the checks; `scripts/check.sh` tells you when it all works.

## 📡 Where things stand

![Status of each service on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/status-board.svg)

> [!NOTE]
> **Honest status.** Everything above runs on my real server, and the guide has been followed **from a blank install on a VM** twice (the second time by an agent that had only the README). **Not included:** alerts, and a backup (optional tooling, tested on a VM, paused on my server: see [Backups](Backups)).

## 🧩 How it fits together

![Your devices reach the server over Wi-Fi or Tailscale; it runs seven services on one SSD](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/architecture.svg)

## 🚦 Where to go next

| 🧩 **Your services** | 🔧 **Run it** | ➕ **Optional** |
| --- | --- | --- |
| 🎬 [Jellyfin](Jellyfin) | 🩺 [Troubleshooting](Troubleshooting) | ➕ [Extras](Extras) (SMART, Cockpit, Tailscale, SSH keys) |
| 📸 [Immich](Immich) | 🔄 [Updating and Rollback](Updating-and-Rollback) | 🛟 [Backups](Backups) |
| ☁️ [Nextcloud](Nextcloud) | 📈 [Monitoring](Monitoring) | 🎞️ [Hardware Acceleration](Hardware-Acceleration) |
| 📁 [Samba Shares](Samba-Shares) | ❓ [FAQ](FAQ) · 📖 [Glossary](Glossary) | 🛒 [Hardware and Buying Guide](Hardware-and-Buying-Guide) |
| | | 📺 [Kodi TV box](Kodi-TV-Box) *(new: travel and TV mode)* |

<details>
<summary>📚 Project history and background (skip unless curious)</summary>

[Why Podman and Quadlet](Why-Podman-and-Quadlet) · [Docker to Podman commands](Docker-to-Podman-Commands) · [Network Audit](Network-Audit) · [Clean-Install Test Report](Clean-Install-Test-Report) · [Real-Server Deploy Log](Real-Server-Deploy-Log) · [Roadmap](Roadmap) · [Using AI Agents](Using-AI-Agents) · [Installing Ubuntu Server](Installing-Ubuntu-Server) · [Base Setup](Base-Setup) · [Podman and Quadlet](Podman-and-Quadlet) · [Remote Access with Tailscale](Remote-Access-with-Tailscale)

</details>

> [!NOTE]
> **Reading tip:** a ✅ means *verified on a real machine*, ⚠️ means *written from documentation but not tested here*, and 🟡 means *works with a gap*.
