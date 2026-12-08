![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-build.svg)

# 💿 Installing Ubuntu Server

> [!WARNING]
> **Watch the Storage screen.** The installer's default leaves **about half your disk unused** (30.47 GB of 60.95 GB on every fresh VM install so far: four of four). Edit `ubuntu-lv` and set its size to the maximum, or fix it afterwards in one command (below).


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

## ➡️ Right after

- In your router, create a **DHCP reservation** so the server keeps the same address.
- Copy your SSH key across (from your own computer): `ssh-copy-id <user>@<server-ip>`.

Next: [Base Setup](Base-Setup).
