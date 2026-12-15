<p align="center"><img src="https://raw.githubusercontent.com/stingrayzboy/dominara/main/docs/banner.svg" alt="Dominara. Your domain. Your rules. Self-hosted, self-governed, self-reliant." width="100%"></p>

# 🏠 The Dominara wiki

**New here? Start with [What is Dominara?](What-is-Dominara)**: what it is, what it will and will not do, and the questions people ask first.

Keep your **🎬 movies, 📸 photos and ☁️ files on hardware you own**, reach them from any device, and, when you want, **plug the same box into a TV** and watch your library with no network at all. This wiki goes deeper than the
[README](https://github.com/stingrayzboy/dominara#readme): how to build it, how each part works, what to do when something breaks, and what was actually tested.

> [!TIP]
> **Building one? One command on a fresh Ubuntu Server:**
> `wget -O- https://raw.githubusercontent.com/stingrayzboy/dominara/main/install.sh | bash`
> It downloads the latest release, then a guided setup asks what you want (movies, photos, files, shared folders, a TV box, remote access, backups) and installs **only those**. See the [README](https://github.com/stingrayzboy/dominara#-install-in-one-line) for the same steps and [Installing Ubuntu Server](Installing-Ubuntu-Server) if you have no server yet.

## 📡 Where things stand

![Status of each service on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/status-board.svg)

> [!NOTE]
> **Honest status (13 December 2026).** The guided setup (`dominara`) was built and tested on clean VMs, and then run on a real machine by its owner: the wizard, adding and removing Jellyfin and other modules, and Tailscale sign-in from a phone all worked, and every problem found was fixed. The services themselves (Jellyfin, Immich, Nextcloud, Grafana, Samba, Kodi) have run on an HP EliteDesk 800 G4 Mini since early December.
> **Not yet verified:** signing Tailscale out again (`dominara remove remote`), a full reboot-recovery test of a wizard-built server, Kodi on a real screen after the wizard, 4K/HEVC/HDR in the TV box, a real USB remote, the AMD and NVIDIA paths, and a first-time user following only the README. The [Roadmap](Roadmap) lists every open item. Older pages carry their own dates.

## 🧳 One box, three situations

![What is plugged in decides: server, server and TV together, or travel](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/modes.svg)

The same machine is a **home server** (Ethernet, no screen) **and**, whenever a screen is plugged in, a **Kodi TV box**; with only HDMI and no network it is a **set-top box for travel**. There is no switch: what is plugged in decides, and the two jobs do not get in each other's way. Details, timings and caveats: **[Kodi TV box](Kodi-TV-Box)**.

## 🧩 How it fits together

![Your devices reach the server over Wi-Fi or Tailscale; it runs the services on one SSD](https://raw.githubusercontent.com/stingrayzboy/dominara/main/docs/architecture.svg)

## 🛠️ Set up and manage it with one command

A guided setup and one command, **`dominara`**, install, check, add, repair and cleanly remove everything here, and keep your data unless you say otherwise: **[Managing your server](Managing-Your-Server)**.

## 🚦 Where to go next

| 🧩 **Your services** | 🔧 **Run it** | ➕ **Optional** |
| --- | --- | --- |
| 🎬 [Jellyfin](Jellyfin) | 🩺 [Troubleshooting](Troubleshooting) | ➕ [Extras](Extras) (SMART, GPU graphs, SSH keys, boot fix) |
| 📸 [Immich](Immich) | 🔄 [Updating and Rollback](Updating-and-Rollback) | 📺 [Kodi TV box](Kodi-TV-Box) |
| ☁️ [Nextcloud](Nextcloud) | 📈 [Monitoring](Monitoring) | 🛟 [Backups](Backups) |
| 📁 [Samba Shares](Samba-Shares) | ❓ [FAQ](FAQ) · 📖 [Glossary](Glossary) | 🎞️ [Hardware Acceleration](Hardware-Acceleration) |
| 🌍 [Remote Access with Tailscale](Remote-Access-with-Tailscale) | 🔒 [Network Audit](Network-Audit) | 🛒 [Hardware and Buying Guide](Hardware-and-Buying-Guide) · 🖥️ [Hardware Compatibility](Hardware-Compatibility) · 🧠 [Local AI](Local-AI) |

<details>
<summary>📚 Project history and background (skip unless curious)</summary>

[Why Podman and Quadlet](Why-Podman-and-Quadlet) · [Docker to Podman commands](Docker-to-Podman-Commands) · [Podman and Quadlet](Podman-and-Quadlet) · [Installing Ubuntu Server](Installing-Ubuntu-Server) · [Base Setup](Base-Setup) · [Clean-Install Test Report](Clean-Install-Test-Report) · [Real-Server Deploy Log](Real-Server-Deploy-Log) · [Roadmap](Roadmap) · [Using AI Agents](Using-AI-Agents)

</details>

> [!NOTE]
> **Reading tip:** a ✅ means *verified on a real machine*, ⚠️ means *written from documentation but not tested here*, and 🟡 means *works with a gap*. Pages say **when** something was checked; if a date is old, treat the claim as old.
