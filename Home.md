![Home Server](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/banner.svg)

<h1 align="center">DOMINARA</h1>
<p align="center"><b>Your domain. Your rules.</b></p>
<p align="center"><sub>SELF-HOSTED &nbsp;·&nbsp; SELF-GOVERNED &nbsp;·&nbsp; SELF-RELIANT</sub></p>

# 🏠 The Dominara wiki

**New here? Start with [What is Dominara?](What-is-Dominara)**: what it is, what it will and will not do, and the questions people ask first.

Keep your **🎬 movies, 📸 photos and ☁️ files on hardware you own**, reach them from any device, and, when you want, **plug the same box into a TV** and watch your library with no network at all. This wiki goes deeper than the
[README](https://github.com/stingrayzboy/homeserver#readme): how to build it, how each part works, what to do when something breaks, and what was actually tested.

> [!TIP]
> **Building one? Start with the [README Quick start](https://github.com/stingrayzboy/homeserver#-quick-start):** five short steps, copy-paste, about 1 to 2 hours. This wiki is the deeper material.

The README has the package list, the setup script and the checks; `scripts/check.sh` tells you when it all works.

## 📡 Where things stand

![Status of each service on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/status-board.svg)

> [!NOTE]
> **Honest status (8 December 2026).** Everything marked green runs on my real server (an HP EliteDesk 800 G4 Mini, 13 containers). The guide has been followed **from a blank install on a VM four times** (the second by an agent that had only the README); the last run was 7 December.
> **Not in place:** alerts, and a backup (the tooling is tested on a VM but not running on my server; see [Backups](Backups)). **Untested:** 4K, HEVC and HDR in the TV box, a real USB remote, and the AMD and NVIDIA paths. The [Roadmap](Roadmap) lists every open item.

## 🧳 One box, three situations

![What is plugged in decides: server, server and TV together, or travel](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/modes.svg)

The same machine is a **home server** (Ethernet, no screen) **and**, whenever a screen is plugged in, a **Kodi TV box**; with only HDMI and no network it is a **set-top box for travel**. There is no switch: what is plugged in decides, and the two jobs do not get in each other's way. Details, timings and caveats: **[Kodi TV box](Kodi-TV-Box)**.

## 🧩 How it fits together

![Your devices reach the server over Wi-Fi or Tailscale; it runs the services on one SSD](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/architecture.svg)

## 🛠️ Set up and manage it with one command

A guided setup and one command, **`dominara`**, now install, check, add, repair and cleanly remove everything here, and keep your data unless you say otherwise: **[Managing your server](Managing-Your-Server)**.

## 🚦 Where to go next

| 🧩 **Your services** | 🔧 **Run it** | ➕ **Optional** |
| --- | --- | --- |
| 🎬 [Jellyfin](Jellyfin) | 🩺 [Troubleshooting](Troubleshooting) | ➕ [Extras](Extras) (Kodi, SMART, Cockpit, Tailscale, SSH keys, boot fix) |
| 📸 [Immich](Immich) | 🔄 [Updating and Rollback](Updating-and-Rollback) | 📺 [Kodi TV box](Kodi-TV-Box) |
| ☁️ [Nextcloud](Nextcloud) | 📈 [Monitoring](Monitoring) | 🛟 [Backups](Backups) |
| 📁 [Samba Shares](Samba-Shares) | ❓ [FAQ](FAQ) · 📖 [Glossary](Glossary) | 🎞️ [Hardware Acceleration](Hardware-Acceleration) |
| 🌍 [Remote Access with Tailscale](Remote-Access-with-Tailscale) | 🔒 [Network Audit](Network-Audit) | 🛒 [Hardware and Buying Guide](Hardware-and-Buying-Guide) |

<details>
<summary>📚 Project history and background (skip unless curious)</summary>

[Why Podman and Quadlet](Why-Podman-and-Quadlet) · [Docker to Podman commands](Docker-to-Podman-Commands) · [Podman and Quadlet](Podman-and-Quadlet) · [Installing Ubuntu Server](Installing-Ubuntu-Server) · [Base Setup](Base-Setup) · [Clean-Install Test Report](Clean-Install-Test-Report) · [Real-Server Deploy Log](Real-Server-Deploy-Log) · [Roadmap](Roadmap) · [Using AI Agents](Using-AI-Agents)

</details>

> [!NOTE]
> **Reading tip:** a ✅ means *verified on a real machine*, ⚠️ means *written from documentation but not tested here*, and 🟡 means *works with a gap*. Pages say **when** something was checked; if a date is old, treat the claim as old.
