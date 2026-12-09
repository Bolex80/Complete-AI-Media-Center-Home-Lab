#!/usr/bin/env python3
"""BentomoNET network diagram — December 2026 (v3).

v3 fixes from vision QA: N355 pools chip no longer nudges the title's ".10";
ALSO-IN-THE-BOX cards widened to 360 and re-centred.
Hand-coded SVG per the homelab-infographic-poster skill (no image-model text).
Facts live-verified 2026-12-09 against Bolex, N355, ai-agents, Pi, and the fleet audit.
Render: scripts/bentomonet-20261209-v2.svg -> browser @2x -> images/BentomoNET-2026-12.png
"""
import textwrap
import os

W, H = 1680, 980
BG, GRID = "#f7f9fc", "#e4eaf3"
INK, DIM = "#222b40", "#5a6478"
STROKE = "#94a3b8"
FONT = "DejaVu Sans, Arial, sans-serif"

GREEN, RED, BLUE, PURPLE, YELLOW, TEAL, ORANGE = (
    "#199e64", "#e05a4e", "#3b82f6", "#8b5cf6", "#d29a00", "#0e9c96", "#f59e0b")
MINT, PINK, SKY, SAND, LAV = (
    "#e7f5ec", "#fdeef2", "#eaf2fd", "#fdf7e0", "#f2effb")

out = []

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

def txt(x, y, s, size=12, fill=INK, anchor="start", weight="normal",
        style="normal", opacity=1.0):
    extra = f' font-style="{style}"' if style != "normal" else ""
    out.append(
        f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" '
        f'text-anchor="{anchor}" font-weight="{weight}" opacity="{opacity}"{extra}>{esc(s)}</text>')

def rrect(x, y, w2, h2, fill, stroke=STROKE, rx=10, sw=1.2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(
        f'<rect x="{x}" y="{y}" width="{w2}" height="{h2}" rx="{rx}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}"{d}/>')

def chip(x, y, w2, h2, label, fill, accent, size=11.5, ty=None, weight="600"):
    rrect(x, y, w2, h2, fill, stroke=accent, rx=h2 / 2, sw=1.1)
    txt(x + w2 / 2, ty or (y + h2 / 2 + size * 0.36), label, size=size,
        anchor="middle", weight=weight)

def cable(x1, y1, x2, y2, color, sw=4.0, arrow=True, dash=None):
    dashattr = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
        f'stroke-width="{sw}" stroke-linecap="round"{dashattr}/>')
    if arrow:  # small triangle head at (x2,y2), pointing along +x
        out.append(f'<path d="M{x2},{y2} l-8,-5 l0,10 z" fill="{color}"/>')

def node_icon_cloud(x, y):
    out.append(f'<path d="M{x},{y} a15 15 0 0 1 6 -28 a20 20 0 0 1 38 -8 a16 16 0 0 1 20 12 '
               f'a13 13 0 0 1 -6 24 z" fill="{SKY}" stroke="{BLUE}" stroke-width="1.4"/>')

# ---------------------------------------------------------------- canvas
out.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
out.append('<defs><pattern id="gridp" width="40" height="40" patternUnits="userSpaceOnUse">'
           f'<path d="M40 0H0V40" fill="none" stroke="{GRID}" stroke-width="1"/></pattern></defs>')
out.append(f'<rect width="{W}" height="{H}" fill="url(#gridp)"/>')

# ---------------------------------------------------------------- header
txt(28, 48, "BENTOMO NETWORK", 25, weight="800")
txt(28, 68, "Benthem home lab · Proxmox VE + ZFS · live-verified 09/12/2026", 12.5, fill=DIM)
chips_hdr = [("2 Proxmox hosts", SKY, BLUE), ("6 VMs", MINT, GREEN),
             ("40 LXCs", LAV, PURPLE), ("2 Pi nodes", SAND, YELLOW),
             ("ZFS pools ×5", PINK, RED)]
total = sum(56 + len(l) * 6.6 for l, _, _ in chips_hdr) + 4 * 9
cx = W - 24 - total
for lab, f, a in chips_hdr:
    w2 = 56 + len(lab) * 6.6
    chip(cx, 28, w2, 27, lab, f, a, size=11.5)
    cx += w2 + 9

# ---------------------------------------------------------------- cloud band
rrect(24, 84, 1632, 84, "#ffffff", stroke=STROKE, rx=12)
node_icon_cloud(62, 138)
txt(96, 156, "INTERNET", 11, anchor="middle", weight="bold", fill=DIM)
cable(110, 126, 146, 126, ORANGE, 6)          # internet -> cloud vps
rrect(150, 98, 470, 58, "#fff8e8", stroke=ORANGE, rx=10)
txt(166, 120, "ORACLE — bolex-cloud", 14, weight="bold")
txt(166, 138, "79.72.49.182 · Pangolin · Gerbil · Traefik · CrowdSec", 10.8, fill=INK)
txt(166, 152, "PiVPN WireGuard · tunnels ↓ via Newt", 10.6, fill=ORANGE, weight="600")
cable(628, 126, 646, 126, ORANGE, 5)          # oracle -> tunnel panel
rrect(650, 98, 300, 58, "#ffffff", stroke=PURPLE, rx=10, sw=1.4)
txt(666, 120, "Pangolin TUNNEL (Cloudflare-fronted)", 12.5, weight="bold")
txt(666, 138, "Newt client on Bolex .8  +  Newt on N355 .31", 11, fill=DIM)
txt(666, 151, "public: *.bentomo.es / *.bolex.es / *.benthem.es", 10, fill=PURPLE, style="italic")
cable(800, 156, 800, 174, ORANGE, 5, )        # tunnel -> edge strip
chip(990, 106, 250, 21, "home WAN 85.55.68.44 (static)", LAV, PURPLE, size=11)
chip(1252, 106, 240, 21, "home LAN 192.168.2.0/24", MINT, GREEN, size=11)
txt(990, 152, "2.5 GbE switch (Mercusys MS108GS) between hosts and LAN", 10.8, fill=DIM)

# ---------------------------------------------------------------- edge strip
edge = [
    ("OPNsense — router/firewall", "VM 100 on N355", GREEN),
    ("NPMPlus (reverse proxy)", ".100", BLUE),
    ("Authelia (SSO/2FA)", ".20", BLUE),
    ("VRRP VIP .3 — HTTP", "keepalived", RED),
    ("VRRP VIP .4 — DNS", "keepalived", RED),
    ("Nebula-sync (Pi-hole sync)", ".43", PURPLE),
]
rrect(24, 178, 1632, 52, MINT, stroke=GREEN, rx=12)
txt(40, 200, "HOME EDGE", 11, weight="800", fill=GREEN)
x = 42
for lab, sub, c in edge:
    chip(x, 210, 252, 20, f"{lab} · {sub}", "#ffffff", c, size=10.3)
    x += 260

# ================================================================= host panels
top = 246
PANEL_H = 400
# ---------- BOLEX ----------
bw = 1108
rrect(24, top, bw, PANEL_H, "#ffffff", stroke=STROKE, rx=14, sw=1.5)
rrect(24, top, bw, 40, MINT, stroke=STROKE, rx=14)
txt(42, top + 26, "BOLEX — Proxmox main host · 192.168.2.5", 15.5, weight="bold")
txt(340, top + 26, "Ryzen 9 5900X · 128 GB DDR4-3200 (4×32 Crucial Pro) · RTX 4060 Ti 16 GB (→ GPU VM)", 11.6, fill=DIM)
txt(1100, top + 26, "rack: 10\" Tecmojo 9U (ordered 30/11)", 10.4, fill=GREEN, anchor="end", weight="600")

py = top + 54
pools = [
    ("rpool — 1 TB NVMe", "Proxmox host OS", BLUE, 188),
    ("tank-fast — 2 TB NVMe", "all VM/LXC zvols", TEAL, 204),
    ("tank-immich — 1 TB FireCuda", "Immich library", PURPLE, 206),
    ("tank-media — 3×12 TB RAIDZ1", "movies · music · photos", ORANGE, 226),
    ("tank-backup — 3×3 TB RAIDZ1", "backups (vzdump/restic)", RED, 232),
]
px = 40
for name, role, c, w2 in pools:
    rrect(px, py, w2, 34, "#f8fafd", stroke=c, rx=8)
    txt(px + 8, py + 15, name, size=10.2, weight="bold", fill=c)
    txt(px + 8, py + 29, role, size=9.2, fill=DIM)
    px += w2 + 9  # total 1072 ≤ 1076 inside panel

vy = py + 46
vmw = (bw - 96) / 4 - 10
def vm_card(x, y, title, ip, body, extra, c):
    rrect(x, y, vmw, 120, "#fbfcfe", stroke=c, rx=10)
    txt(x + 12, y + 20, title, size=12.2, weight="bold")
    txt(x + vmw - 12, y + 20, ip, size=10.5, fill=c, anchor="end", weight="600")
    yy = y + 38
    for ln in body:
        if ln:
            txt(x + 12, yy, ln, size=9.7, fill=INK)
        yy += 12
    if extra:
        chip(x + 12, y + 88, extra[0], 20, extra[1], "#fff", c, size=9.5)

vm_card(40, vy, "GPU VM — Plex & AI", "VM 100 · .30",
        ["Plex · Ollama · OpenWebUI · LiteLLM", "Qdrant · Immich (ML) · Tika · TTS",
         "15 containers · RTX 4060 Ti PT", "VRAM: Plex+Ollama ≈ 8.6 / 16 GB"],
        (218, "priority: Ollama · Plex · Immich"), RED)
vm_card(40 + (vmw + 10), vy, "ai-agents — the brain", "VM 105 · .60",
        ["Skynet (Alex) · Ulises (Olga)", "Superman (Junell) · Jarvis (R.)",
         "Erin legal subagent · Ignacio", "Hermes · Honcho · Wiki · Nesquena"],
        (232, "15 native systemd services"), PURPLE)
vm_card(40 + 2 * (vmw + 10), vy, "Nextcloud AIO", "VM 101 · .70",
        ["nube.bentomo.es", "EuroOffice editing", "planned M365 replacement", "8 GB", ""],
        None, TEAL)
vm_card(40 + 3 * (vmw + 10), vy, "Windows Server", "VM 102 · .25",
        ["MCP automation host only", "downloads moved to LXCs ↓", "", "16 GB", ""],
        None, BLUE)

ly = vy + 138
txt(40, ly, "23 LXCs — 192.168.2.x", 12, weight="800", fill=DIM)
lx = ly + 10
cols = [
    ("MEDIA PIPELINE", RED, ["Gluetun + qBittorrent .84 (VPN)", "Radarr/Sonarr/Prowlarr .85",
                             "Jackett .87 · FlareSolverr .88", "→ promote → Plex (host :8765)",
                             "Seerr .41 · Wizarr .42 · Tautulli .80"]),
    ("PUBLIC / WEB", BLUE, ["bolex.es .83 · presentations .92", "BolexTV tuner .93 · tasks .95",
                            "atlas .97 · cuentos .96", "crafty-mc .62 (Minecraft + map)",
                            "crawl4ai .90 · kometa .91"]),
    ("UTILITIES", TEAL, ["searxng .53 · metube .52", "dawarich .81 · convertx .82",
                         "onedrive-sync .54 · openwa .94", "newt .8 (Pangolin tunnel)", ""]),
]
cwid = (bw - 96) / 3 - 8
for i, (head, c, lines) in enumerate(cols):
    x0 = 40 + i * (cwid + 8)
    rrect(x0, lx, cwid, 118, "#f8fafd", stroke=c, rx=8)
    txt(x0 + 10, lx + 17, head, 10.3, weight="800", fill=c)
    yy = lx + 34
    for ln in lines:
        if ln:
            txt(x0 + 10, yy, ln, size=9.8)
        yy += 13

# ---------- N355 ----------
nxx = 24 + bw + 16
nw = 1632 - bw - 40  # ~484
rrect(nxx, top, nw, PANEL_H, "#ffffff", stroke=STROKE, rx=14, sw=1.5)
rrect(nxx, top, nw, 40, SAND, stroke=STROKE, rx=14)
txt(nxx + 18, top + 26, "N355 — Proxmox edge host · .10", 15, weight="bold")
txt(nxx + 18, top + 55, "Intel i3-N355 · 32 GB · 2×1 TB M.2 NVMe", 11.3, fill=DIM)
chip(nxx + nw - 168, top + 12, 156, 18, "rpool + VM-Apps", "#fff", YELLOW, size=9.3, ty=top + 25)
vy2 = top + 70
rrect(nxx + 14, vy2, nw - 28, 62, "#fbfcfe", stroke=GREEN, rx=9)
txt(nxx + 26, vy2 + 18, "OPNsense — router/firewall", 12, weight="bold")
txt(nxx + 26, vy2 + 33, "VM 100 · gateway · WAN bridge", 9.7, fill=DIM)
txt(nxx + 26, vy2 + 48, "home edge: Pangolin + LAN firewall", 9.7, fill=DIM)
rrect(nxx + 14, vy2 + 70, nw - 28, 44, "#fbfcfe", stroke=YELLOW, rx=9)
txt(nxx + 26, vy2 + 88, "Home Assistant — VM 102", 12, weight="bold")
txt(nxx + 26, vy2 + 102, "smart home hub + automations", 9.7, fill=DIM)
txt(nxx + 14, vy2 + 134, "17 LXCs", 12, weight="800", fill=DIM)
rows = [
    ("Pi-hole v6", ".7", GREEN), ("Vaultwarden ⭐", ".50", PURPLE),
    ("NPMPlus", ".100", BLUE), ("Authelia", ".20", BLUE),
    ("Guacamole", ".11", TEAL), ("Homer", ".40", BLUE),
    ("Uptime-Kuma", ".44", ORANGE), ("Beszel", ".45", ORANGE),
    ("it-tools", ".46", TEAL), ("speedtest", ".47", TEAL),
    ("theme-park", ".48", TEAL), ("nebula-sync", ".43", PURPLE),
    ("dockhand", ".49", BLUE), ("cloudflare-ddns", ".131", BLUE),
    ("pve-ups (NUT)", ".107", RED), ("printscan", ".229", TEAL),
    ("newt (Pangolin)", ".31", PURPLE),
]
col_w = (nw - 40) / 2
for i, (name, ip, c) in enumerate(rows):
    col = i // 9
    row = i % 9
    x0 = nxx + 20 + col * col_w
    y0 = vy2 + 156 + row * 19.5
    out.append(f'<circle cx="{x0}" cy="{y0 - 3}" r="3.2" fill="{c}"/>')
    txt(x0 + 10, y0, name, size=9.9)
    txt(x0 + col_w - 16, y0, ip, size=9.6, fill=DIM, anchor="end", weight="600")
txt(nxx + 14, vy2 + 156 + 9 * 19.5 + 4, "Vaultwarden main · pass.bentomo.es (daily 07:00 sync)",
    9.2, fill=PURPLE, style="italic")

# ================================================================= bottom band
by = top + PANEL_H + 22
pw = 430
rrect(24, by, pw, 216, MINT, stroke=GREEN, rx=14)
txt(42, by + 24, "RASPBERRY PI FLEET — DNS & backup safety", 12.5, weight="800", fill=GREEN)
def pi_card(x, y, title, sub, lines, c):
    rrect(x, y, 180, 118, "#ffffff", stroke=c, rx=9)
    out.append(f'<rect x="{x + 10}" y="{y + 12}" width="22" height="16" rx="3" fill="{c}" opacity="0.35"/>')
    for i in range(4):
        out.append(f'<rect x="{x + 11 + i * 5}" y="{y + 14}" width="3" height="12" fill="{c}"/>')
    txt(x + 42, y + 24, title, size=12, weight="bold")
    txt(x + 42, y + 38, sub, size=10, fill=DIM)
    yy = y + 54
    for ln in lines:
        if ln:
            txt(x + 10, yy, ln, size=9.4)
        yy += 12.5
pi_card(40, by + 38, "PiNet1 · .200", "1.8 GB · primary",
        ["Pi-hole v6 · primary DNS", "PiVPN · Vaultwarden copy", "SearXNG copy · Restic",
         "netconsole kernel log → .60"], GREEN)
pi_card(238, by + 38, "PiNet2 · .205", "1.8 GB · backup",
        ["Pi-hole v6 standby", "Vaultwarden + SearXNG", "Restic", ""], GREEN)
out.append(f'<path d="M222,{by + 96} C 228,{by + 86} 232,{by + 106} 236,{by + 96}" '
           f'fill="none" stroke="{GREEN}" stroke-width="3.5" stroke-dasharray="5 4"/>')
chip(40, by + 164, 180, 20, "nebula-sync keeps 3 nodes", "#ffffff", GREEN, size=9.8)
chip(238, by + 164, 180, 20, "Keepalived VIPs .3 / .4", "#ffffff", GREEN, size=9.8)

sxx = 24 + pw + 16
sww = 1632 - pw - 40  # ~1162
rrect(sxx, by, sww, 216, "#ffffff", stroke=STROKE, rx=14)
txt(sxx + 18, by + 24, "ALSO IN THE BOX", 12.5, weight="800", fill=DIM)
extras = [
    ("WD Elements 12 TB (USB)", "3rd copy — PAUSED (chkdsk)", SAND, YELLOW),
    ("Backups", "vzdump nightly · 14-job plan", MINT, GREEN),
    ("UPS", "NUT · graceful shutdown", PINK, RED),
    ("JetKVM", "remote console", SKY, BLUE),
    ("Samba shares", "documents · media · immich", LAV, PURPLE),
    ("Immich backups", "03:00 timer → tank-backup", LAV, PURPLE),
]
cw3, ch3 = 360, 34
gx = sxx + (sww - (3 * cw3 + 2 * 16)) / 2
for i, (lab, sub, f, a) in enumerate(extras):
    ex = gx + (i % 3) * (cw3 + 16)
    eyy = by + 38 + (i // 3) * 42
    rrect(ex, eyy, cw3, ch3, f, stroke=a, rx=8)
    txt(ex + 12, eyy + 14.5, lab, size=10.3, weight="bold", fill=a)
    txt(ex + 12, eyy + 27.5, sub, size=9.2, fill=DIM)
yy = by + 148
txt(sxx + 18, yy - 2, "Key flows:", 10.5, weight="800", fill=DIM)
flow = [("Seerr → arr → qBitt (VPN) → promote → Plex", RED),
        ("phones/PCs ⇄ Immich · Nextcloud · Vaultwarden", TEAL),
        ("agents (TG/WebUI) → Hermes on VM 105 .60", PURPLE)]
for lab, c in flow:
    out.append(f'<circle cx="{sxx + 24}" cy="{yy + 4}" r="3.5" fill="{c}"/>')
    txt(sxx + 34, yy + 8, lab, size=10.2)
    yy += 15.5

# ================================================================= footer
fy = H - 56
out.append(f'<line x1="24" y1="{fy}" x2="{W - 24}" y2="{fy}" stroke="{STROKE}" stroke-width="1"/>')
legend = [("Internet / tunnel", ORANGE), ("LAN 2.5 GbE", BLUE), ("VPN", PURPLE),
          ("media flow", RED), ("Pi sync / failover", GREEN)]
lx2 = 28
for lab, c in legend:
    out.append(f'<rect x="{lx2}" y="{fy + 14}" width="30" height="5" rx="2.5" fill="{c}"/>')
    txt(lx2 + 36, fy + 20, lab, size=10, fill=DIM)
    lx2 += 136 + len(lab) * 4
txt(W - 28, fy + 20, "github.com/Bolex80/Complete-AI-Media-Center-Home-Lab · BentomoNET 2026-12 v3", 10, fill=DIM, anchor="end")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
       f'viewBox="0 0 {W} {H}">\n' + "\n".join(out) + "\n</svg>")
svg_path = "/home/alex/projects/complete-ai-media-center-home-lab/scripts/bentomonet-20261209-v3.svg"
with open(svg_path, "w") as f:
    f.write(svg)
print(svg_path, os.path.getsize(svg_path), svg.count("<text"), "text nodes")
