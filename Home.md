![Home Server](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/banner.svg)

# 🏠 Home Server Wiki

Keep your **🎬 movies, 📸 photos and ☁️ files on hardware you own**, and reach them from any device. This wiki goes deeper than the
[README](https://github.com/stingrayzboy/homeserver#readme): how to build it, how each part works, what to do when something breaks, and
what was actually tested.

> [!TIP]
> **Building one? Start with the [README Quick start](https://github.com/stingrayzboy/homeserver#-quick-start):** five short steps, copy-paste, about 1 to 2 hours. This wiki is the deeper material: how each part works, what to do when something breaks, and what was actually tested.

```bash
# on the server, after installing Ubuntu Server (README step 1)
sudo apt update && sudo apt install -y git podman
git clone https://github.com/stingrayzboy/homeserver.git ~/homeserver-config && cd ~/homeserver-config && scripts/bootstrap.sh
```

The README has the package list and the checks; `scripts/check.sh` tells you when it all works.

## 📡 Where things stand

![Status of each service on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/status-board.svg)

> [!NOTE]
> **Honest status.** Everything above runs on my real server, and the guide has been followed **from a blank install on a VM** twice (the second time by an agent that had only the README). **Not included:** alerts, and a backup (optional tooling, tested on a VM, paused on my server: see [Backups](Backups)).

## 🧩 How it fits together

![Your devices reach the server over Wi-Fi or Tailscale; it runs seven services on one SSD](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/architecture.svg)

## 🚦 Pick your path

| 🛠️ **Build it** | 🧩 **Set up the services** | 🔧 **Run it** |
| --- | --- | --- |
| 🛒 [Hardware and Buying Guide](Hardware-and-Buying-Guide) | 🎬 [Jellyfin](Jellyfin) | 🛟 [Backups](Backups) |
| 💿 [Installing Ubuntu Server](Installing-Ubuntu-Server) | 📸 [Immich](Immich) | 🔄 [Updating and Rollback](Updating-and-Rollback) |
| 🔧 [Base Setup](Base-Setup) | ☁️ [Nextcloud](Nextcloud) | 🩺 [Troubleshooting](Troubleshooting) |
| 📦 [Podman and Quadlet](Podman-and-Quadlet) | 📁 [Samba Shares](Samba-Shares) | ❓ [FAQ](FAQ) |
| 🎞️ [Hardware Acceleration](Hardware-Acceleration) | 📈 [Monitoring](Monitoring) | 🗺️ [Roadmap](Roadmap) |
| | 🌍 [Remote Access with Tailscale](Remote-Access-with-Tailscale) | |

| 📚 **Understand it** | 🧪 **What was tested** |
| --- | --- |
| 🐳 [Why Podman and Quadlet](Why-Podman-and-Quadlet) | 🧪 [Clean-Install Test Report](Clean-Install-Test-Report) |
| 🔁 [Docker to Podman Commands](Docker-to-Podman-Commands) | 🚢 [Real-Server Deploy Log](Real-Server-Deploy-Log) |
| 🔒 [Network Audit](Network-Audit) | |
| 🤖 [Using AI Agents](Using-AI-Agents) | |
| 📖 [Glossary](Glossary) | |

> [!NOTE]
> **Reading tip:** a ✅ means *verified on a real machine*, ⚠️ means *written from documentation but not tested here*, and 🟡 means *works with a gap*.
