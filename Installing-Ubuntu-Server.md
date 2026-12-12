![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-build.svg)

# 💿 Installing Ubuntu Server

> [!WARNING]
> **Watch the Storage screen.** The installer's default leaves **about half your disk unused** (30.47 GB of 60.95 GB on every fresh VM install so far: five of five). Edit `ubuntu-lv` and set its size to the maximum, or fix it afterwards in one command (below). **This is now a mandatory, automatic check:** `scripts/bootstrap.sh` runs `scripts/preflight.sh` first and refuses to install anything until all of the disk is usable.


> [!NOTE]
> **Verified:** my server runs Ubuntu Server 26.04.1 LTS. Other current LTS releases should work but
> I have not tried them. The installer's screens change between releases, so the steps below name what to choose, not where it sits. The half-disk behaviour in the storage step was observed on four fresh installs (the README's `lvextend` line fixed it each time, with the services running).

## 🧰 You need

A USB stick (8 GB or more), another computer, and the mini PC plugged into Ethernet.

## 🪜 Steps

1. **Download** the Ubuntu Server LTS ISO from ubuntu.com.
2. **Write it to the stick** with balenaEtcher or Rufus (or `dd` if you know it well).
3. **Boot from it.** Plug the stick into the mini PC and power on. Open the one-time boot menu
   (on HP machines this is usually F9; BIOS setup is usually F10). Pick the USB stick.
4. **In the installer:**
   - Choose the **minimal** Ubuntu Server install.
   - Tick **Install OpenSSH server**.
   - Set the hostname (mine is `homeserver`) and create your user.
   - **Storage: don't accept the default layout unchecked.** The guided LVM install leaves **about half the disk unallocated**: on two
     fresh 60 GB installs the root volume got 30.47 GB of a 60.95 GB volume group. Avoid it in the installer: on the *Storage configuration*
     screen, find the `ubuntu-lv` logical volume, choose **Edit**, set **Size** to the maximum offered, **Save**. That screen can't be
     automated, so verify after install (below).
5. **Reboot**, remove the stick, and log in from your other computer: `ssh <user>@<server-ip>`.

## 💽 Check the disk right after install

```bash
sudo vgs        # VFree should be 0 (or a few MB). Tens of GB free means the installer left the root volume small.
df -h /         # should show close to your whole disk
```

If space was left over, grow the root volume **while everything is running** (tested: 30 GB to 60 GB, no downtime):

```bash
sudo lvextend -r -l +100%FREE /dev/ubuntu-vg/ubuntu-lv
```

Do it before the services pull about 7 GB of container images.

### ✅ The mandatory storage check (`scripts/preflight.sh`)

You do not have to remember any of the above. After you clone the repo (Base Setup), run this once; it only reads, and changes nothing:

```bash
scripts/preflight.sh
```

`scripts/bootstrap.sh` runs it as its very first step and stops, having changed nothing, if it fails. It checks that **all of the server's storage is really available before anything is installed**:

| Check | Why it matters | A failing line tells you |
| --- | --- | --- |
| No space left unassigned in the LVM volume group | The installer's default leaves about half the disk unusable | `sudo lvextend -r -l +100%FREE /dev/ubuntu-vg/ubuntu-lv` |
| No unpartitioned space at the end of the disk | A bigger virtual or cloned disk is not used until its partition grows | `sudo growpart /dev/sda 3` (package `cloud-guest-utils`), then the line above |
| The filesystem fills its volume | The volume can be big while the filesystem on it is not | `sudo resize2fs <volume>` (or `xfs_growfs`) |
| Not mounted read-only | The kernel remounts a disk with errors read-only | look at `dmesg`, then reboot or fix the disk |
| At least 20 GB free | The images alone are about 7 GB, then your data | free space or add storage (`PREFLIGHT_MIN_FREE_GB=<gb>` lowers the bar) |
| Every drive in `/etc/fstab` is mounted | A missing drive turns its folder into an empty folder on the system disk, so data lands in the wrong place | check the cable and power, then `sudo mount <folder>` (a `nofail` drive only gets a note) |
| `~/homeserver` and `~/homelab` are writable folders, not links to a missing drive | The services keep their data there | `ls -l` the link |

Real output on a fresh VM that still had the half-empty disk:

```text
  ✘ only 10.4 GB free; the images and data need at least 20 GB
  ✘ 30.5 GB of the LVM volume group on /dev/sda3 is not assigned to any volume (the disk is bigger than the volume on it)
      Use all of it:  sudo lvextend -r -l +100%FREE /dev/mapper/ubuntu--vg-ubuntu--lv
3 problem(s) above. Fix them first, ...
```

Skipping the check on purpose (a disk that is deliberately split): `scripts/bootstrap.sh --skip-storage-check`. It prints a warning and is not recommended.

## ➡️ Right after

- In your router, create a **DHCP reservation** so the server keeps the same address.
- Copy your SSH key across (from your own computer): `ssh-copy-id <user>@<server-ip>`.

Then run the one-line installer from the [README](https://github.com/stingrayzboy/dominara#-install-in-one-line); the guided setup checks the disk before it installs anything and offers the fix if half of it is unused. More on what it does: [Base Setup](Base-Setup).
