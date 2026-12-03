# Jellyfin

> **Verified:** running, `12.4.0`, setup wizard complete, the container reports healthy. **Not
> verified:** hardware transcoding. Docs: https://jellyfin.org/docs/

## What it is

A media server for your own movies, TV and music, with apps for phones, TVs and browsers.

## How it is set up

| | |
| --- | --- |
| Port | 8096 (host network) |
| Media | `~/homeserver/media/{movies,tv,music,homevideos}` |
| Config and cache | `~/homeserver/jellyfin/{config,cache}` |
| GPU | Not in the tracked unit. If you have an Intel GPU, add `/dev/dri/renderD128` through a drop-in (below). On my server a real hardware H.264 encode ran inside the container after the change |
| Network | Its own network: ports 8096 and UDP 7359 published. Quirk: `localhost:8096` on the server itself fails; see the [Network Audit](Network-Audit) |
| Updates | The repo floats Jellyfin on the `12.4` tag and updates it weekly, rolling back if the new image is not healthy. Not yet applied to my live server. |

## Machine-specific settings (a drop-in)

The server's address and the GPU are set in `~/.config/containers/systemd/jellyfin.container.d/10-local.conf`, copied from
`host/quadlet-overrides.example/` in the repo. `scripts/deploy.sh` never touches it. Delete the two GPU lines if
`ls /dev/dri` shows no `renderD128`, or Jellyfin won't start. Drop-ins add to list settings, so never repeat a line that is in
the base unit. Tested on a VM with no GPU: Jellyfin starts and answers.

## First run

1. Open `http://<server-ip>:8096` and finish the wizard.
2. Add libraries: Movies to `/media/movies`, TV to `/media/tv`, Music to `/media/music`.
3. Name files the way Jellyfin expects (for example `Movies/Film Name (2020)/Film Name (2020).mkv`).
   Its documentation lists the rules for TV and music.
4. Install the Jellyfin app on your TV or phone and sign in.

## Hardware transcoding

Only needed when a device can't play a file as is. In Jellyfin: Dashboard, Playback, then pick
VAAPI or Quick Sync and the device `/dev/dri/renderD128`. If the container won't start, the device
may not exist on your machine: check `ls /dev/dri`, and remove the `AddDevice=` line if you have no
Intel GPU. I have not tested transcoding on my server.

Related: [Samba Shares](Samba-Shares) puts files in the same folders; [Troubleshooting](Troubleshooting).
