# Troubleshooting

Start with these, in order:

```bash
podman ps -a --format '{{.Names}}\t{{.Status}}'
journalctl --user -u <name> -n 100 --no-pager
podman logs --tail 100 <name>
```

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Nothing starts after a reboot | Linger is off | `sudo loginctl enable-linger <user>`; check `loginctl show-user <user> \| grep Linger` |
| Immich or Nextcloud can't reach its database | Passwords differ between the two env files | Make them match, then restart the app |
| Nextcloud shows "untrusted domain" | Address missing from `NEXTCLOUD_TRUSTED_DOMAINS` | Add it and restart |
| Jellyfin container won't start | `/dev/dri/renderD128` doesn't exist | `ls /dev/dri`; remove the `AddDevice=` line if you have no Intel GPU |
| A container is `unhealthy` | The app is slow to start or crashed | Read its logs; check `HealthStartPeriod` |
| `systemctl --user` says "failed to connect to bus" | You used `sudo`, or a plain `su` | Log in as the user over SSH |
| A Quadlet change has no effect | You forgot the reload | `systemctl --user daemon-reload`, then restart the unit |
| Samba refuses your password | No Samba password set | `sudo smbpasswd -a <user>` (it is separate from your login) |
| Can't reach the server away from home | Tailscale is down on one side | `tailscale status` on both |
| Disk full | Prometheus data, Immich thumbnails or media | `du -xh --max-depth=2 ~ \| sort -rh \| head` |

If you are asking an AI agent for help, tell it to read [Using AI Agents](Using-AI-Agents) first.
