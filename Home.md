<p align="center"><img src="https://raw.githubusercontent.com/stingrayzboy/dominara/main/docs/banner.svg" alt="Dominara. Your domain. Your rules. Self-hosted, self-governed, self-reliant." width="100%"></p>

# 🏠 The Dominara wiki

**Dominara turns a spare computer at home into your own private server**: your movies, photos, files, backups and an optional local AI, on hardware you own instead of in somebody else's cloud. You run one command, answer a few plain questions, and it sets everything up. Later the same command adds, repairs and cleanly removes things.

This wiki goes deeper than the [README](https://github.com/stingrayzboy/dominara#readme): how to build it, what each part does, how it is put together, what hardware it needs, and what was actually tested.

> [!TIP]
> **Building one? One command on a fresh Ubuntu Server:**
> `wget -O- https://raw.githubusercontent.com/stingrayzboy/dominara/main/install.sh | bash`
> It downloads the latest release, then a guided setup asks what you want and installs **only those**. See [Installing Ubuntu Server](Installing-Ubuntu-Server) if you have no server yet.

## 🚦 Start here

| I want to... | Read |
| --- | --- |
| Understand what this is | [What is Dominara?](What-is-Dominara) · [Features](Features) |
| Install it | [README](https://github.com/stingrayzboy/dominara#-install) · [Installing Ubuntu Server](Installing-Ubuntu-Server) · [Managing your server](Managing-Your-Server) |
| Understand how it is built | [Architecture](Architecture) · [Settings](Settings) · [Design decisions](Design-Decisions) |
| Set up a service | [Features](Features) · [Jellyfin](Jellyfin) · [Immich](Immich) · [Nextcloud](Nextcloud) · [Samba](Samba-Shares) · [Monitoring](Monitoring) · [Tailscale](Remote-Access-with-Tailscale) · [Kodi](Kodi-TV-Box) · [Backups](Backups) · [Local AI](Local-AI) |
| Get the most out of the hardware | [Hardware](Hardware) · [Hardware acceleration](Hardware-Acceleration) · [What has been tested](Hardware-Compatibility) · [What to buy](Hardware-and-Buying-Guide) |
| Add my machine's results | [Help test on your hardware](Help-Test-Hardware) · [Contributing](Contributing) |
| Fix something | [Troubleshooting](Troubleshooting) · [Updating and rollback](Updating-and-Rollback) · [FAQ](FAQ) · [Glossary](Glossary) |
| See the history | [Roadmap](Roadmap) · [Clean-install report](Clean-Install-Test-Report) · [Deploy log](Real-Server-Deploy-Log) |

## 📡 Where things stand

![Status of each service on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/status-board.svg)

> [!NOTE]
> **Honest status (13 December 2026; AI added 15 December).** The guided setup (`dominara`) was built and tested on clean VMs, then run on a real machine by its owner: the wizard, adding and removing modules, and Tailscale sign-in from a phone all worked, and every problem found was fixed. The services themselves (Jellyfin, Immich, Nextcloud, Grafana, Samba, Kodi) have run on an HP EliteDesk 800 G4 Mini since early December. The AI Server and AI Client modules are new: local inference ran once on the gaming rig, but two AI clients at once, a full Open WebUI conversation and an OpenCode session have not been verified.
> **Not yet verified:** signing Tailscale out again (`dominara remove remote`), a full reboot-recovery test of a wizard-built server, Kodi on a real screen after the wizard, 4K/HEVC/HDR in the TV box, a real USB remote, AMD graphics, and a first-time user following only the README. The [Roadmap](Roadmap) lists every open item. Older pages carry their own dates.

## 🧳 One box, three situations

![What is plugged in decides: server, server and TV together, or travel](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/modes.svg)

The same machine is a **home server** (Ethernet, no screen) **and**, whenever a screen is plugged in, a **Kodi TV box**; with only HDMI and no network it is a **set-top box for travel**. There is no switch: what is plugged in decides, and the two jobs do not get in each other's way. Details: [Kodi TV box](Kodi-TV-Box).

## 🧩 How it fits together

![Your devices reach the server over Wi-Fi or Tailscale; it runs the services on one SSD](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/architecture.svg)

Rootless Podman containers, one Quadlet file each, supervised by systemd. The `dominara` command installs, checks, adds, repairs and removes them. The full picture, layer by layer: [Architecture](Architecture).

> [!NOTE]
> **Reading tip:** a ✅ means *verified on a real machine*, ⚠️ means *written from documentation but not tested here*, and 🟡 means *works with a gap*. Pages say **when** something was checked; if a date is old, treat the claim as old.
