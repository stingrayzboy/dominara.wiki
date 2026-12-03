![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-build.svg)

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
| Temperatures | 30 to 43 degrees C when I measured |

Disk use on 3 December: 209 GB of 437 GB (51%). That is 105 GB of media, 79 GB in the shared folder, and 4.7 GB of Immich and Nextcloud trial data. It was 78 GB the day before: the data grew quickly once I started copying files in.

![Where the 437 GB went on the real server](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/disk-usage.svg)

## 💡 Why a used business mini PC

- Cheap, small and quiet compared with a tower or a NAS box.
- Business models (HP EliteDesk or ProDesk Mini, Dell OptiPlex Micro, Lenovo ThinkCentre Tiny) are
  built for long daily use.
- A real x86 PC runs ordinary Ubuntu and most container images without fuss, unlike some ARM boards.

## 🔍 What to check before you buy

| Check | Why |
| --- | --- |
| **CPU: an Intel chip with integrated graphics** | The cheapest reliable way to get hardware video transcoding in Jellyfin, and the path verified here. Check Intel's spec page for the codecs you need. AMD and NVIDIA work too, with more setup: see [Hardware Acceleration](Hardware-Acceleration). |
| **RAM: 8 GB minimum, 16 GB better** | Immich's machine-learning container and Nextcloud are the hungry parts. Check whether your model's memory is upgradable. |
| **Storage slots** | Many minis have an M.2 slot plus a 2.5" bay. A second drive lets you separate data from the OS and, later, keep a local copy. Check your exact model. |
| **BIOS lock** | Ex-corporate machines are sometimes locked with a BIOS or asset password. Ask the seller. |
| **Power adapter included** | Easy to forget, and the proprietary ones are not cheap. |
| **Wired Ethernet** | Wi-Fi is a poor fit for a server. |

## 🔄 What I would choose differently

- **16 GB of RAM** from the start.
- **Two drives:** one for the system, one for data.
- **A small UPS.** A power cut while a database is writing is the likeliest way to lose data.

Next: [Installing Ubuntu Server](Installing-Ubuntu-Server).
