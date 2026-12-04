![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-operate.svg)

# ➕ Extras

Everything here is optional. Run each block on the server from `~/homeserver-config`.

## 🎞️ Hardware transcoding

`scripts/bootstrap.sh` already lets Jellyfin use an Intel or AMD GPU it finds, **if your user is in the `render` group** (README step 2 does that; reboot once). Then switch it on **inside Jellyfin**: Dashboard, Playback, Transcoding, VAAPI. Prove it works with the [hardware guide](https://github.com/stingrayzboy/homeserver/blob/main/docs/HARDWARE_ACCELERATION.md). NVIDIA needs extra setup there.

## 💽 Disk health (SMART)

Real hardware only; skip in a VM. Use the disk's permanent name, never `sda`: the letters swap when you plug in a USB drive.

```bash
DISK=$(ls /dev/disk/by-id | grep -E '^ata-' | grep -v -- -part | head -1); echo "using: $DISK"   # a SATA disk: check the name looks right
sudo install -m 644 host/smartd.conf.example /etc/smartd.conf
sudo install -D -m 644 host/system/smartctl-exporter.container /etc/containers/systemd/smartctl-exporter.container
sudo sed -i "s/YOUR_DISK/$DISK/g" /etc/smartd.conf /etc/containers/systemd/smartctl-exporter.container
sudo systemctl enable --now smartmontools && sudo systemctl daemon-reload && sudo systemctl start smartctl-exporter
```

An **NVMe** disk (`nvme-...` in that list) needs `-d nvme` in `/etc/smartd.conf` and no `;sat` in the exporter unit: see `AGENTS.md`. `smartd` only mails `root`, so nothing alerts you yet.

## 📈 GPU and heat graphs in Grafana

Intel graphics for the GPU part; the heat part works on any Intel or AMD machine.

```bash
mkdir -p ~/.config/systemd/user
install -m 755 monitoring/gpu-metrics.sh ~/homelab/monitoring/gpu-metrics.sh
cp systemd-user/gpu-metrics.{service,timer} ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now gpu-metrics.timer
```

## 🖥️ A web console (Cockpit)

Graphs, logs, services, storage health, updates, a terminal and your containers, on port **9091** (9090 is Prometheus's). The port setting goes in **before** the package. Then open `https://<server-ip>:9091` and sign in with your server user. It can run commands as root: keep it on your LAN and Tailscale, never forward it on your router.

```bash
sudo install -d /etc/systemd/system/cockpit.socket.d /etc/cockpit
sudo install -m 644 host/system/cockpit.socket.d/listen.conf /etc/systemd/system/cockpit.socket.d/listen.conf
sudo install -m 644 host/system/cockpit.conf /etc/cockpit/cockpit.conf
sudo apt-get install -y cockpit cockpit-podman cockpit-storaged cockpit-packagekit
sudo systemctl daemon-reload && sudo systemctl enable --now cockpit.socket
systemctl --user enable --now podman.socket
```

Only if your firewall is on (`sudo ufw status` says `active`; a stock Ubuntu Server has it off):

```bash
sudo ufw allow from 192.168.1.0/24 to any port 9091 proto tcp     # your own LAN range
sudo ufw allow in on tailscale0 to any port 9091 proto tcp        # and Tailscale, if you use it
```

Start and stop your services from Cockpit's **Services** page (switch to "User"), not from the Podman page: they restart themselves.

## 🌍 Remote access (Tailscale)

Install Tailscale from [tailscale.com/download](https://tailscale.com/download/linux), then `sudo tailscale up`, and put the app on your phone and laptop. **Nextcloud only reads its address list on first install**, so to open it by the Tailscale name, add that name:

```bash
podman exec -u www-data nextcloud php occ config:system:get trusted_domains                       # the current list
podman exec -u www-data nextcloud php occ config:system:set trusted_domains 3 --value=<name-or-ip>   # use the next free number
```

## 🔑 SSH keys only

On your own computer: `ssh-copy-id <user>@<server-ip>`. Then on the server:

```bash
echo 'PasswordAuthentication no' | sudo tee /etc/ssh/sshd_config.d/10-keys-only.conf && sudo systemctl restart ssh
```

Open a second terminal and log in before you close the first.
