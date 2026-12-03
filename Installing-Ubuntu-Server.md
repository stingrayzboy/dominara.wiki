# Installing Ubuntu Server

> **Verified:** my server runs Ubuntu Server 26.04.1 LTS. Other current LTS releases should work but
> I have not tried them. The installer screens are described from memory of the standard flow.

## You need

A USB stick (8 GB or more), another computer, and the mini PC plugged into Ethernet.

## Steps

1. **Download** the Ubuntu Server LTS ISO from ubuntu.com.
2. **Write it to the stick** with balenaEtcher or Rufus (or `dd` if you know it well).
3. **Boot from it.** Plug the stick into the mini PC and power on. Open the one-time boot menu
   (on HP machines this is usually F9; BIOS setup is usually F10). Pick the USB stick.
4. **In the installer:**
   - Choose the **minimal** Ubuntu Server install.
   - Tick **Install OpenSSH server**.
   - Set the hostname (mine is `homeserver`) and create your user.
   - **Storage:** the guided LVM layout works, **but check how much of the disk it used.** My HP got the whole disk; a fresh 60 GB VM got 30 GB. After install run `sudo vgs`. If it shows free space, grow the volume while running: `sudo lvextend -r -l +100%FREE /dev/ubuntu-vg/ubuntu-lv` (tested: 30 GB to 60 GB, no downtime).
5. **Reboot**, remove the stick, and log in from your other computer: `ssh <user>@<server-ip>`.

## Right after

- In your router, create a **DHCP reservation** so the server keeps the same address.
- Copy your SSH key across (from your own computer): `ssh-copy-id <user>@<server-ip>`.

Next: [Base Setup](Base-Setup).
