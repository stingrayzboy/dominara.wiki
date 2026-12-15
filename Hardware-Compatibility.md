![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

# 🖥️ Hardware Compatibility

> [!NOTE]
> **Updated 13 December 2026.** Dominara is learned one kind of hardware at a time. "Verified" means it was run on that machine, and the line says what was checked. "Not tested" means exactly that: nothing was run.

| Hardware | Status | What was checked |
| --- | --- | --- |
| **Intel mini PC** (HP EliteDesk 800 G4 Mini, i5-8500T, UHD 630) | ✅ Verified | Everything: all modules, Intel hardware transcoding (VAAPI), Kodi on a screen, Grafana |
| **Virtual machine** (Hyper-V, no GPU) | ✅ Verified | The guided setup and every module, many times (this is where the tests run) |
| **AMD processor** (Ryzen 7 5800X, 16 threads, 16 GB) with **NVIDIA graphics** (RTX 3060 Ti), NVMe + SATA disks, Ubuntu 26.04 dual-booted with Windows | ✅ Verified up to the items below | Install of media, photos, files, monitoring, shared folders, web console and the TV box; the NVIDIA driver and container toolkit by one command (`scripts/setup-nvidia.sh`); Jellyfin sees the card and its NVENC encoder ran (12 encodes at once, about 7 live 1080p60 streams in all); Kodi draws on the card and starts NVIDIA's hardware decoder; NVMe and SATA health in Grafana; its own dashboard set (see this page) |
| **AMD graphics** (Radeon, or a Ryzen with graphics) | ⚠️ Not tested | The code path exists (VAAPI through `mesa-va-drivers`) but no such machine has been available |
| **Intel Arc**, **ARM boards** (Raspberry Pi), very old PCs | ⚠️ Not tested | Fixtures for the hardware probe only |

Not verified on **any** hardware yet: a film played from a real phone or TV app while the GPU transcodes it, 4K, HDR and HEVC through Kodi, a USB remote and HDMI-CEC, and two AI clients (Open WebUI and OpenCode) at the same time. Remote access sign-out, a reboot test of a wizard-built server and a first-time user are also still open (see the Roadmap in the wiki).

**AI:** local inference ran once on the AMD + NVIDIA machine (Ryzen 7 5800X, RTX 3060 Ti). There is no AI result for AMD graphics, Intel Arc or ARM. The modules, the two-session setup and the honest limits are on [Local AI](Local-AI).

## 🧠 What each kind of machine taught

**Intel mini PC (the first, and the default profile).** Intel graphics through VAAPI; Intel's low-power encoder (HuC) halves the heat of a transcode; the thermal-throttle counters exist; the Grafana dashboards were built here. These are never changed by support for another machine.

**AMD processor (Ryzen 7 5800X).** The temperature is only in `hwmon` as `k10temp`, with no thermal zone (the hardware probe used to read 0 degrees). There are no Intel throttle counters. The 5800X has **no integrated graphics**, so the card is the only GPU. It is dual-booted with Windows (Ubuntu's boot menu still lists Windows after the driver install). The 2.5 GbE port linked at 1 Gb/s (a 1 GbE switch).

**NVIDIA graphics (RTX 3060 Ti).** Ubuntu offers the `nvidia-driver-620-open` driver; Secure Boot was off. Podman cannot see the card until NVIDIA's container toolkit (not in Ubuntu's own archive) and a CDI description exist: **`scripts/setup-nvidia.sh`** does all of it, asks first and can be undone. Jellyfin ships with hardware acceleration **switched off**, so `scripts/jellyfin-hwaccel.sh` sets NVENC (only while it is still "none"). NVENC: no session limit at 12 simultaneous encodes, about 7 real-time 1080p60 streams in total. Kodi worked unchanged (the card draws it, NVIDIA's decoder starts).

**NVMe disk.** Its health is read with an admin command, so the SMART exporter needs one more permission than for SATA; `scripts/setup-smart.sh` finds NVMe and SATA disks and installs the exporter.

**A liquid cooler's pump** shows as a hardware fan; the NVIDIA dashboards graph it.

## 🧰 The guided setup does this for you
On a computer with an NVIDIA card or disks that report their health, the setup **offers** the extra steps on its review screen ("Also, because of this computer: ..."), each with a safe default and a plain reason. It asks first, a failing step never stops the modules you chose, and `--yes`, `--dry-run` and `--plain` only name them. A new driver needs a restart: the setup says so and remembers it, and the next time you run `dominara` (or `dominara repair`, or `dominara hardware`) it finishes by itself: Jellyfin gets the card, NVENC is switched on, the NVIDIA dashboards and the GPU numbers for Grafana are used. For a server that is already set up, run **`dominara hardware`**. An older setup that had wrongly told Jellyfin not to use the card is corrected, in the wizard's own settings only.

## 📊 Its own Grafana dashboards
A machine whose NVIDIA driver and container toolkit are ready gets a separate set of dashboards (`HOST_PROFILE=auto`): GPU busy, NVENC and NVDEC, power against the card's limit, temperature, fan, PCIe link, fans and pump, NVMe and SATA health, and a Logs row for NVIDIA driver errors, PCIe and machine-check faults, the network port and NVMe errors. Everything else keeps the original dashboards. See [Monitoring](Monitoring).

## ❓ Still to learn (it needs the hardware)
An AMD graphics card (VAAPI with `mesa-va-drivers`), AMD integrated graphics, Intel Arc, ARM boards, two different GPUs in one machine, HDR and 4K through Kodi, and a real phone or TV app playing a film while the GPU transcodes it. **Got one of these?** Run `dominara probe`, try `dominara`, and [tell us what happened](https://github.com/stingrayzboy/dominara/issues).
