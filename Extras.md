![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-operate.svg)

# ➕ Extras

Everything here is optional. **Kodi, Cockpit, Tailscale and backups are now modules**: `dominara add settop`, `console`, `remote` and `backup`, no manual steps. **Local AI has its own page and two modules**: `dominara add ai-server` and `dominara add ai-client` (see [Local AI](Local-AI)). What is left on this page are the extras with no module (hardware transcoding, boot wait, SMART, GPU graphs, SSH keys); run those blocks on the server from `~/homeserver-config`. (Blocks checked on the real server or a clean VM, December 2026.)

## 🎞️ Hardware transcoding

`scripts/bootstrap.sh` already lets Jellyfin use an Intel or AMD GPU it finds (and an NVIDIA card once `scripts/setup-nvidia.sh` has been run), **if your user is in the `render` group** (the guided setup adds your user to the groups it needs; reboot once). Then switch it on **inside Jellyfin**: Dashboard, Playback, Transcoding, VAAPI. Prove it works with the [hardware guide](https://github.com/stingrayzboy/dominara/blob/main/docs/HARDWARE_ACCELERATION.md). NVIDIA needs extra setup there.

## 📺 A TV box (Kodi)

Turns the same machine into a set-top box: plug in a TV or monitor and it comes up in Kodi, playing your Jellyfin library with no network. Own page, with timings, the three modes (server, server plus TV, travel) and every caveat: **[Kodi TV box](Kodi-TV-Box)**.

```bash
dominara add settop              # installs it; Kodi starts now and at every boot
dominara remove settop           # take it away again
```

## ⏱️ Boot without waiting for a network cable

Without a cable, Ubuntu waits **2 full minutes** for "network online", which also delays Jellyfin and the other containers (measured on my server: Jellyfin at 128 s instead of 28 s). `scripts/setup-kodi.sh` installs this fix, but it helps any server that is sometimes booted offline. It only puts a time limit on that one wait; a normal boot with the cable in still passes it in under a second.

```bash
sudo install -d /etc/systemd/system/systemd-networkd-wait-online.service.d
sudo install -m 644 host/kodi/networkd-wait-online.conf /etc/systemd/system/systemd-networkd-wait-online.service.d/10-short-wait.conf
sudo systemctl daemon-reload
```

It sets `TimeoutStartSec=15` and `KillSignal=SIGKILL` and **leaves the command alone** on purpose: netplan already tells it to wait for the real Ethernet port only. (My first version replaced the command and would have made a normal boot wait the full 15 seconds for the Wi-Fi interface; I caught that by reading the effective command.) The log then shows "Failed to start Wait for Network to be Online" after 15 s: expected and harmless. Undo: delete that file and `daemon-reload`.

## 💽 Disk health (SMART)

Real hardware only; skip in a VM. Use the disk's permanent name, never `sda`: the letters swap when you plug in a USB drive.

```bash
DISK=$(ls /dev/disk/by-id | grep -E '^ata-' | grep -v -- -part | head -1); echo "using: $DISK"   # a SATA disk: check the name looks right
sudo install -m 644 host/smartd.conf.example /etc/smartd.conf
sudo install -D -m 644 host/system/smartctl-exporter.container /etc/containers/systemd/smartctl-exporter.container
sudo sed -i "s/YOUR_DISK/$DISK/g" /etc/smartd.conf /etc/containers/systemd/smartctl-exporter.container
sudo systemctl enable --now smartmontools && sudo systemctl daemon-reload && sudo systemctl start smartctl-exporter
```

An **NVMe** disk (`nvme-...` in that list) needs `-d nvme` in `/etc/smartd.conf` and no `;sat` in the exporter unit: see `AGENTS.md`. `smartd` only mails `root`, so nothing alerts you yet. On my server the exporter reads the disk by its permanent name and reports healthy (SMART status passed, about 43 °C).

## 📈 GPU and heat graphs in Grafana

Intel graphics or an NVIDIA card for the GPU part; the heat part works on any Intel or AMD machine.

```bash
mkdir -p ~/.config/systemd/user
install -m 755 monitoring/gpu-metrics.sh ~/homelab/monitoring/gpu-metrics.sh
cp systemd-user/gpu-metrics.{service,timer} ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now gpu-metrics.timer
```

## 🖥️ A web console (Cockpit)

Graphs, logs, services, storage health, updates, a terminal and your containers, on port **9091** (9090 is Prometheus's). The port setting goes in **before** the package. Then open `https://<server-ip>:9091` and sign in with your server user. It can run commands as root: keep it on your LAN and Tailscale, never forward it on your router.

```bash
dominara add console      # installs Cockpit on port 9091 and starts it
dominara remove console   # takes it away again
```

By hand (what the module does): put the port setting in `/etc/systemd/system/cockpit.socket.d/listen.conf` and `/etc/cockpit/cockpit.conf` from `host/system/` **before** installing `cockpit cockpit-podman cockpit-storaged cockpit-packagekit`, then `sudo systemctl enable --now cockpit.socket` and `systemctl --user enable --now podman.socket`.

Only if your firewall is on (`sudo ufw status` says `active`; a stock Ubuntu Server has it off):

```bash
sudo ufw allow from 192.168.1.0/24 to any port 9091 proto tcp     # your own LAN range
sudo ufw allow in on tailscale0 to any port 9091 proto tcp        # and Tailscale, if you use it
```

**Cockpit says "Cannot refresh cache whilst offline" on the Updates page?** It asks NetworkManager whether you are online, but a stock Ubuntu Server uses another service for the wired port, so the answer is "no". Your updates still work (`unattended-upgrades`, or `sudo apt update && sudo apt upgrade`); only the page complains. To silence it, give NetworkManager a harmless fake connection:

```bash
printf '[keyfile]\nunmanaged-devices=*,except:type:wifi,except:type:gsm,except:type:cdma,except:type:dummy\n' | sudo tee /etc/NetworkManager/conf.d/20-allow-dummy.conf >/dev/null
sudo nmcli con add type dummy con-name fake ifname fake0 ip4 1.2.3.4/24 gw4 1.2.3.1
sudo systemctl restart NetworkManager && sleep 3 && sudo nmcli con up fake && sudo systemctl restart packagekit
```

It opens no port and carries no traffic (a spare low-priority route, so your real connection wins). Undo: `sudo nmcli con delete fake && sudo rm /etc/NetworkManager/conf.d/20-allow-dummy.conf && sudo systemctl restart NetworkManager`. Cosmetic: skip it if you do not use that page.

**Security note:** a stock Ubuntu Server has **no firewall on**, and Cockpit listens on every network interface, so only your router keeps it private. Never forward port 9091, use a strong password, and stop it when you do not need it (`sudo systemctl disable --now cockpit.socket`; back on with `enable --now`).

Start and stop your services from Cockpit's **Services** page (switch to "User"), not from the Podman page: they restart themselves.

## 🌍 Remote access (Tailscale)

Run `dominara add remote` (it installs Tailscale and shows a QR code to sign in from your phone), and put the app on your laptop too. See [Remote Access with Tailscale](Remote-Access-with-Tailscale). **Nextcloud only reads its address list on first install**, so to open it by the Tailscale name, add that name:

```bash
podman exec -u www-data nextcloud php occ config:system:get trusted_domains                       # the current list
podman exec -u www-data nextcloud php occ config:system:set trusted_domains 3 --value=<name-or-ip>   # use the next free number
```

## 🔑 SSH keys only

On your own computer: `ssh-copy-id <user>@<server-ip>`. Then on the server:

```bash
echo 'PasswordAuthentication no' | sudo tee /etc/ssh/sshd_config.d/10-keys-only.conf && sudo systemctl restart ssh
```

Open a second terminal and log in before you close the first. **Status on my server:** not done yet, so passwords are still accepted (the server has two keys authorised, and no `PasswordAuthentication` line in its SSH config).
