# Complete AI Media Center Home Lab

![BOLEX-Intro image](https://github.com/Bolex80/Complete-AI-Media-Center-Home-Lab/blob/main/images/intro-color.png)

<p align="center">
  <a href="CURRENT_ARCHITECTURE.md"><img src="https://img.shields.io/badge/Hosts-2%20Proxmox%20%2B%20VMs%20%2B%20Pi%20fleet-blue" alt="Hosts"></a>
  <a href="docs/current/services"><img src="https://img.shields.io/badge/Services-90%2B-green" alt="Services"></a>
  <a href="docs/historical/2025-windows-wsl-era"><img src="https://img.shields.io/badge/Historical-2025%20Windows%2FWSL%20stack-orange" alt="Historical"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Updated-Dec%202026-informational" alt="Updated"></a>
</p>

## What is this?

A personal, self-hosted home lab built around privacy, AI agents, and media. It began in 2009 with Windows Media Center, moved through XBMC, Kodi, and Plex, and has since grown into a multi-agent, multi-server platform that handles cloud storage, media management, DNS, VPN, password management, AI inference, and more.

In **2026 the stack underwent a major consolidation**: the Windows 11 + Hyper-V + VMware + WSL2 layer cake was replaced with **Proxmox VE + ZFS**, and the agent core moved from a Docker container on WSL2 to native systemd services on a dedicated VM.

| Document | Purpose |
|----------|---------|
| **[`CURRENT_ARCHITECTURE.md`](CURRENT_ARCHITECTURE.md)** | The present-day architecture: Proxmox, ZFS, LXCs, VMs, agents, Pangolin edge, and backups. |
| **[`EVOLUTION.md`](EVOLUTION.md)** | 2009 → 2026 story: why the lab was built, what changed, and why the 2026 migration happened. |
| **[`CHANGELOG.md`](CHANGELOG.md)** | Dated milestones and major changes. |
| **[`docs/current/`](docs/current/)** | Runbooks and service docs for the current stack. |
| **[`docs/historical/2025-windows-wsl-era/`](docs/historical/2025-windows-wsl-era/)** | Preserved snapshot of the old Windows/WSL/VMware design, including the original 52 compose files. |

## Quick status

*Refreshed against the live fleet on **2026-12-09**.*

| Layer | Current platform |
|-------|------------------|
| Edge / Zero Trust | Oracle Cloud `bolex-cloud` with Pangolin + Gerbil + Traefik + CrowdSec |
| Main hypervisor | Proxmox VE on `Bolex` (`.5`) — 5 ZFS pools, 4 VMs, 23 LXCs |
| Secondary hypervisor | Proxmox VE on `N355` (`.10`) — OPNsense VM 100, Home Assistant VM 102, 17 LXCs |
| Agent core | `ai-agents` VM 105 (`.60`) — Skynet + family agents, Hermes, Honcho, Wiki, Nesquena natively |
| GPU workloads | GPU VM (`.30`) — Plex, Ollama, Immich, Qdrant, LiteLLM, Open WebUI, Tika |
| Media pipeline | Bolex LXCs — qBittorrent behind Gluetun, the *arr suite, Jackett, FlareSolverr → event-driven promotion to Plex |
| Personal cloud | Nextcloud AIO VM 101 (`.70`) |
| DNS / VPN | PiNet1 (`.200`) / PiNet2 (`.205`) + a Pi-hole node on N355 + OPNsense |
| Public web projects | bolex.es, tv.bolex.es, ampaelpinar.com, presentations.benthem.es |

## Hardware Specs

*Current as of 09/12/2026. The physical fleet behind the lab — still on the TV-cabinet shelf; a 10-inch 9U rack tidy-up is ordered and assembly is pending.*

### Main Server 🖥️
- **CPU:** AMD Ryzen 9 5900X
- **RAM:** 128 GB DDR4-3200 (4 × 32 GB Crucial Pro CL22 — the board's maximum; upgraded Nov 2026)
- **GPU:** NVIDIA RTX 4060 Ti 16GB VRAM
- **Motherboard:** ASRock Taichi B550
- **Storage (physical disks → ZFS pools):**
  - 1 TB NVMe → `rpool` (Proxmox host OS)
  - 2 TB NVMe → `tank-fast` (all VM/LXC disks, databases, fast documents)
  - 1 TB NVMe (Seagate FireCuda 530) → `tank-immich` (Immich photo library)
  - 3× 12TB HDD (RAIDZ1) → `tank-media` (main media, pictures, documents mirror)
  - 3× 3TB HDD (RAIDZ1) → `tank-backup` (backup-only pool)
  - 9.1 TB WD Elements USB drive for a detachable third copy of pictures / music / documents / backups
- **Other:** Blu-ray RE drive (legacy), 2× 2.5GbE adapters, silent-padding tower case.

### Complementary Servers 🤖
- **Router / Secondary hypervisor:** Intel i3 N355, 32GB RAM, 2× 1TB M.2 SSD — [Proxmox](https://www.proxmox.com/en/) VE (2 VMs, 17 LXCs) + [OPNsense](https://opnsense.org/) firewall.
- **Main Raspberry Pi 4 (2GB):** [Pi-hole](https://pi-hole.net/) v6 primary DNS/DHCP, [WireGuard + PiVPN](https://www.pivpn.io/), [Vaultwarden](https://github.com/dani-garcia/vaultwarden) + SearXNG replicas, weekly Restic backup.
- **Secondary Raspberry Pi 4 (2GB):** same specs — Pi-hole backup, replicas, Restic backup.

Both Pis live in a [GeekPi Cluster Case](https://www.amazon.com/GeeekPi-Raspberry-Cluster-Cooling-Heatsink/dp/B07MW3GM1T) (mini pi-rack).

### Additional Hardware
- **Firewall:** [CWWK Intel i3 N355](https://cwwk.net/products/12th-gen-intel-firewall-mini-pc-alder-lake-i3-n305-8-core-n200-n100-fanless-soft-router-proxmox-ddr5-4800mhz-4xi226-v-2-5g), 4× 2.5G Ethernet, fanless
- **Switch:** Mercusys MS108GS-M2 — 2.5 Gigabit, 8-port, 2.5 Gbps, Ethernet RJ45, metal case, plug-and-play, NAS 2.5G ([Amazon](https://www.amazon.es/dp/B0FRHJXYR2))
- **WiFi:** [Xiaomi Mesh System AX3000](https://www.mi.com/global/product/xiaomi-mesh-system-ax3000/) (access-point mode)
- **KVM:** [JetKVM](https://jetkvm.com/) remote controller
- **Cooling:** 3× 14" USB power fans
- **UPS 1:** [CyberPower VP1000ELCD](https://www.cyberpower.com/eu/en/product/sku/vp1000elcd) — networking + Pis (~40 min)
- **UPS 2:** [Schneider Electric APC Back-UPS 1200VA](https://www.se.com/il/en/product/BX1200MI-GR/apc-backups-1200va-230v-avr-schuko-sockets/) — main server (~10 min)

### Power Consumption
- **Network equipment:** 60–80W average (routers, Pis, switch, KVM, external HD)
- **Main server idle:** 160–250W semi-idle (up to 350W under GPU load)
- **Total average:** 220–330W semi-idle

## Living documentation

The detailed, day-to-day operational truth lives in the **Benthem LLM Wiki** at [https://wiki.benthem.es](https://wiki.benthem.es). This repository provides a stable public narrative, historical reference, and runbook snapshot.

## Contributing / Forking

This is a personal homelab. Feel free to fork and adapt for your own setup, but please keep credentials, API keys, and passwords out of any commits. Use environment variables and the templates provided in the historical section as a starting point.

---

<p align="center">
  <i>Built with passion for self-hosting and privacy</i>
</p>

---

## Network Diagrams

High level architecture:
![BOLEX-NET](https://github.com/Bolex80/Complete-AI-Media-Center-Home-Lab/blob/main/images/Bolex-NET.png)

Detailed network infrastructure — current architecture (December 2026):
![BOLEX-NETWORK](https://github.com/Bolex80/Complete-AI-Media-Center-Home-Lab/blob/main/images/BentomoNET-2026-12-illustrated.jpg)

Current technical map (2026-12 — generated from live-verified host data):
![BentomoNET 2026-12](https://github.com/Bolex80/Complete-AI-Media-Center-Home-Lab/blob/main/images/BentomoNET-2026-12.png)

> Superseded diagrams are kept out of the way but not lost: the 2025 cartoon replaced by the one above is archived at [`.old/images/BentomoNET-2025.png`](.old/images/BentomoNET-2025.png), and the legacy Windows/WSL/VMware-era diagram is preserved as [`Bolex-NET-legacy.png`](images/Bolex-NET-legacy.png).
