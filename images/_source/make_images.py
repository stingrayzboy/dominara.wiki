#!/usr/bin/env python3
"""Generates the wiki's SVG images. Run from the wiki root:  python3 images/_source/make_images.py
Every number comes from something measured (see the Clean-Install Test Report and the Real-Server Deploy Log)."""
import re, os
from xml.sax.saxutils import escape as esc

OUT = os.path.join(os.path.dirname(__file__), "..")
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
INK, MUTED, LINE, PAPER = "#0f172a", "#475569", "#e2e8f0", "#f8fafc"
C = {  # name: (strong, light, dark)
    "green": ("#16a34a", "#dcfce7", "#14532d"), "amber": ("#d97706", "#fef3c7", "#92400e"),
    "red": ("#dc2626", "#fee2e2", "#7f1d1d"), "blue": ("#2563eb", "#dbeafe", "#1e3a8a"),
    "violet": ("#7c3aed", "#ede9fe", "#4c1d95"), "teal": ("#0d9488", "#ccfbf1", "#134e4a"),
    "slate": ("#64748b", "#f1f5f9", "#334155"),
}

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">\n'
            f'<title>{esc(title)}</title>\n<g font-family="{FONT}">\n{body}\n</g>\n</svg>\n')

def t(x, y, s, size=18, weight=400, fill=INK, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(str(s))}</text>'

def wrap(s, n):
    words, lines, cur = str(s).split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return lines + ([cur] if cur else [])

def tl(x, y, s, n, size=15, fill=MUTED, anchor="start", lh=1.35, weight=400):
    return "\n".join(t(x, y + i * size * lh, ln, size, weight, fill, anchor) for i, ln in enumerate(wrap(s, n)))

def box(x, y, w, h, fill, stroke=None, r=14, sw=2):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}/>'

def arrow(x1, y1, x2, y2, color=MUTED, w=3):
    return (f'<defs><marker id="a{abs(hash((x1,y1,x2,y2,color)))%99999}" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7z" fill="{color}"/></marker></defs>'
            f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="{w}" fill="none" marker-end="url(#a{abs(hash((x1,y1,x2,y2,color)))%99999})"/>')

def save(name, content): open(os.path.join(OUT, name), "w").write(content)

# ---------------------------------------------------------------- category banners
def banner(name, color, emoji, title, sub):
    s, l, d = C[color]
    body = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{d}"/><stop offset="1" stop-color="{s}"/></linearGradient></defs>'
            f'<rect width="1280" height="130" rx="18" fill="url(#g)"/>'
            f'<circle cx="1180" cy="20" r="90" fill="#fff" fill-opacity="0.07"/><circle cx="1090" cy="120" r="60" fill="#fff" fill-opacity="0.07"/>'
            + t(48, 88, emoji, 62) + t(140, 68, title, 40, 800, "#fff") + t(142, 100, sub, 20, 400, "#ffffffcc"))
    save(f"banner-{name}.svg", svg(1280, 130, body, f"{title}: {sub}"))
banner("build", "blue", "🛠️", "Build it", "Hardware, installing, and getting the machine ready")
banner("services", "violet", "🧩", "The services", "Media, photos, files, shares, monitoring, remote access")
banner("operate", "amber", "🔧", "Run it", "Backups, updates, and fixing things")
banner("learn", "teal", "📚", "Understand it", "Why it is built this way, and the vocabulary")
banner("results", "green", "🧪", "What was tested", "Reports, logs and measurements")

# ---------------------------------------------------------------- journey map
steps = [("💿", "Install", "Ubuntu Server", "you do this"), ("🔧", "Set up", "packages, linger", "≈ 2½ min of apt"),
         ("📥", "Folders", "clone + mkdir", "seconds"), ("🔐", "Secrets", "env files", "at your pace"),
         ("🚀", "Start", "all 11 services", "≈ 3 min to healthy"), ("📁", "Shares", "Samba", "a few minutes"), ("✅", "Check", "you should see…", "after every step")]
body = [box(0, 0, 1280, 250, PAPER, LINE, 18), t(640, 44, "The 7-step map", 26, 800, INK, "middle"),
        t(640, 72, "Every step ends with a “You should see…” check", 16, 400, MUTED, "middle"),
        f'<path d="M110 130H1170" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>']
cols = ["blue", "blue", "blue", "violet", "violet", "amber", "green"]
for i, (em, name, sub, tm) in enumerate(steps):
    x = 110 + i * 176.7; s, l, d = C[cols[i]]
    body += [f'<circle cx="{x}" cy="130" r="38" fill="{l}" stroke="{s}" stroke-width="4"/>', t(x, 142, em, 34, 400, INK, "middle"),
             f'<circle cx="{x+30}" cy="100" r="14" fill="{s}"/>', t(x + 30, 106, i + 1, 15, 800, "#fff", "middle"),
             t(x, 196, name, 20, 800, INK, "middle"), t(x, 218, sub, 14, 400, MUTED, "middle"), t(x, 238, tm, 13, 600, s, "middle")]
save("journey.svg", svg(1280, 250, "\n".join(body), "The seven steps from install to a working server"))

# ---------------------------------------------------------------- status board
tiles = [("🎬", "Jellyfin", "Running", "green", "12.4.0, GPU verified"), ("📸", "Immich", "Running", "green", "v3.4.2, nightly dump"),
         ("☁️", "Nextcloud", "Running", "green", "35.0.3, no files"), ("📁", "Samba", "Running", "green", "5 shares"),
         ("📈", "Prometheus", "Running", "green", "5 targets, all up"), ("📊", "Grafana", "Running", "green", "2 dashboards, logs"),
         ("🖥️", "Cockpit", "Running", "green", "console, port 9091"), ("💽", "Disk health", "Passing", "amber", "SMART, no alerts"),
         ("🌍", "Tailscale", "Connected", "green", "no router ports"), ("📺", "Kodi TV box", "Working", "green", "VA-API; 4K untested"),
         ("🛟", "Backups", "Not running", "red", "photos are the gap"), ("🔔", "Alerts", "Not set up", "red", "nothing tells me")]
rows_n = (len(tiles) + 2) // 3
H = 80 + rows_n * 112 + 56
body = [box(0, 0, 1280, H, PAPER, LINE, 18), t(40, 50, "Where things stand", 28, 800), t(1240, 50, "8 December 2026", 16, 400, MUTED, "end")]
for i, (em, name, st, col, note) in enumerate(tiles):
    x = 40 + (i % 3) * 408; y = 80 + (i // 3) * 112; s_, l, d = C[col]
    body += [box(x, y, 392, 98, "#fff", s_, 14, 2), box(x, y, 8, 98, s_, None, 4), t(x + 36, y + 62, em, 38), t(x + 92, y + 42, name, 22, 800),
             box(x + 92, y + 52, 128, 28, l, None, 14), t(x + 156, y + 72, st, 15, 700, d, "middle"), t(x + 232, y + 72, note, 14, 400, MUTED)]
body += [t(40, H - 28, "🟢 working   🟡 working, with a gap   🔴 missing", 16, 400, MUTED), t(1240, H - 28, "Details: Roadmap", 16, 400, MUTED, "end")]
save("status-board.svg", svg(1280, H, "\n".join(body), "Status of each service on the real server"))

# ---------------------------------------------------------------- disk usage (stacked bar), 8 Dec
segs = [("Shared", 101.0, "violet"), ("TV", 97.0, "teal"), ("Movies", 44.0, "blue"), ("Container images", 8.7, "slate"),
        ("Immich photos", 5.2, "red"), ("App data and config", 3.7, "green"), ("System and the rest", 8.4, "amber")]
used = 268.0; total = 437.0; free = 151.0; reserved = total - used - free
body = [box(0, 0, 1280, 330, PAPER, LINE, 18), t(40, 50, "Where the 437 GB went", 28, 800), t(1240, 50, "real server, 8 December 2026", 16, 400, MUTED, "end"),
        t(40, 78, "268 GB used, 151 GB free (65% full). It was 209 GB on 3 December and 78 GB on 2 December: the data grows fast.", 16, 400, MUTED),
        '<defs><clipPath id="bar"><rect x="40" y="100" width="1200" height="56" rx="12"/></clipPath>'
        '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#f1f5f9"/><path d="M0 0V8" stroke="#cbd5e1" stroke-width="3"/></pattern></defs>']
x = 40; W = 1200; bars = []
for name, gb, col in segs:
    w = max(gb / total * W, 3); bars.append(f'<rect x="{x}" y="100" width="{w}" height="56" fill="{C[col][0]}"/>'); x += w
fw = free / total * W; bars.append(f'<rect x="{x}" y="100" width="{fw}" height="56" fill="#e2e8f0"/>')
bars.append(f'<rect x="{x+fw}" y="100" width="{reserved/total*W}" height="56" fill="url(#hatch)"/>')
body.append('<g clip-path="url(#bar)">' + "".join(bars) + '</g>')
body += [box(40, 100, W, 56, "none", "#94a3b8", 12, 2), t(x + fw / 2, 134, f"free ≈ {free:.0f} GB", 18, 600, MUTED, "middle"),
         t(x + fw + reserved / total * W / 2, 176, f"reserved ≈ {reserved:.0f} GB", 12, 400, MUTED, "middle")]
for i, (name, gb, col) in enumerate(segs):
    lx = 40 + (i % 4) * 300; ly = 214 + (i // 4) * 54
    body += [box(lx, ly - 18, 22, 22, C[col][0], None, 5), t(lx + 34, ly, f"{name}", 17, 700), t(lx + 34, ly + 20, f"{gb:g} GB", 15, 400, MUTED)]
save("disk-usage.svg", svg(1280, 330, "\n".join(body), "Disk usage on the real server: 268 GB used of 437 GB"))

# ---------------------------------------------------------------- the three modes (server, server + TV, travel)
cards = [("🏠", "Server mode", "Ethernet only, no screen", "blue",
          ["Phones and browsers reach Jellyfin,", "Immich, Nextcloud, Grafana, Samba", "Kodi waits quietly: no X server,", "no errors, no restarts"], "the normal state at home"),
         ("🏠📺", "Server and TV together", "Ethernet and a screen", "violet",
          ["Everything in server mode", "and Kodi on the screen", "Kodi decodes on the Intel graphics:", "about 340 MB RAM, 12% of a core"], "tested; streaming at the same time is not"),
         ("🧳", "Travel mode", "HDMI to a TV, no Ethernet", "teal",
          ["A set-top box: Kodi plays the whole", "library with no network at all", "Kodi's service up at 22 s,", "a picture about 30 s after boot"], "untested on a TV: 4K, HEVC, sound level")]
body = [box(0, 0, 1280, 400, PAPER, LINE, 18), t(640, 46, "One box, three situations", 28, 800, INK, "middle"),
        t(640, 74, "What is plugged in decides. There is no switch and no setting.", 16, 400, MUTED, "middle")]
for i, (em, name, cable, col, lines, foot) in enumerate(cards):
    x = 40 + i * 408; s_, l, d = C[col]
    body += [box(x, 96, 392, 280, "#fff", s_, 16, 2), box(x, 96, 392, 70, l, None, 16), t(x + 24, 146, em, 34), t(x + 138 if i == 1 else x + 84, 134, name, 22, 800, d),
             t(x + 138 if i == 1 else x + 84, 156, cable, 14, 600, s_)]
    for j, ln in enumerate(lines): body.append(t(x + 24, 202 + j * 28, ln, 16, 400, INK))
    body.append(t(x + 24, 352, foot, 14, 600, d))
save("modes.svg", svg(1280, 400, "\n".join(body), "One box, three situations: server, server and TV together, travel"))

# ---------------------------------------------------------------- horizontal bar chart helper
def hbars(name, title, subtitle, rows, unit, maxv, note=None):
    h = 130 + len(rows) * 52 + (36 if note else 20)
    body = [box(0, 0, 1280, h, PAPER, LINE, 18), t(40, 50, title, 28, 800), t(40, 78, subtitle, 16, 400, MUTED)]
    left, wmax = 360, 760
    for k in range(0, int(maxv) + 1, max(int(maxv // 5), 1)):
        gx = left + k / maxv * wmax
        body += [f'<path d="M{gx} 104V{104+len(rows)*52}" stroke="{LINE}" stroke-width="2"/>', t(gx, 98, f"{k}{unit}", 13, 400, MUTED, "middle")]
    for i, (label, val, col, shown) in enumerate(rows):
        y = 112 + i * 52; s = C[col][0]
        body += [t(left - 14, y + 26, label, 17, 600, INK, "end"), box(left, y + 4, max(val / maxv * wmax, 6), 32, s, None, 8),
                 t(left + max(val / maxv * wmax, 6) + 12, y + 27, shown, 17, 700, C[col][2])]
    if note: body.append(t(40, h - 22, note, 14, 400, MUTED))
    save(name, svg(1280, h, "\n".join(body), title))

hbars("outages.svg", "How long each service was down", "Real server, during the 3 December deploy (polled from another computer about every 0.5 s)",
      [("Jellyfin", 25, "violet", "≈ 25 s"), ("Grafana", 23, "blue", "≈ 23 s"), ("Immich", 7, "teal", "≈ 7 s"), ("Nextcloud", 2, "green", "≈ 2 s"), ("Prometheus", 0.8, "slate", "under 1 s")],
      " s", 30, "Jellyfin and Grafana include a deliberate stop to copy their configuration first. The other services only restarted.")
hbars("recovery.svg", "How fast it recovers", "Seconds, measured on the clean test VM (empty databases, so treat these as a floor)",
      [("Clean reboot: SSH is back", 41, "green", "41 s"), ("Clean reboot: 10 of 11 healthy", 52, "green", "52 s"), ("Roll back to the old units", 33, "amber", "33 s"),
       ("Deploy forward again", 32, "amber", "32 s"), ("Hard reset (power cut): all 11 healthy", 166, "red", "166 s"), ("First start of everything, images pulled", 180, "blue", "≈ 3 min")],
      " s", 180, "The hard reset lost no acknowledged database commit. A virtual disk is not a real SSD, so this does not prove power-loss safety on hardware.")

# ---------------------------------------------------------------- first-start timeline
ev = [(16, "immich-redis", "teal"), (16, "node-exporter", "slate"), (26, "nextcloud-redis", "green"), (56, "nextcloud-database", "green"),
      (66, "jellyfin", "violet"), (98, "immich-database", "teal"), (98, "nextcloud", "green")]
H = 400; AX = 220
body = [box(0, 0, 1280, H, PAPER, LINE, 18), t(40, 50, "First start, second by second", 28, 800), t(40, 78, "Time until each container reported healthy, on the clean test VM (images already pulled)", 16, 400, MUTED)]
x0, x1 = 70, 1210
body.append(f'<path d="M{x0} {AX}H{x1}" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/>')
for sec in range(0, 121, 20):
    px = x0 + sec / 120 * (x1 - x0); body += [f'<path d="M{px} {AX-8}V{AX+8}" stroke="#94a3b8" stroke-width="3"/>', t(px, AX + 32, f"{sec} s", 14, 400, MUTED, "middle")]
lastx = {}
for sec, name, col in sorted(ev, key=lambda e: (e[0], e[1])):
    px = x0 + sec / 120 * (x1 - x0)
    for lane in range(6):                     # lanes alternate above and below the axis
        up = lane % 2 == 0; level = lane // 2; key = (up, level)
        if px - lastx.get(key, -999) > 190: lastx[key] = px; break
    ly = AX - 40 - level * 40 if up else AX + 70 + level * 40
    body += [f'<path d="M{px} {AX}V{ly + (8 if up else -14)}" stroke="{C[col][0]}" stroke-width="2"/>', f'<circle cx="{px}" cy="{AX}" r="9" fill="{C[col][0]}"/>',
             t(px, ly, name, 15, 700, C[col][2], "middle")]
body.append(t(40, H - 22, "Immich's server started at about 114 s and was healthy within roughly 3 minutes. Grafana and Prometheus needed a folder-ownership fix on this first run.", 14, 400, MUTED))
save("startup-timeline.svg", svg(1280, H, "\n".join(body), "First start timeline: each container's time to healthy"))

# ---------------------------------------------------------------- GPU decision chart
def node(x, y, w, h, color, lines, bold=True, mono_second=False):
    s, l, d = C[color]; b = [box(x, y, w, h, l, s, 14, 2)]
    for i, ln in enumerate(lines):
        extra = 'font-family="ui-monospace, Menlo, Consolas, monospace"' if (mono_second and i == 1) else ""
        b.append(t(x + w / 2, y + 30 + i * 22 - (0 if len(lines) > 1 else -6), ln, 17 if i == 0 and bold else 14, 800 if i == 0 and bold else 400, d if i == 0 else INK, "middle", extra))
    return "\n".join(b)
body = [box(0, 0, 1280, 640, PAPER, LINE, 18), t(40, 48, "Which GPU path is yours?", 28, 800),
        node(40, 72, 340, 80, "slate", ["1. Look", "lspci -nn | grep -i -E 'vga|3d|display'"], mono_second=True),
        arrow(382, 112, 418, 112), node(420, 72, 250, 80, "blue", ["Is a GPU listed?"]),
        arrow(470, 154, 470, 198), t(482, 182, "no", 15, 700, MUTED),
        node(200, 200, 400, 100, "slate", ["No GPU", "a VM, or the iGPU is off in the BIOS", "Copy NO GPU file: CPU transcoding"]),
        arrow(672, 112, 738, 112), t(704, 100, "yes", 15, 700, MUTED), node(740, 72, 220, 80, "blue", ["Which vendor?"])]
vend = [("teal", "🟦 Intel", "intel-media-va-driver", "20-gpu-intel-or-amd", "✅ verified"),
        ("red", "🟥 AMD", "mesa-va-drivers", "20-gpu-intel-or-amd", "⚠️ untested"),
        ("green", "🟩 NVIDIA", "driver + toolkit + CDI", "20-gpu-nvidia", "⚠️ untested")]
for i, (col, nm, pkg, f, st) in enumerate(vend):
    bx = 420 + i * 280; s, l, d = C[col]
    body += [arrow(850, 154, bx + 130, 328, s, 2), box(bx, 330, 260, 150, l, s, 14, 2), t(bx + 130, 364, nm, 20, 800, d, "middle"),
             t(bx + 130, 394, "driver", 12, 700, d, "middle"), t(bx + 130, 412, pkg, 14, 400, INK, "middle"),
             t(bx + 130, 436, "drop-in file", 12, 700, d, "middle"), t(bx + 130, 454, f, 14, 400, INK, "middle"), t(bx + 130, 474, st, 14, 700, d, "middle")]
    body.append(arrow(bx + 130, 482, bx + 130, 518, MUTED, 2))
body += [box(40, 520, 1200, 96, "#fff", C["green"][0], 14, 2), t(60, 552, "Then, always:", 17, 800, C["green"][2]),
         t(60, 580, "① the device shows up in the container   ② switch it ON in Jellyfin (it is off by default)   ③ prove it: the encode test, then a real stream", 16),
         t(60, 604, "A transcode log that says  libx264  means the CPU is still doing the work.", 16, 600, C["red"][0])]
save("gpu-decision.svg", svg(1280, 640, "\n".join(body), "Decision chart for choosing a hardware acceleration path"))

# ---------------------------------------------------------------- 3-2-1 backups
body = [box(0, 0, 1280, 340, PAPER, LINE, 18), t(40, 50, "The 3-2-1 rule", 28, 800), t(40, 78, "Three copies, on two kinds of storage, one of them somewhere else", 16, 400, MUTED)]
cards = [("1", "🖥️", "The live copy", "on the server's SSD", "blue"), ("2", "💾", "A nightly copy", "on an external USB drive", "amber"), ("3", "☁️", "An off-site copy", "Backblaze B2, or a machine on your Tailscale network", "violet")]
for i, (n, em, nm, sub, col) in enumerate(cards):
    x = 40 + i * 420; s, l, d = C[col]
    body += [box(x, 110, 360, 150, l, s, 16, 2), f'<circle cx="{x+36}" cy="146" r="18" fill="{s}"/>', t(x + 36, 153, n, 20, 800, "#fff", "middle"), t(x + 190, 156, em, 40, 400, INK, "middle"),
             t(x + 180, 206, nm, 21, 800, d, "middle"), tl(x + 180, 232, sub, 38, 14, INK, "middle")]
    if i < 2: body.append(arrow(x + 362, 185, x + 416, 185, MUTED))
body += [t(40, 300, "⚠️ Run restic under  podman unshare : files the containers own are invisible to your own user, and a normal-user backup silently skips them.", 16, 600, C["red"][2]),
         t(40, 324, "And restore something once. A backup you have never restored is a guess.", 16, 600, MUTED)]
save("backup-321.svg", svg(1280, 340, "\n".join(body), "The 3-2-1 backup rule"))

# ---------------------------------------------------------------- network modes
body = [box(0, 0, 1280, 470, PAPER, LINE, 18), t(40, 48, "Who shares the machine's network, and who doesn't", 28, 800)]
body += [box(40, 76, 560, 360, C["amber"][1], C["amber"][0], 16, 2), t(60, 110, "🔓 Host network: shares everything", 20, 800, C["amber"][2]),
         box(70, 130, 500, 120, "#fff", C["amber"][0], 12, 2), t(90, 162, "📈 Prometheus  (port 9090)", 18, 800),
         tl(90, 186, "Must stay: it scrapes the SMART exporter, which listens only on the host's loopback (127.0.0.1:9633).", 54, 14),
         box(70, 268, 500, 110, "#fff", C["amber"][0], 12, 2), t(90, 300, "🖥️ node-exporter  (port 9100)", 18, 800),
         tl(90, 324, "Must stay: it reports the host's own network, disk and CPU. In its own network it would report the container's.", 54, 14),
         t(60, 414, "Each has a comment in its unit saying why.", 14, 400, MUTED)]
body += [box(640, 76, 600, 360, C["green"][1], C["green"][0], 16, 2), t(660, 110, "🔒 Own network: only published ports", 20, 800, C["green"][2])]
own = [("🎬 Jellyfin", "8096, UDP 7359"), ("📊 Grafana", "3000"), ("📸 Immich", "2283"), ("☁️ Nextcloud", "8081")]
for i, (nm, pt) in enumerate(own):
    x = 662 + (i % 2) * 288; y = 130 + (i // 2) * 74
    body += [box(x, y, 272, 62, "#fff", C["green"][0], 12, 2), t(x + 16, y + 28, nm, 17, 800), t(x + 16, y + 49, f"port {pt}", 14, 400, MUTED)]
body += [box(662, 282, 560, 62, "#fff", C["green"][0], 12, 2), t(678, 310, "🗄️ Databases and caches", 17, 800), t(678, 332, "no published port at all: only their app can reach them", 14, 400, MUTED),
         tl(662, 372, "Grafana reaches Prometheus at  host.containers.internal:9090. It cannot use  localhost  any more, and it cannot reach anything bound to the host's loopback.", 80, 14, C["green"][2]),
         t(662, 428, "On the server itself,  localhost:8096  fails: use 127.0.0.1 (see the Network Audit).", 14, 400, MUTED)]
save("network-modes.svg", svg(1280, 470, "\n".join(body), "Host network versus own network for each container"))

# ---------------------------------------------------------------- Requires chains
body = [box(0, 0, 1280, 520, PAPER, LINE, 18), t(40, 48, "Restart one, and the ones that need it restart too", 28, 800),
        t(40, 76, "An arrow means “Requires”. Restart a unit on the right and everything that points at it, on the left, restarts as well.", 16, 400, MUTED)]
def rbox(x, y, label, col, w=250):
    s, l, d = C[col]; return box(x, y, w, 50, l, s, 12, 2) + t(x + w / 2, y + 32, label, 17, 700, d, "middle")
rows = [("blue", "📸 immich-server", ["🗄️ immich-database", "⚡ immich-redis"], "Restart the database: Immich restarts too. Measured: about 5 s down."),
        ("green", "☁️ nextcloud", ["🗄️ nextcloud-database", "⚡ nextcloud-redis"], "The same shape for Nextcloud. Measured: about 2 s down.")]
y = 100
for col, app, deps, note in rows:
    s, l, d = C[col]; body.append(rbox(40, y + 34, app, col))
    for k, dep in enumerate(deps):
        body += [rbox(390, y + k * 62, dep, col), arrow(292, y + 59, 388, y + 25 + k * 62, s, 2)]
    body.append(tl(690, y + 36, note, 52, 15, MUTED, "start", 1.4))
    y += 135
y += 8
body.append(rbox(40, y + 8, "📊 grafana", "amber", 220)); body += [arrow(262, y + 33, 328, y + 33, C["amber"][0], 2), rbox(330, y + 8, "📈 prometheus", "amber", 220), arrow(552, y + 33, 618, y + 33, C["amber"][0], 2), rbox(620, y + 8, "🖥️ node-exporter", "amber", 240)]
body.append(tl(890, y + 28, "A chain: restart node-exporter and Prometheus and Grafana blink too (1 to 2 s).", 40, 15, MUTED, "start", 1.4))
body.append(t(40, 496, "The fix: restart a whole group in ONE systemctl command (deploy.sh does), so each unit restarts once, in order.", 16, 700, C["amber"][2]))
save("requires-chains.svg", svg(1280, 520, "\n".join(body), "Which units restart together because of Requires"))

# ---------------------------------------------------------------- deploy flow
flow = [("🔎", "Check", "env files exist"), ("📦", "Back up", "current units, dated"), ("📋", "Copy", "only what changed"), ("⬇️", "Pre-pull", "images first"),
        ("🔄", "Reload", "systemd"), ("🚀", "Restart", "once, in one command"), ("🩺", "Verify", "all healthy")]
body = [box(0, 0, 1280, 230, PAPER, LINE, 18), t(40, 48, "What deploy.sh --apply does, in order", 26, 800), t(40, 74, "It stops at the first failure. Without --apply it only shows what would change.", 16, 400, MUTED)]
for i, (em, nm, sub) in enumerate(flow):
    x = 40 + i * 172; s, l, d = C["blue" if i < 5 else ("amber" if i == 5 else "green")]
    body += [box(x, 100, 158, 108, l, s, 14, 2), t(x + 79, 138, em, 30, 400, INK, "middle"), t(x + 79, 168, nm, 17, 800, d, "middle"), tl(x + 79, 188, sub, 20, 13, INK, "middle")]
    if i < 6: body.append(arrow(x + 160, 154, x + 170, 154, MUTED, 2))
save("deploy-flow.svg", svg(1280, 230, "\n".join(body), "The steps deploy.sh takes"))

# ---------------------------------------------------------------- roadmap progress (computed from Roadmap.md)
rm = open(os.path.join(OUT, "..", "Roadmap.md")).read() if os.path.exists(os.path.join(OUT, "..", "Roadmap.md")) else ""
done = len(re.findall(r"^\| \[x\] ", rm, re.M)); todo = len(re.findall(r"^\| \[ \] ", rm, re.M)); tot = max(done + todo, 1)
body = [box(0, 0, 1280, 150, PAPER, LINE, 18), t(40, 48, "Roadmap progress", 26, 800), t(1240, 48, f"{done} of {tot} done", 20, 800, C["green"][0], "end"),
        box(40, 76, 1200, 30, "#e2e8f0", None, 15), box(40, 76, max(1200 * done / tot, 20), 30, C["green"][0], None, 15),
        t(40, 136, f"✅ {done} finished      ⬜ {todo} still open", 16, 400, MUTED)]
save("roadmap-progress.svg", svg(1280, 150, "\n".join(body), f"Roadmap progress: {done} of {tot} done"))
print("generated:", ", ".join(sorted(f for f in os.listdir(OUT) if f.endswith(".svg"))))
