![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-build.svg)

# 🛒 Hardware and Buying Guide

> [!TIP]
> **The shortcut:** buy a used business mini PC with an **Intel CPU that has integrated graphics**, **16 GB of RAM**, and room for a **second drive**.
> That one choice makes hardware video transcoding easy and leaves room to add a backup disk later.


> [!NOTE]
> **Verified:** the specs in the first table are read from my running server. The buying advice is
> general guidance; I have only used the HP.

## 🖥️ My build

| Part | What I have |
| --- | --- |
| Machine | HP EliteDesk 800 G4 Desktop Mini (65 W) |
| CPU | Intel Core i5-8500T, 6 cores |
| Memory | 8 GB (about 7 GB usable) |
| Storage | One 480 GB SATA SSD (Crucial BX500) |
| Network | Wired Ethernet |
| Temperatures | 30 to 60 degrees C at idle; 66 to 69 degrees C playing a film through Kodi; a few seconds near 90 degrees C when all 13 containers start at boot |
| Video outputs | The driver lists three DisplayPort and three HDMI connectors; I use one screen on an HDMI-type output |

Disk use on 8 December: 268 GB of 437 GB (65%), 151 GB free. That is about 141 GB of movies and TV, 101 GB in the shared folder, 5 GB of photos in Immich, and 8.7 GB of container images. It was 78 GB on 2 December and 209 GB on 3 December: the data grew quickly once I started copying files in, so **plan for the disk to fill**.

![Where the 437 GB went on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/disk-usage.svg)

## 💡 Why a used business mini PC

- Cheap, small and quiet compared with a tower or a NAS box.
- Business models (HP EliteDesk or ProDesk Mini, Dell OptiPlex Micro, Lenovo ThinkCentre Tiny) are
  built for long daily use.
- A real x86 PC runs ordinary Ubuntu and most container images without fuss, unlike some ARM boards.

## 🔍 What to check before you buy

| Check | Why |
| --- | --- |
| **CPU: an Intel chip with integrated graphics** (or any CPU plus an NVIDIA card: also verified, see [Hardware Compatibility](Hardware-Compatibility)) | The cheapest reliable way to get hardware video transcoding in Jellyfin, and the path verified here. Check Intel's spec page for the codecs you need. AMD and NVIDIA work too, with more setup: see [Hardware Acceleration](Hardware-Acceleration). |
| **RAM: 8 GB minimum, 16 GB better** | Immich's machine-learning container and Nextcloud are the hungry parts. Check whether your model's memory is upgradable. |
| **Storage slots** | Many minis have an M.2 slot plus a 2.5" bay. A second drive lets you separate data from the OS and, later, keep a local copy. Check your exact model. |
| **BIOS lock** | Ex-corporate machines are sometimes locked with a BIOS or asset password. Ask the seller. |
| **Power adapter included** | Easy to forget, and the proprietary ones are not cheap. |
| **Wired Ethernet** | Wi-Fi is a poor fit for a server. A bad cable can look like a slow server: mine negotiated 100 Mb/s with 19% packet loss until I replaced it. |

## 📺 If you want the TV box (Kodi)

Only for the [Kodi TV box](Kodi-TV-Box) mode; skip it if the box stays in a cupboard.

| Check | Why |
| --- | --- |
| **Which video outputs it has** | Many minis have DisplayPort only (HDMI is an optional extra). Then you need a **DisplayPort-to-HDMI adapter that passes audio**, and that adapter is part of the travel kit |
| **A screen that wakes up** | A monitor that went to standby shows "no signal" until you press its power button, even though the box is sending a picture |
| **Something to type and click with** | A USB keyboard for setup and the Ctrl+Alt+T debug terminal. A **mini keyboard with a touchpad** and a 2.4 GHz dongle does both jobs and fits a bag |
| **A USB remote (optional, untested here)** | Prefer a 2.4 GHz receiver that looks like a keyboard, with real arrow buttons; avoid Bluetooth-only (pairing) and voice features (they need Android). The receiver's key codes must be checked with `evtest` before you trust it |
| **HDMI-CEC (optional)** | Lets the TV's own remote drive Kodi, but many adapters do not carry it and it has not been tested on this box |
| **Memory** | Kodi adds about 340 MB while playing; with 8 GB that is fine, but it is one more reason to prefer 16 GB |

## 🔄 What I would choose differently

- **16 GB of RAM** from the start.
- **Two drives:** one for the system, one for data.
- **A small UPS.** A power cut while a database is writing is the likeliest way to lose data.

Next: [Installing Ubuntu Server](Installing-Ubuntu-Server).
