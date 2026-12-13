![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-services.svg)

# 🎬 Jellyfin

> [!NOTE]
> **Verified on the real server (8 December 2026):** running `12.4.0`, setup wizard done, the container reports healthy and answers `/health`.
> Played from an Xbox and from **Kodi on the same box** (see [Kodi TV box](Kodi-TV-Box)). Hardware video decode and encode on the
> Intel graphics both work. **Verified (13 December 2026):** an NVIDIA RTX 3060 Ti: the guided setup gives Jellyfin the card and switches NVENC on, and an NVENC encode ran inside the container. **Not verified:** a transcode started from a real client, and every AMD graphics path. Docs: https://jellyfin.org/docs/

## 👋 What it is

A media server for your own movies, TV and music, with apps for phones, TVs, consoles and browsers. It is also what the Kodi TV box plays from.

## ⚙️ How it is set up

| | |
| --- | --- |
| Image | `ghcr.io/jellyfin/jellyfin:12.4` (the unit follows the `12.4` tag) |
| Port | 8096, plus UDP 7359 so apps on the LAN can find the server. Published from the container's own network, not the host's |
| Media | `~/homeserver/media/{movies,tv,music,homevideos}` |
| Config and cache | `~/homeserver/jellyfin/{config,cache}` (about 490 MB and 100 MB on my server) |
| GPU | `scripts/bootstrap.sh` adds the Intel/AMD drop-in when `/dev/dri/renderD128` exists, and your user must be in the `render` group (`sudo usermod -aG render,video $USER`, then reboot). See [Hardware Acceleration](Hardware-Acceleration) |
| Network | Its own network: ports 8096 and UDP 7359 published. Quirk: `localhost:8096` on the server itself fails (IPv6 is off in Jellyfin's `network.xml`); use `127.0.0.1:8096`. See the [Network Audit](Network-Audit) |
| Updates | The unit is labelled for weekly auto-update with a roll-back if the new image is not healthy, but **the timer is off and no update has ever run**. Update by hand: [Updating and Rollback](Updating-and-Rollback) |

## 🧩 Machine-specific settings (drop-ins)

Your server's address and any GPU go in `~/.config/containers/systemd/jellyfin.container.d/`, copied from
`host/quadlet-overrides.example/jellyfin.container.d/` in the repo: `10-local.conf` (the address, always) and **at most one**
`20-gpu-*.conf.example` renamed to `20-gpu.conf`. `scripts/deploy.sh` never touches that folder. Drop-ins add to list settings, so never
repeat a line that is in the base unit. **A GPU file on a machine without the device stops Jellyfin from starting**, so copy one only when
`ls /dev/dri` shows `renderD128` (or `nvidia-smi` works). Tested on a VM with no GPU: Jellyfin starts and answers.

## 🚀 First run

1. Open `http://<server-ip>:8096` and finish the wizard. In the address drop-in (`10-local.conf`) keep the `:8096`, or apps that discover the server on your network get an address with no port.
2. Add libraries: Movies to `/media/movies`, TV to `/media/tv`, Music to `/media/music`.
3. Name files the way Jellyfin expects (for example `Movies/Film Name (2020)/Film Name (2020).mkv`). Its documentation lists the rules for TV and music.
4. Install the Jellyfin app on your TV or phone and sign in.

## 🎞️ Direct play, direct stream, transcode

How the video reaches the screen matters more for heat than for quality:

| Mode | What happens | Cost on this box |
| --- | --- | --- |
| **Direct play / direct stream** | The file is sent as it is | Almost nothing. This is what Kodi gets: Jellyfin reports `DirectStream`, no transcode |
| **Transcode** | Jellyfin converts the video because the app cannot play it | Heavy. On the Intel graphics it is fast, but it is the one job that has pushed this box to 94 to 100 °C |

The Xbox Jellyfin app asked for HEVC 10-bit to H.264 transcodes, which is what caused the heat. The fixes, in order: **play on a device that direct-plays the file** (Kodi does), lower the bitrate the app asks for, and turn on Intel's low-power encoding (the HuC firmware), which brought the same stream from 96 to 100 °C to about 86 °C. Jellyfin's "Throttle transcodes" setting did **not** slow it in my test. The full story and the commands are in [Hardware Acceleration](Hardware-Acceleration).

> [!TIP]
> Stopping or restarting Jellyfin while someone is watching interrupts their stream. Check who is playing first.

Related: [Samba Shares](Samba-Shares) puts files in the same folders; [Kodi TV box](Kodi-TV-Box) plays them on a TV; [Troubleshooting](Troubleshooting).

## 🧩 Add or remove it

```bash
dominara add media       # installs Jellyfin and nothing else you did not choose
dominara remove media    # takes it away; your data is kept unless you say otherwise
```
