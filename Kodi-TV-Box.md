# 📺 Kodi TV box (experimental)

> [!WARNING]
> **Experimental.** This is a proof of concept that has only been run on a **virtual machine**. The code is on a branch in an open **pull request** ([#1](https://github.com/stingrayzboy/homeserver/pull/1)) awaiting review, not in the main repository yet. Hardware video decoding, HDMI audio and a real remote have **not** been tested.

Plug the mini PC into a TV or monitor and it comes up in **[Kodi](https://kodi.tv)**, full screen, as a launcher for your Jellyfin library. It is meant for **HDMI only, with no Ethernet or Wi-Fi**: Kodi reads Jellyfin on `127.0.0.1`, and the library is copied into Kodi's own database, so nothing needs a network. Jellyfin is not changed.

![Kodi home screen with the Jellyfin library](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/kodi-library.png)
![Kodi playing a film from Jellyfin](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/kodi-playing.png)

## 💰 What it costs

Measured on the test VM (7.4 GB RAM, 8 virtual CPUs) with Kodi on the home screen and everything else already running:

| Resource | Cost | For scale |
| --- | --- | --- |
| **Memory** | about **510 MB** (Kodi 391 MB, X server 94 MB) | about 7% of the VM's RAM; the same size as one Immich service (448 MB) |
| **CPU, idle** | about **2 to 4%** of the machine | the VM was 96 to 99% idle |
| **Disk** | about **290 MB** of programs (160 packages) plus 25 MB of Kodi settings | the library itself is only small database entries |
| **Boot** | about **6 seconds** added; Kodi was on screen about 11 seconds after the kernel started | |
| **Network** | **no new ports open** | Kodi's WS-Discovery, Zeroconf and EventServer are switched off |
| **Background** | one new service | plus a short script at start that waits for Jellyfin and exits |

**Read this with care.**
- *Idle only.* The VM has no graphics chip, so playing a video uses the CPU (software decoding) and costs much more. On the real mini PC the Intel graphics should do that work; **not measured yet**.
- *Memory is the number to watch.* The real server has 8 GB and already runs Immich, Nextcloud, Jellyfin and Grafana. About half a gigabyte more is fine, but there is not much spare.
- The "47%" that `ps` shows for Kodi is an average since it started, including start-up. Use the idle figure above.

## 🎮 How you use it
- **USB remote** (a 2.4 GHz receiver that looks like a keyboard): arrows, OK, Back, Home, Play/Pause, Stop, Previous/Next, Volume work with Kodi's own defaults. Only Rewind and Fast-forward were changed, from "play at 2x" to "skip".
- **USB keyboard and mouse:** both work. The mouse is never required: a pointer appears when it moves, and the arrows keep working.
- **Debug mode, no other device needed:** plug in a keyboard and press **Ctrl+Alt+T** for a login prompt and a terminal. **Ctrl+Alt+F7** returns to Kodi (or `sudo chvt 7`; `sudo systemctl restart kodi-appliance` starts Kodi fresh).

- **No monitor at home, or one plugged in later:** the service just waits quietly until a screen is connected, then starts Kodi within a few seconds. No errors, no restarting. (Tested with a stand-in connector on the VM, not a real monitor yet.)

## 🛠️ Set it up
```bash
git fetch && git switch feat/kodi-appliance     # until the pull request is merged
scripts/setup-kodi.sh                           # Kodi starts now and at every boot
scripts/setup-kodi.sh --undo                    # take it away again
```
Then connect Kodi to Jellyfin once (screenshots and the exact steps are in [`docs/KODI_APPLIANCE.md`](https://github.com/stingrayzboy/homeserver/blob/feat/kodi-appliance/docs/KODI_APPLIANCE.md) on the branch). It needs internet that one time, to download the Jellyfin add-on.

## ❓ Not tested yet
Hardware decoding (VA-API), HDMI audio, 4K and HDR, your real remote's key codes and air-mouse mode, a boot with no network at all, and Ctrl+Alt+T on real hardware. See the [pull request](https://github.com/stingrayzboy/homeserver/pull/1) for the full list.
