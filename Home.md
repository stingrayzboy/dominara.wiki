![Home Server](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/banner.svg)

# 🏠 Home Server Wiki

Keep your **🎬 movies, 📸 photos and ☁️ files on hardware you own**, and reach them from any device. This wiki goes deeper than the
[README](https://github.com/stingrayzboy/homeserver#readme): how to build it, how each part works, what to do when something breaks, and
what was actually tested.

> [!TIP]
> **New here?** Follow the 7-step map below, in order. Every step ends with a **"You should see…"** check, so you always know whether it worked.
> Nothing needs to be done in one sitting.

## 🗺️ The 7-step map

![The seven steps from install to a working server](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/journey.svg)

| Step | Where to read it |
| :-: | --- |
| 💿 **1. Install** | [Installing Ubuntu Server](Installing-Ubuntu-Server) · first, [pick the hardware](Hardware-and-Buying-Guide) |
| 🔧 **2. Set up** | [Base Setup](Base-Setup) · optional: [Hardware Acceleration](Hardware-Acceleration) |
| 📥 **3 to 5. Folders, secrets, start** | [Podman and Quadlet](Podman-and-Quadlet), then the service pages below |
| 📁 **6. Shares** | [Samba Shares](Samba-Shares) |
| ✅ **7. Check** | [Monitoring](Monitoring) · [Troubleshooting](Troubleshooting) |

## 📡 Where things stand

![Status of each service on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/status-board.svg)

> [!NOTE]
> **Honest status, 3 December 2026.** Everything above runs on my real server, and I have followed this guide **from a blank install on a VM** (twice: the second time by
> an agent that had only the README). There is **no backup running** because nothing irreplaceable is on the server yet, and **nothing alerts you** when a number turns red. One Grafana page now shows CPU, memory, GPU, disk, network and temperatures. Every page says what was *verified* and what was not.

## 🧩 How it fits together

![Your devices reach the server over Wi-Fi or Tailscale; it runs six services on one SSD](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/architecture.svg)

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
