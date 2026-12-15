![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-services.svg)

# 🎞️ Hardware Acceleration

> [!IMPORTANT]
> **Jellyfin silently falls back to the CPU** if any one of four things is missing. "The container started" is not "it uses the GPU". Prove it with the encode test and a transcode log that does *not* say `libx264`.

![Decision chart: which GPU path is yours](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/gpu-decision.svg)


> [!NOTE]
> The full, versioned guide is [`docs/HARDWARE_ACCELERATION.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/HARDWARE_ACCELERATION.md)
> in the repository, next to the drop-in files it refers to. This page is the short version.
>
> **Verified:** Intel integrated graphics (an i5-8500T in an HP EliteDesk 800 G4 Mini): the device inside the Jellyfin container, `vainfo`
> listing the Intel driver, and a real hardware H.264 encode at about 21x real time, plus a real transcode from an Xbox (HEVC 10-bit to H.264, `-low_power 1` with HuC loaded). **Also verified (8 December 2026): Kodi on the same box decodes H.264 on the Intel graphics** (its Process Info shows `ff-h264-vaapi`; Kodi used about 12% of one core and the graphics chip stayed at its idle clock). The chip advertises HEVC Main10 and VP9 decode, but I have not played HEVC yet. **NVIDIA** was verified for encoding on an RTX 3060 Ti (13 December 2026). **Not verified:** every AMD path (written from upstream documentation; there is no AMD graphics machine to try), and a transcode started from a real client on NVIDIA.

## 🚀 Why acceleration matters

Every stream is either **direct play** (the player takes the file as it is: no work, no heat, almost no CPU) or a **transcode** (the server re-encodes it because the player cannot). Direct play is always the goal. When a transcode is unavoidable, the question is who does it:

| | Software (CPU) | Hardware (GPU video engine) |
| --- | --- | --- |
| Speed | often slower than real time on a small CPU | 10 to 20x real time |
| Heat | all of it on the CPU cores | on the GPU part of the same chip, but with far less total work |
| What it costs | steals the CPU from Jellyfin, Immich, Nextcloud and everything else | leaves the CPU free |

On a mini PC, heat is the limit, so the hardware encoder is not a luxury: it is the difference between a server that can serve a stream and one that cooks. On a machine with an NVIDIA card the same chip also runs local AI models ([Local AI](Local-AI)). The rule stays the same: **measure it, do not assume it**. "The container started" is not "the GPU is doing the work".

Hardware transcoding is the feature most likely to look finished while doing nothing. Jellyfin **silently falls back to the CPU**.

## 4️⃣ Four things, all required

| # | Needed | How to check |
| :-: | --- | --- |
| 1 | A GPU the machine can see | `lspci -nn \| grep -i -E 'vga\|3d\|display'` |
| 2 | A host driver | `vainfo` (Intel, AMD) or `nvidia-smi` (NVIDIA) lists the GPU. NVIDIA: the guided setup offers it (`dominara hardware` later), or run `scripts/setup-nvidia.sh` |
| 3 | The device handed to the container | `podman exec jellyfin ls -l /dev/dri` shows `renderD128` |
| 4 | Switched on **inside Jellyfin** | Dashboard, Playback, Transcoding. Then the transcode log says `h264_vaapi` or `h264_nvenc`, **not** `libx264` |

## 🧭 Your options

| You have | Use | Host packages | Status |
| --- | --- | --- | --- |
| **Intel integrated graphics** | VAAPI or QSV | `intel-media-va-driver` (5th gen Core and newer) | **Verified** |
| **AMD GPU or APU** | VAAPI | `mesa-va-drivers` | Untested (an AMD *processor* was verified; it has no graphics: see [Hardware Compatibility](Hardware-Compatibility)) |
| **NVIDIA GPU** | NVENC / NVDEC | NVIDIA driver, NVIDIA Container Toolkit, a CDI spec: all installed by `scripts/setup-nvidia.sh` | **Verified** on an RTX 3060 Ti (13 December 2026): the card is visible inside the Jellyfin container, an NVENC encode ran there, and 12 encodes ran at once with no session limit (about 7 real-time 1080p60 streams in all). Not verified: a transcode started from a real client |
| **Intel Arc** | VAAPI (iHD) | `intel-media-va-driver`, recent kernel | Untested |
| **Raspberry Pi, Rockchip, other ARM** | V4L2 / RKMPP | n/a | Not covered |
| **No GPU, or a virtual machine** | CPU transcoding | none | Verified: Jellyfin runs |

## 🖥️ Machines used in this project

| Machine | Graphics | Result |
| --- | --- | --- |
| HP EliteDesk 800 G4 Mini, Core i5-8500T (the real server) | Intel integrated (Intel lists UHD 630) | VAAPI works in the Jellyfin container **and** for Kodi on the host |
| Hyper-V test VM | None (a synthetic display only, no `renderD128`) | Software path; no GPU file |
| The Windows PC hosting the VM (Ryzen 7 5800X, NVIDIA RTX 3060 Ti) | A GPU, **but Hyper-V can't give it to a Linux VM** | Unusable here: "has a GPU" is not "can use it" |

Cheapest reliable choice when buying: a machine with an **Intel CPU that has integrated graphics**. (The Ryzen 5800X is a good CPU with *no* integrated graphics.)

> Terms like HuC, VAAPI and direct play are explained in the [Glossary](Glossary).

## 🔥 Keep it cool: low-power encoding and a transcode throttle

On my i5-8500T a single 1080p HEVC 10-bit stream transcoded for an Xbox pushed the chip to **94 to 100 °C**. The CPU was only about 40% busy: the heat came from the integrated GPU, which shares the chip and heatsink. Two things fixed most of it. Check what you have first:

```bash
sudo sh -c 'cat /sys/kernel/debug/dri/*/gt0/uc/huc_info'      # "status: RUNNING" means HuC is loaded
```

If it says disabled (the default on this CPU generation), load Intel's HuC firmware (it is already in `linux-firmware`), rebuild, and reboot when the server is idle and cool:

```bash
echo "options i915 enable_guc=2" | sudo tee /etc/modprobe.d/i915.conf && sudo update-initramfs -u && sudo reboot
```

Undo it with `sudo rm /etc/modprobe.d/i915.conf && sudo update-initramfs -u`. Then in Jellyfin (Dashboard, Playback, Transcoding) turn on **Enable Intel low-power H.264 hardware encoder** and **Throttle transcodes**. Prove it: a running transcode's command line shows `-low_power 1`.

**My result:** the same stream peaked at about **86 °C** instead of 96 to 100 °C, in short bursts. Lower the player's bitrate cap too (a 12 Mbit/s request is high for 1080p), and prefer direct play: a client that plays the file as it is makes no heat at all. Not every chip supports this; if the video fails after switching it on, switch it off again.

## 📺 Decoding on a screen: Kodi

Everything above is about *encoding* (a transcode). Playing a film on a screen **plugged into the box** is only *decoding*, which is far lighter: with Kodi the same graphics chip decodes H.264 while the CPU does almost nothing, and no transcode happens at all (Jellyfin reports `DirectStream`). Package temperature stayed at 66 to 69 °C over eight minutes. That is why playing on the box is the safest way to watch a file a client would otherwise have to transcode. See [Kodi TV box](Kodi-TV-Box).

## 📈 Watching the GPU

Intel load shows up in Grafana with no extra container: see [Monitoring](Monitoring). It is the quickest way to prove hardware transcoding is on
(busy jumps while a stream plays) or off (busy stays near 0% and the CPU temperature climbs).

## 🪤 Easily missed

- The integrated GPU is **disabled in the BIOS** when a graphics card is installed (common on desktop boards).
- No host driver: the container can't use a GPU the host can't drive.
- No device in the container: `scripts/bootstrap.sh` adds the Intel/AMD drop-in only when `/dev/dri/renderD128` exists (a missing device stops Jellyfin starting). Check `ls -l /dev/dri/renderD128`, and that `id` lists `render`.
- Rootless Podman drops your groups unless `GroupAdd=keep-groups` is set, so the device exists but is unreadable. Your user must also be in `render`.
- Hardware transcoding is **off by default** in Jellyfin.
- Ticking a codec your GPU can't decode makes the stream fail rather than fall back. Tick only what `vainfo` lists.
- Several GPUs: the device may be `renderD129`, not `128`.
- "It started" is not "it transcodes with the GPU". Prove it with the encode test and a real stream.

See [Jellyfin](Jellyfin), [Base Setup](Base-Setup) and [Hardware and Buying Guide](Hardware-and-Buying-Guide).
