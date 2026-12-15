![What was tested](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-results.svg)

# 🧪 Help test on your hardware

Dominara learns **one kind of hardware at a time**. The hardware probe is tested against saved copies of real machines (21 of them today), and every one was contributed by someone running the probe on that machine. Your machine can be the next one.

You do not need to write code. There are three ways to help, from lightest to most useful.

## 1️⃣ Just tell us (an issue)

If you ran Dominara, or tried to, and something did not behave, [open an issue](https://github.com/stingrayzboy/dominara/issues) with:

- The machine: make/model, CPU, RAM, GPU (and VRAM), disk, virtual machine or not.
- The OS: `lsb_release -d` and the Podman version (`podman --version`).
- What you ran, what you expected, and what happened.
- The output of `dominara probe --report` and, for AI, `dominara probe --ai`.
- Logs if a service failed: `journalctl --user -u <name> -n 100` and `podman logs <name>`.

**Never paste a password or a token.** Redact env files and addresses if you like.

## 2️⃣ Save your machine for the probe tests (a PR)

This is the most valuable contribution: a fixture is a real machine the rules can be tested against forever. All of this is in [CONTRIBUTING](https://github.com/stingrayzboy/dominara/blob/main/CONTRIBUTING.md#where-a-change-goes); the short version:

1. Make a folder `tests/fixtures/machines/<your-machine-name>/`.
2. Copy into `root/` what the probe reads: `proc/cpuinfo`, `proc/meminfo`, `sys/class/thermal/thermal_zone0/temp`, and an empty `dev/dri/renderD128` **only if** your machine has that device.
3. Save the commands' output next to it: `lspci -nn` as `lspci.txt`, `ss -ltnH` as `ss.txt`, `ip -o link` as `ip-link.txt`, `df -Pk /` as `df.txt`, `uname -m` as `uname-m.txt`, `systemd-detect-virt` as `virt.txt`.
4. Add a test in `tests/probe.test.sh` for what your machine should make the probe decide (a new rule always needs a new fixture).
5. Run `tests/run.sh probe` on a **throwaway Linux VM**, then open a pull request.

Sanitize first: the fixture is committed to a public repo. Check the copied files for serial numbers, hostnames, MAC addresses or anything personal.

## 3️⃣ Try a whole module (a report in the PR)

If you have an AMD graphics card, an Intel Arc, an ARM board, a second GPU, a Wi-Fi-only laptop or anything else not in the [Hardware Compatibility](Hardware-Compatibility) table, installing a module and reporting what happened is exactly what the project needs. Use a machine you can reset, and include in the pull request or issue:

- What you installed and the commands you ran.
- What worked: the web page, a real playback, a real transcode, AI inference, Kodi on a screen.
- What did **not** work, with the log line.
- What you could **not** check (a phone, a TV, a second user) - that is a gift, not a failure.

## 📋 The honest-results format

```markdown
## Machine
HP EliteDesk 800 G4 Mini, i5-8500T, 8 GB, Intel UHD 630, wired, Ubuntu 26.04

## What I ran
- tests/run.sh: 805 passed, 0 failed, 2 skipped (on a clean VM)
- dominant: installed media + photos, played a film from the browser

## What worked
- Jellyfin page, Immich backup from the phone app

## What did NOT work
- Hardware transcode fell back to the CPU: vainfo showed no driver

## What I could NOT check
- Kodi on a TV (no screen), 4K
```

## 🏷️ What "verified" means

| Label | Meaning |
| --- | --- |
| ✅ **Verified** | It was run on that machine, and the page says what was checked. |
| 🟡 **Works with a gap** | It ran, but something was not covered. |
| ⚠️ **Not tested** | Exactly that: nothing was run. Not a failure, an open invitation. |

A row stays open until it has been run. "Built" is not "tested", and a green `podman ps` is not a working feature.

## 🚫 What we cannot use

- Results from a machine you do not own or may not test.
- Fixtures with personal data or secrets in them.
- "It works" with no evidence: the log line or the number is what makes it a result.

Start with [Hardware Compatibility](Hardware-Compatibility) and [Hardware Acceleration](Hardware-Acceleration). The full contribution rules are in [CONTRIBUTING](https://github.com/stingrayzboy/dominara/blob/main/CONTRIBUTING.md).
