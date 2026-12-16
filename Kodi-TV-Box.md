# 📺 Kodi TV box

Plug the mini PC into a TV or monitor and it comes up in **[Kodi](https://kodi.tv)**, full screen, as a launcher for your Jellyfin library. Unplug the screen and it goes back to being a quiet home server. It is **one box with two jobs that do not get in each other's way**.

![Kodi home screen with the Jellyfin library](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/kodi-library.png)
![Kodi playing a film from Jellyfin](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/kodi-playing.png)

> [!NOTE]
> **Also on NVIDIA graphics (13 December 2026):** on a Ryzen 7 5800X with an RTX 3060 Ti the TV box installed unchanged; Kodi drew on the card and started NVIDIA's hardware decoder. A film playing was not checked there.
>
> **Status: works on the real mini PC** (HP EliteDesk 800 G4 Mini, Intel UHD 630, a 1080p monitor, a USB keyboard and mouse). It is merged into the repository ([#1](https://github.com/stingrayzboy/dominara/pull/1), [#2](https://github.com/stingrayzboy/dominara/pull/2)). **Not tested yet:** 4K, HEVC and HDR on a 4K TV, the sound level on a TV, and a real USB remote (not bought yet). Every number on this page was measured on that one machine.

## 🧭 The two jobs, and how the box picks

![What is plugged in decides: server, server and TV together, or travel](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/modes.svg)

There is no switch and no setting. **What is plugged in decides what the box does**, and the two jobs can run **separately or together**:

- **Server job:** Jellyfin, Immich, Nextcloud, Grafana and Samba, reached from your phones and browsers over the network. This is always running.
- **TV job:** Kodi on the screen, playing the same Jellyfin library straight from the box. It needs **no network at all**.

| Situation | Plugged in | What you get |
| --- | --- | --- |
| **🏠 Server mode, no screen** (the normal state at home) | Ethernet only | The home server, exactly as before. Kodi waits quietly and uses almost nothing: no X server, no errors, no restarting |
| **🏠📺 Server and TV together** | Ethernet **and** a screen | Everything above **and** Kodi on the screen. Your devices keep streaming while Kodi plays |
| **🧳 Travel mode** | A TV by HDMI, **no Ethernet** | A set-top box. Kodi plays your whole library with no network. The server services still run, but nothing can reach them |

Plugging a screen in **at any time** starts Kodi within a few seconds (about 4 seconds measured; the monitor may need its own power button if it fell asleep). Unplugging it while Kodi runs does nothing. Plug in Ethernet whenever you like and the server job is back.

> [!NOTE]
> Server plus TV together was run (Ethernet and a monitor, autostart reboot, all 13 containers healthy, Kodi up). **Not tested:** other devices streaming while Kodi plays at the same time. Kodi decodes on the Intel graphics chip and uses little CPU, so it should be fine, but that has not been measured.

## ⏱️ How long things take (measured on the real PC)

| Case | Result |
| --- | --- |
| Normal boot, Ethernet in, screen in | Kodi's service starts 11.8 s after power-on of the OS, Jellyfin answers at 17 s, **Kodi on screen about 20 s after boot**. Whole machine boots in about 29 s including 16 s of firmware |
| Boot with **no Ethernet** (travel) | Kodi's service starts at **22 s** and Jellyfin at 28 s. Without the fix below it was **128 s** |
| Boot with no screen (home) | Kodi waits. The console stays on tty1 as usual. All 13 containers healthy |
| Screen plugged in later | Kodi running **1 to 4 seconds** after the box sees the screen |
| Sound, subtitles, seeking | All work. See "Things to know" for the sound level |

### 🔧 The two-minute wait that was found and fixed
With no network cable, Ubuntu waited the full **2 minutes** for "network online" before it would start the user sessions. That delayed **Jellyfin, the containers and Kodi alike**, and it already happened to this server whenever it booted without a cable. `scripts/setup-kodi.sh` now caps that wait at **15 seconds** (one small file; `--undo` removes it). With the cable in nothing changes (the wait takes under a second).

## 💰 What it costs (real PC)

| Resource | Cost |
| --- | --- |
| **Memory** | about **340 MB** while playing (Kodi about 250 MB, X server about 90 MB); the machine went from 2.2 GB to 2.5 GB used, with 4.5 GB still available |
| **CPU while playing 1080p H.264** | Kodi about **12% of one core**; the whole machine about 92% idle |
| **Hardware decoding** | **Confirmed**: Kodi's Process Info says `ff-h264-vaapi`; the graphics chip stays at its idle clock |
| **Heat while playing** | package temperature **66 to 69 °C** over 8 minutes (about 5 above idle; the chip's limit is 100) |
| **Disk** | about 290 MB of programs (160 packages) plus a small Kodi profile |
| **Network ports** | **none opened** by Kodi: WS-Discovery, Zeroconf and the EventServer are switched off |

> [!NOTE]
> **The server's own start-up burst** is not from Kodi: with all 13 containers starting at once and turbo on, the package temperature peaks near **90 °C for a few seconds** about 45 s after boot, then settles to about 69 °C. It happens with Kodi stopped too. Worth remembering if the fan is loud at power-on.

## 🎮 Controls
- **USB keyboard and mouse:** both work. The mouse is never required: a pointer appears when it moves and the arrow keys keep working.
- **USB remote** (a 2.4 GHz receiver that looks like a keyboard): arrows, OK, Back, Home, Play/Pause, Stop, Previous/Next and Volume work with Kodi's own defaults. Only Rewind and Fast-forward were changed, to skip instead of playing at 2x. **Not tested with a real remote yet.**
- **The TV's own remote (HDMI-CEC): maybe, untested.** The TV sends its remote's buttons back down the HDMI cable and Kodi reads them as key presses. That only works if the cable path carries CEC, which many DisplayPort-to-HDMI adapters do not, and some hotel TVs switch it off. Test it once the TV is connected and its CEC feature is on (Anynet+, Bravia Sync, Simplink...): `ls /dev/cec*` on the box, then try the arrows and OK on the TV remote. If there is no `/dev/cec0`, a USB CEC adapter (the Pulse-Eight one is the usual choice) is the fix. Treat CEC as a bonus: a USB keyboard or remote is the dependable control.
- **Debug mode, no other device needed:** plug in a keyboard and press **Ctrl+Alt+T**. You get a login prompt on a text console; log in as yourself. **Ctrl+Alt+F7** returns to Kodi (or `sudo chvt 7`; `sudo systemctl restart kodi-appliance` starts Kodi fresh).

## 🛠️ Set it up
On the server:
```bash
dominara add settop      # installs Kodi; it starts now and at every boot
dominara remove settop   # take it away again (Jellyfin is never touched)
```
(`dominara add settop` runs `scripts/setup-kodi.sh`; the script still works on its own, with `--undo`.) The guided setup installs only Kodi's own packages: no extra tools such as `evtest` or `vainfo`.
Then connect Kodi to Jellyfin **once**, with a keyboard and mouse. The exact clicks and screenshots are in [`docs/KODI_APPLIANCE.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/KODI_APPLIANCE.md). In short:
1. First run asks about two add-ons: **Yes** to "Kodi Jellyfin Addons", **No** to "Spectrum".
2. Wait about a minute, then **Add-ons → Install from repository → Kodi Jellyfin Addons** and install **Jellyfin** (not JellyCon). It needs internet that one time.
3. Choose **Manually add server** and type **`127.0.0.1:8096`** (never the network address, which will not exist when you travel). Sign in, pick **Add-on** mode and tick **All** libraries.
4. **Settings → System → Audio:** choose the monitor's **HDMI** output and set channels to **2.0**.

## ⚠️ Things to know
- **Sound level.** The monitor reports plain 2-channel sound, so 5.1 is wrong for it (dialogue goes missing). With stereo and the downmix settings right, this particular monitor's small speakers were still quiet at full Kodi volume, so it needed a boost. That is likely the monitor, not Kodi: **check on a TV**, and avoid big amplification (60 dB can distort or damage speakers).
- **HDMI audio is not the default.** Kodi starts on a device that gives no sound; pick the HDMI output once.
- **The monitor may show "no signal"** after being unplugged, until you press its power button. The box is already sending the picture.
- **New films** added to Jellyfin need a Kodi sync before they appear on the TV. Restarting Kodi does it. Check before you travel.
- **Fan noise** while playing was not reported as a problem, but it is the one thing only your ears can measure.

## ❓ Not tested yet
4K, HEVC and HDR (the chip advertises HEVC Main10 decode, nothing was played), the sound level on a TV, a real USB remote and its air-mouse mode, the TV's own remote over HDMI-CEC, and other devices streaming while Kodi plays. The step-by-step evidence is in [`docs/KODI_HARDWARE_CHECKS.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/KODI_HARDWARE_CHECKS.md).

## settop commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec settop --help
dominara exec settop display
dominara exec settop check
```

`dominara exec settop display` reports DRM connectors; `audio` lists ALSA devices.
`check` checks the Kodi unit, connected display and Jellyfin endpoint.
`restart` restarts the appliance without restarting Jellyfin.

**Command reference.** Add one entry below after `dominara exec settop`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `display` | list DRM connectors and their current state |
| `audio` | list available ALSA playback devices |
| `check` | check Kodi, the attached display and the Jellyfin endpoint |
| `status` | Inspect systemd state. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |
| `start \| stop \| restart [--dry-run]` | Preview affected services with --dry-run. Applying requires typed confirmation and can interrupt users. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)
