![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-services.svg)

# 📁 Samba Shares

> [!NOTE]
> **Verified:** five shares running, restricted to one user. SMB1 is off. Config example:
> `host/smb.conf.example` in the repo.

## 🎁 What it gives you

Folders you can open from a Mac, Windows PC or Linux machine as if they were local.

| Share | Folder |
| --- | --- |
| Movies, TV, Music, Home Videos | under `~/homeserver/media/` |
| Shared | `~/homeserver/shared` |

## 🔒 How it is locked down

- `valid users = <you>` on every share, so there is no guest access.
- Samba's own defaults apply: SMB2 or newer, NTLMv2 logins only. The example file loosens nothing.
- Files are created `0664`, folders `0775`.

## 🛠️ Setup

```bash
cd ~/homeserver-config
sudo cp host/smb.conf.example /etc/samba/smb.conf && sudo sed -i "s/YOUR_USER/$USER/g" /etc/samba/smb.conf
sudo smbpasswd -a $USER       # a Samba password, separate from your login password
sudo systemctl restart smbd
smbclient -L //localhost -U <user>                    # lists the shares
```

## 🔌 Connect

- **Mac:** Finder, Go, Connect to Server, `smb://<server-ip>`
- **Windows:** File Explorer address bar, `\\<server-ip>`
- **Linux:** `smb://<server-ip>` in your file manager, or `mount -t cifs`

Folders used by Jellyfin are the same ones the shares expose, so copying a film in appears in
[Jellyfin](Jellyfin) after a library scan.
