# Current Architecture

> This is the 2026 post-migration architecture. For the pre-2026 Windows/WSL/VMware design, see [`docs/historical/2025-windows-wsl-era/`](docs/historical/2025-windows-wsl-era/).

> Refreshed against the live fleet on **2026-12-09**.

## Overview

The Benthem home lab is now a **Proxmox-first, ZFS-backed, LXC/VM-based** stack. The agent layer runs natively on a dedicated VM, and public traffic enters through a Pangolin Zero Trust gateway on Oracle Cloud.

```
Internet
   │
   ▼
┌─────────────────────────────────────────┐
│  Oracle Cloud: bolex-cloud (79.72.49.182) │
│  Pangolin + Gerbil + Traefik + CrowdSec   │
└─────────────────────────────────────────┘
   │ Gerbil WG tunnel
   ▼
┌─────────────────────────────────────────┐
│  LAN: 192.168.2.0/24                    │
│                                         │
│  Proxmox Bolex (.5) — 4 VMs, 23 LXCs    │
│   ├── VM 100  gpu-vm (.30, 32 GiB)      │
│   ├── VM 101  nextcloud (.70, 8 GiB)    │
│   ├── VM 102  Windows Server (.25)      │
│   ├── VM 105  ai-agents (.60, 24 GiB)   │
│   └── LXCs: newt, seerr, wizarr,        │
│       metube, tautulli, searxng,        │
│       onedrive-sync, dawarich, convertx,│
│       bolex-es, gluetun, arr-suite,     │
│       jackett, flaresolverr, crawl4ai,  │
│       kometa, presentations, tuner,     │
│       crafty-mc, openwa, atlas,         │
│       cuentos, benthem-tasks            │
│                                         │
│  Proxmox N355 (.10) — 2 VMs, 17 LXCs    │
│   ├── VM 100  OPNSense (12 GiB)         │
│   ├── VM 102  Home-Assistant (6 GiB)    │
│   └── LXCs: npmplus, pihole, authelia,  │
│       guacamole, cloudflare-ddns,       │
│       pve-ups, newt, homer,             │
│       vaultwarden (main), uptime-kuma,  │
│       beszel, it-tools, speedtest,      │
│       theme-park, nebula-sync, dockhand,│
│       printscan                         │
│                                         │
│  Raspberry Pi fleet (.200, .205)        │
│   Pi-Hole v6, PiVPN, Vaultwarden +      │
│   SearXNG replicas                      │
└─────────────────────────────────────────┘
```

## Host inventory

| Host | IP / ID | Role | OS / runtime |
|------|---------|------|--------------|
| **Bolex** | `192.168.2.5` | Main Proxmox host, 5 ZFS pools, SMB, 4 VMs + 23 LXCs | Proxmox VE |
| **N355** | `192.168.2.10` | Secondary Proxmox host; OPNsense firewall + Home Assistant VMs; 17 LXCs | Proxmox VE |
| **ai-agents** | VM 105, `.60` | Agent gateway — Skynet + family agents, Hermes, Honcho, Wiki, Nesquena, Bridge API, Direct Comm (15 systemd services) | Ubuntu, native systemd |
| **gpu-vm** | VM 100, `.30` | Plex, Ollama, Immich, Qdrant, LiteLLM, Open WebUI + friends, RTX 4060 Ti passthrough (15 Docker containers) | Ubuntu, Docker |
| **nextcloud** | VM 101, `.70` | Nextcloud AIO + EuroOffice | Ubuntu, Docker |
| **Windows Server** | VM 102, `.25` | Windows-side tooling (MCP server). Formerly the media-acquisition box — see [`docs/current/06-windows-download-vm.md`](docs/current/06-windows-download-vm.md) | Windows Server 2025 |

## Service inventory (2026-12)

| Where | Count | What |
|-------|-------|------|
| Bolex LXCs | 23 | media pipeline, downloader, self-hosted sites, AI tooling, agent comms |
| N355 LXCs | 17 | edge auth stack, dashboards, monitoring, utilities |
| Proxmox VMs | 6 (4 + 2) | gpu-vm, nextcloud, Windows, ai-agents, OPNsense, Home Assistant |
| ai-agents native services | 15 | gateways + WebUIs for 5 agent profiles, Honcho, Wiki, Bridge, Direct Comm |
| GPU VM containers | 15 | Plex, Ollama, Immich (5), Qdrant, LiteLLM, Open WebUI, Tika, TTS, Postgres |
| bolex-cloud (VPS) | ~10 | Pangolin, Gerbil, Traefik, CrowdSec, GeoIP + web projects |
| Raspberry Pis | ~8 | Pi-hole ×2, PiVPN, Vaultwarden ×2, SearXNG ×2, Restic |

## ZFS pools on Bolex

| Pool | Layout | Role |
|------|--------|------|
| `tank-media` | 3 × 12 TB RAIDZ1 | Media, pictures, documents mirror |
| `tank-immich` | 1 × 1 TB NVMe (Seagate FireCuda 530) | Immich-managed library |
| `tank-fast` | 2 TB NVMe | VM/LXC disks (zvols), databases, fast documents |
| `tank-backup` | 3 × 3 TB RAIDZ1 | Backup target for all automated backups |
| `rpool` | 1 TB NVMe | Proxmox host OS |

## Network services

| Service | Host | Notes |
|---------|------|-------|
| Pi-Hole v6 (primary) | PiNet1 `.200` | DNS sinkhole + DHCP |
| Pi-Hole v6 (backup) | PiNet2 `.205` | Nebula-sync replica |
| Pi-Hole v6 (LAN node) | N355 `.7` (LXC 104) | Third fleet node |
| PiVPN / WireGuard | PiNet1 `.200` | Family VPN, UDP 51820 |
| OPNsense | N355 VM 100 (`.1`) | Firewall / router |
| Keepalived VIPs | `.3` (HTTP), `.4` (DNS/VPN) | VRRP failover |

## Reverse proxy topology

Most public services route through **Pangolin** on `bolex-cloud`. A small subset is served directly by **NPMPlus** on N355:

| Domain | Proxy | Backend |
|--------|-------|---------|
| `wiki.benthem.es`, `nube.bentomo.es`, `pass.bentomo.es`, `search.benthem.es`, `stats.bolex.es`, ... | Pangolin | via Gerbil tunnel (Newt clients: Bolex LXC 200 `.8`, N355 LXC 200 `.31`) |
| `auth.bolex.es` | NPMPlus | `192.168.2.20:9091` (Authelia on N355) |
| `guac.bolex.es` | NPMPlus | `192.168.2.11:8080` (Apache Guacamole on N355) |
| `nginx.bolex.es` | NPMPlus | `192.168.2.100:81` (NPMPlus admin) |
| `plex.bolex.es` | NPMPlus | `192.168.2.30:32400` |
| `theme.bentomo.es` | NPMPlus | `192.168.2.48:4443` (ThemePark on N355) |

See [`docs/current/01-network-and-ip-plan.md`](docs/current/01-network-and-ip-plan.md) for the full address plan.

## Agent stack

All standing agents run natively on `ai-agents` VM 105 and share one Honcho memory instance. Each agent has its own gateway + WebUI profile on the same VM.

| Agent | Profile | Person | Role |
|-------|---------|--------|------|
| **Skynet** | `hermes` (+ `default`) | Alex | Orchestrator / main conversational interface (Telegram + Nesquena WebUI) |
| **Ulises** | `olga` | Olga | Olga's assistant |
| **Superman** | `junell` | Junell | Junell's assistant |
| **Jarvis** | `jarvis` | Roberto | Roberto's assistant |
| **Ignacio** | `aquilon` | Ignacio | Ignacio's assistant |

- Model roster: Ollama Cloud hosted models with a local Ollama fallback on the GPU VM. Models rotate frequently — the current table of record lives in the [Benthem Wiki](https://wiki.benthem.es/concepts/model-configuration), not in this repo.
- Coding/delegation subagents run per task: bulk coding on `glm-5.x:cloud`, heavy builds on `kimi-k3.1-pro:cloud`, legal analysis on `kimi-k3`.
- **OpenClaw / Samantha**: retired from the daily path — kept only as the legacy Honcho workspace (`openclaw`) and standby.

## Backup strategy

14 automated backup jobs run daily/weekly across the fleet:

| # | System | Schedule | Target |
|---|--------|----------|--------|
| 1 | Bolex PVE VM/LXC backup (4 VMs + 22 LXCs) | Daily 02:00 | `tank-backup/vm` |
| 2 | Bolex Dawarich LXC 216 (separate job) | Daily 08:00 | `tank-backup/vm` |
| 3 | N355 PVE backup | Daily 02:00 + 23:00 | N355 local pool |
| 4 | N355 → Bolex transfer (`n355-transfer.sh`) | Daily 02:30 (cron) | `tank-backup/vm/n355` |
| 5 | Immich library | Daily 03:00 + 03:45 | `tank-immich` → `tank-media` → `tank-backup` |
| 6 | Pictures (external library) | Daily 04:00 + real-time watcher | `tank-media/Pictures` → `tank-backup/Pictures` |
| 7 | tank-media/backup | Daily 04:30 | `tank-media/backup` → `tank-backup/backup` |
| 8 | Music | Daily 04:45 | `tank-media/multimedia/Music` → `tank-backup/music` |
| 9 | Documents | Daily 05:00 | `tank-fast/documents` → `tank-media` + `tank-backup` |
| 10 | Raspberry Pi Restic | Weekly Sun 02:00 | `tank-backup/restic` |
| 11 | Vaultwarden sync (main on N355 LXC 202) | Daily 07:00 | `tank-backup/Vaultwarden` + Pi replicas |
| 12 | ai-agents app backup | Daily 03:10 | `tank-backup/Agents-backup/AiAgents` |
| 13 | bolex-cloud offsite (pull) | Daily 03:40 | `tank-backup/bolex-cloud` |
| 14 | Pi Restic monitor + external USB off-pool copies | Sun 06:00 / daily 04:10–05:10 | Hermes cron / WD Elements USB |

For details see [`docs/current/10-backup-strategy.md`](docs/current/10-backup-strategy.md) and the [Benthem Wiki backup concept](https://wiki.benthem.es/concepts/backup-mechanisms).

## Where to find more

- Operational runbooks: [`docs/current/services/`](docs/current/services/)
- Network and IP plan: [`docs/current/01-network-and-ip-plan.md`](docs/current/01-network-and-ip-plan.md)
- Proxmox hosts: [`docs/current/02-proxmox-hosts.md`](docs/current/02-proxmox-hosts.md)
- ZFS pools: [`docs/current/03-zfs-pools.md`](docs/current/03-zfs-pools.md)
- GPU VM: [`docs/current/04-gpu-vm.md`](docs/current/04-gpu-vm.md)
- Agent host: [`docs/current/05-ai-agents-host.md`](docs/current/05-ai-agents-host.md)
- Media pipeline: [`docs/current/11-media-pipeline.md`](docs/current/11-media-pipeline.md)
- Living wiki: [https://wiki.benthem.es](https://wiki.benthem.es)
