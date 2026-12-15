![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

# 📖 Glossary

One idea per row, with the reason it matters on this server.

## 🧭 Dominara itself

| Term | Meaning |
| --- | --- |
| **Dominara** | This project: a guided setup and one command for a home server ("Your domain. Your rules."). See [What is Dominara?](What-is-Dominara). |
| **Module** | One thing you can add or remove on its own: `media`, `photos`, `files`, `monitoring`, `nas`, `console`, `remote`, `settop`, `backup`, `ai-server`, `ai-client`. Each lists its own packages, services and data. |
| **Wizard** | The guided setup (`dominara` on a new server): you tick modules, review exactly what will change, then confirm. |
| **Receipt** | The record of what a module installed, so removing it takes away only that. |
| **Storage gate** | The disk check that runs before anything is installed. |
| **Probe** | `dominara probe`: what this computer is (CPU, GPU, disks) and what the server should do about it. |

## 🧠 AI

| Term | Meaning |
| --- | --- |
| **AI Server** | The `ai-server` module: Ollama hosting local models with an OpenAI-compatible API on port 11434. It has **no login of its own**. See [Local AI](Local-AI). |
| **AI Client** | The `ai-client` module: Open WebUI, the chat page on port 8080. It has its own login and keeps conversations on the machine where it runs. |
| **Ollama** | The local model runtime: it loads GGUF models and answers requests. It needs no internet at inference time. |
| **Open WebUI** | The browser chat interface the AI client runs. |
| **OpenCode** | A separate coding agent that runs on your own device and can use the AI server's API. Dominara does not install it. |
| **GGUF** | The model file format the runtime reads. `qwen3-4b-q4km` is the reviewed model. |
| **Context window** | How much text one request can hold: prompt, history, tool definitions and the answer. The AI server is set to 32,768 tokens. A longer conversation or a bigger model needs more memory. |
| **KV cache** | The memory a model keeps for the text it has already read. It grows with the context and with each parallel request, which is why a large context costs memory. |
| **Parallel slots** | How many requests the runtime serves at once (two here, for Open WebUI and OpenCode). More requests wait in the queue. |

## 🧱 Containers and services

| Term | Meaning |
| --- | --- |
| **Container** | An app packaged with what it needs, run in isolation. |
| **Podman** | A container tool that runs without root. |
| **Rootless** | Containers run as your normal user, not as root. Needs *linger* to start at boot. |
| **Quadlet** | Podman's way of describing a container as a systemd unit file (`quadlet/*.container`). |
| **Linger** | Keeps your user's services running without a login session. Without it, nothing starts after a reboot. |
| **Healthcheck** | A small command a container runs to report whether it works. 11 of 13 containers have one; **Loki and Alloy have none**, so "13 running, 11 healthy" is correct. |
| **Pinned image** | A container version fixed on purpose. Immich and Nextcloud change their databases when they upgrade, so you choose when. |
| **Valkey** | A Redis-compatible cache used by Immich and Nextcloud. |
| **Cockpit** | A web console for the whole server (logs, updates, terminal, containers) on port **9091**. Root-capable: keep it off the internet. |
| **Drift** | The server no longer matching this repo. `scripts/drift.sh` reports it. |

## 🎞️ Video and the graphics chip

| Term | Meaning |
| --- | --- |
| **Direct play** | The player plays the file as it is. **No transcode, almost no CPU or GPU, no heat.** Always the goal. |
| **Transcode** | Jellyfin re-encodes the video or audio because the player cannot play it. Heavy work. Browsers and some TV apps trigger it most. |
| **iGPU** | The graphics part inside the CPU chip. It shares the chip, heatsink and fan with the CPU. |
| **VAAPI / QSV** | VAAPI is the Linux way to reach the GPU's video engine; QSV is Intel's name for that engine (Quick Sync). Jellyfin uses either. |
| **Hardware transcoding** | The GPU's video engine does the encode instead of the CPU. Faster and cooler than software, but **not cool**: see *iGPU heat*. |
| **HuC** | A tiny helper processor inside Intel graphics (HEVC/H.264 microcontroller). Its firmware must be **loaded** before the **low-power encoder** works. It is already in `linux-firmware`, but on an 8th-gen chip (Coffee Lake) it is **off by default**. |
| **GuC** | Intel graphics' scheduler processor, which also loads HuC. `i915.enable_guc` is a bit mask: **2 loads HuC only**, 1 turns on GuC job submission. `enable_guc=2` is what we set. |
| **Low-power (LP) encoding** | An encoder mode (`-low_power 1` in the ffmpeg command) that uses the GPU's fixed-function hardware. Less power, less heat. Needs HuC. |
| **Throttle transcodes** | A Jellyfin setting that pauses the encoder once it is a few minutes ahead of playback. Without it ffmpeg races at 5 to 10x real time. |
| **iGPU heat** | A hardware transcode can heat the chip to 94 to 100 °C while **CPU % shows only about 40%**, because GPU work is not in that number. Judge heat by temperature, not load. |
| **`jellyfin-uwp`** | The name the Jellyfin Xbox app shows in the logs. It often asks for a transcode of HEVC 10-bit video and Dolby Digital Plus audio. |
| **HEVC 10-bit / x265** | A compact video format many players cannot decode directly, so it is the usual cause of transcodes. H.264 + AAC plays almost everywhere. |

## 📺 Kodi and the TV box

| Term | Meaning |
| --- | --- |
| **Kodi** | A media-centre app made for a TV: big menus you can drive with a remote. Here it plays the Jellyfin library. |
| **Add-on mode** | Kodi asks Jellyfin for each film and Jellyfin serves it. The mode used here. **Native mode** has Kodi read the files straight off the disk and needs more setup. |
| **Library sync** | Kodi keeps its own copy of the library (titles, posters). New films appear after a sync, which a Kodi restart triggers. |
| **DirectStream** | Jellyfin's name for sending the original file untouched, with no transcode. What Kodi gets. |
| **X server (Xorg)** | The program that draws a graphical screen on Linux. A server has none until Kodi's install adds it. |
| **Virtual terminal (VT)** | One of the box's text or graphical screens, switched with Ctrl+Alt+F1 to F7. The console login is on VT1, Kodi is on VT7. |
| **Headless** | Running with no screen attached, the normal state of a home server. |
| **Hotplug** | Plugging a screen in while the box is on. Kodi starts about 4 seconds after it is detected. |
| **HDMI-CEC** | A signal inside the HDMI cable that lets a TV remote control the connected device. Optional here, untested, and many DisplayPort-to-HDMI adapters do not carry it. |
| **Stereo (2.0) and 5.1** | Two speakers versus six channels. A stereo screen sent 5.1 loses the centre channel, where dialogue lives, so the film sounds faint. |
| **Downmix** | Folding 5.1 sound into two speakers. |
| **Debug mode** | Ctrl+Alt+T on a USB keyboard switches to the text console login, so the box can be fixed with no second device. |
| **Wait-online cap** | A 15-second limit on the boot's wait for a network, so a box with no cable does not sit for 2 minutes. |

## 🌡️ Heat and power

| Term | Meaning |
| --- | --- |
| **Thermal trip** | The hardware cuts power at about 100 °C. No log is written, which is why a heat stop looks like a freeze. HP shows it as **4 red flashes** (4.2 = CPU over temperature). |
| **Thermal throttling** | The chip slows itself near its limit to stay under it. The Grafana throttle panels count it. |
| **PL1 / PL2** | A chip's sustained and burst power limits. The i5-8500T is **35 W sustained, 92 W burst** by the firmware's default, more than a mini PC can cool. |
| **CPU cap** | An optional service that limits bursts (`host/system/homeserver-cpu-cap.service`). Offered once; my server declined it. |
| **Sensor sampling** | The OS reads temperature every 15 s or so; a spike between readings is invisible, so "81 °C at the last sample" does not clear the chip. |
| **debugfs** | A root-only virtual folder of kernel diagnostics. `sudo cat /sys/kernel/debug/dri/*/gt0/uc/huc_info` lives there (use `sudo sh -c`, or the `*` fails). |

## 🌐 Network

| Term | Meaning |
| --- | --- |
| **DHCP reservation** | A router setting that always gives the server the same address. |
| **Link speed** | What the Ethernet port negotiated (`ethtool eno1`). **Expect 1000 Mb/s.** A bad cable often drops it to **100 Mb/s with packet loss**, which looks like buffering and slow pages. |
| **Packet loss** | Pings that get no answer. Over about 1% on a wired link means a cable, port or switch problem. |
| **Tailscale** | A private network between your own devices. |
| **SMB / Samba** | The protocol, and the software, for Windows-style file shares. |

## 💾 Storage and backups

| Term | Meaning |
| --- | --- |
| **LVM** | Linux's flexible disk layout, which Ubuntu uses by default. Set `ubuntu-lv` to the maximum size at install (`scripts/preflight.sh` checks that you did). |
| **Setting** | A number or choice the scripts use, with a default equal to what they always did; change it in `~/.config/homeserver/<group>.conf`. See [Settings](Settings). |
| **Drop-in** | A small generated file next to a unit or timer that overrides one thing (a limit, a port, a schedule); written by `dominara apply` (`scripts/bootstrap.sh`) only when a setting differs from git. |
| **Preflight** | `scripts/preflight.sh`: the read-only check, run first by `bootstrap.sh`, that all storage is really available (whole disk in use, drives mounted, writable, enough free space). |
| **`/dev/disk/by-id`** | A disk name that never changes. `sda` and `sdb` swap when a USB drive is attached, so never name a disk by letter. |
| **SMART** | Self-reporting health data and tests built into disks. |
| **3-2-1** | Three copies of data, on two kinds of storage, one offsite. |
| **restic** | A backup tool with encryption and deduplication. |
| **UPS** | A battery that keeps the server up through short power cuts. |
