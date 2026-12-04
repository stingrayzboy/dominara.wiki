![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-services.svg)

# 🎬 Jellyfin

> [!NOTE]
> **Verified:** running, `12.4.0`, setup wizard complete, the container reports healthy. **Not
> verified:** hardware transcoding. Docs: https://jellyfin.org/docs/

## 👋 What it is

A media server for your own movies, TV and music, with apps for phones, TVs and browsers.

## ⚙️ How it is set up

| | |
| --- | --- |
| Port | 8096, plus UDP 7359 so apps on the LAN can find the server. Published from the container's own network, not the host's |
| Media | `~/homeserver/media/{movies,tv,music,homevideos}` |
| Config and cache | `~/homeserver/jellyfin/{config,cache}` |
| GPU | `scripts/bootstrap.sh` adds the Intel/AMD drop-in when `/dev/dri/renderD128` exists, and your user must be in the `render` group (`sudo usermod -aG render,video $USER`, then reboot). See the drop-in (below). On my server a real hardware H.264 encode ran inside the container after the change |
| Network | Its own network: ports 8096 and UDP 7359 published. Quirk: `localhost:8096` on the server itself fails; see the [Network Audit](Network-Audit) |
| Updates | The unit follows the `12.4` tag and is labelled for weekly auto-update, meant to roll back if the new image is not healthy. **The label is live on my server and `podman auto-update --dry-run` sees it, but the timer is off and no update has ever run.** |

## 🧩 Machine-specific settings (drop-ins)

Your server's address and any GPU go in `~/.config/containers/systemd/jellyfin.container.d/`, copied from
`host/quadlet-overrides.example/jellyfin.container.d/` in the repo: `10-local.conf` (the address, always) and **at most one**
`20-gpu-*.conf.example` renamed to `20-gpu.conf`. `scripts/deploy.sh` never touches that folder. Drop-ins add to list settings, so never
repeat a line that is in the base unit. **A GPU file on a machine without the device stops Jellyfin from starting**, so copy one only when
`ls /dev/dri` shows `renderD128` (or `nvidia-smi` works). Tested on a VM with no GPU: Jellyfin starts and answers.

## 🚀 First run

1. Open `http://<server-ip>:8096` and finish the wizard. In the address drop-in (`10-local.conf`) keep the `:8096`, or apps that discover the server on your network get an address with no port.
2. Add libraries: Movies to `/media/movies`, TV to `/media/tv`, Music to `/media/music`.
3. Name files the way Jellyfin expects (for example `Movies/Film Name (2020)/Film Name (2020).mkv`).
   Its documentation lists the rules for TV and music.
4. Install the Jellyfin app on your TV or phone and sign in.

## 🎞️ Hardware transcoding

Optional, off by default, and easy to get half right: Jellyfin silently falls back to the CPU. The full guide is
[Hardware Acceleration](Hardware-Acceleration). Verified on my server: Intel graphics, a hardware encode inside the container. Not verified: a
transcode requested by a real client, and every AMD and NVIDIA path.

Related: [Samba Shares](Samba-Shares) puts files in the same folders; [Troubleshooting](Troubleshooting).
