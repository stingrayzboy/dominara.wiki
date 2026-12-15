![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-build.svg)

# 🖥️ Hardware: what it needs, what it can do

Dominara is designed for a used x86 mini PC and grows into whatever machine it is on. This page is the map: the constraints that actually bite, how acceleration changes them, what has been tested, and what to buy. Each part has its own page.

## 📐 What it needs

| | Minimum | Comfortable | Why |
| --- | --- | --- | --- |
| **CPU** | x86-64 | Intel with integrated graphics, or AMD/NVIDIA with a GPU | Hardware video encoding is the difference between a warm box and a hot one |
| **Memory** | 8 GB | 16 GB | Immich's machine-learning container and Nextcloud are the hungry parts; AI wants much more |
| **Storage** | One 256 GB SSD | 500 GB or more, plus a second drive | Media and photos fill a disk quickly; a second drive separates data from the OS |
| **Graphics** | Intel iGPU (verified) | Intel iGPU, or an NVIDIA card (also verified) | Jellyfin transcodes, Kodi decodes, and local AI runs on it |
| **Network** | Wired Ethernet | Wired Ethernet | Wi-Fi is a poor fit for a server; a bad cable looks like a slow server |
| **Power** | The adapter it came with | A small UPS | A power cut while a database writes is the likeliest way to lose data |

The `ai-server` module is the exception to "leave room for other services": by the owner's choice it has **no memory or CPU limit**, a 32k context and two parallel slots. Give AI a machine with headroom (the [Hardware and Buying Guide](Hardware-and-Buying-Guide) has the sizes).

## ⚠️ The constraints that actually bite

- **Memory.** Immich's machine learning plus Nextcloud plus the OS can fill 8 GB. AI is the biggest consumer of all: a 4-bit model is about 2.5 GB at 3B parameters, 6 GB at 8B, 10.5 GB at 14B, plus working memory for the context, and the context grows with every parallel request.
- **Disk.** The Ubuntu installer's default LVM layout leaves about half the disk unallocated. `scripts/preflight.sh` catches it; fix it with `lvextend` before installing anything.
- **Heat.** A mini PC's case and cooler are the real limit. A hardware transcode can take the chip to ~100 °C while CPU % looks low, because the GPU shares the die. Judge by temperature, not load.
- **VRAM.** An 8 GB card fits a 4B model with a large context only with a quantized KV cache; bigger models spill to the CPU and slow down. The AI hardware advice tells you what fits, as an estimate.
- **Virtual machines.** A GPU is usually not passed through to a VM, so a VM gets the software path only. "The machine has a GPU" is not "this VM can use it".

## ⚡ Acceleration: use the hardware you paid for

The single biggest lever is **direct play**: a client that plays the file as it is makes almost no work. When it cannot, a transcode is the difference between the CPU software-encoding (hot, slow, steals the CPU from every other service) and the GPU's video engine doing it (10-20x real time, far less heat). The same idea applies to AI: an NVIDIA card can run a model that a CPU would take minutes to answer.

That is why this project measures rather than assumes. "The container started" is not "the GPU is doing the work": Jellyfin silently falls back to the CPU if one of four things is missing. [Hardware Acceleration](Hardware-Acceleration) explains the four, per GPU vendor, with the tests that prove it.

## ✅ What has been tested

The honest matrix, with what each machine proved and what it did not, is on [Hardware Compatibility](Hardware-Compatibility). In short: an Intel mini PC (everything), a VM (everything pretend), and an AMD Ryzen + NVIDIA RTX machine (transcodes, AI inference once). AMD graphics, Intel Arc and ARM are untested.

## 🛒 What to buy

It depends on what you want to run: a media server, a photo/file server, an AI box, a TV box, or a travel box. The [Hardware and Buying Guide](Hardware-and-Buying-Guide) has a use case per row, plus what to check before paying.

## 🧪 Help test a machine

Dominara gets more reliable with every kind of machine it meets. If you have different hardware, your result (good or bad) is a real contribution: [Help test on your hardware](Help-Test-Hardware).
