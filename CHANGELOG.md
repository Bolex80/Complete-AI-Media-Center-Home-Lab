# Changelog

| Date | Milestone |
|------|-----------|
| 2009 | Project begins with Windows Media Center |
| 2010s | XBMC → Kodi → Plex evolution |
| 2024–2025 | Layered Windows 11 / Hyper-V / VMware / WSL2 / Proxmox stack reaches full complexity |
| 2026-04-24 | Hermes Agent, Benthem Wiki, and Honcho memory layer established |
| 2026-04-27 | Primary model switches to `deepseek-v4-flash` |
| 2026-05-08 | Wiki established; `kimi-k2.6` tested |
| 2026-05-13 | OpenRouter fallback (`nemotron-3-super-120b`) configured |
| 2026-06-06 | Primary model switches to `kimi-k2.6:cloud`; SSH to BOLEX moves to port 2222 |
| 2026-06-07 | Bidirectional agent comms v3 (NDJSON file protocol) deployed |
| 2026-06-12 | **Major migration**: Hermes/Honcho/Wiki/Bridge/Direct Comm move from WSL2 Docker to native systemd on `ai-agents` (192.168.2.60) |
| 2026-06-13 | Primary model upgraded to `kimi-k2.7-code:cloud` |
| 2026-06-15 | Nesquena WebUI migrated to native systemd |
| 2026-06-17 | Host/VM renamed from `openclaw` to `ai-agents`; user from `clawdio` to `alex` |
| 2026-06-22 | Local fallback `gemma4:e4b-128k` added; Honcho embeddings regenerated |
| 2026-08-01 | Oracle Cloud consolidated to single `bolex-cloud` VPS |
| 2026-08-10 | **BOLEX main server migrated from Windows 11 to Proxmox VE + ZFS** |
| 2026-08-15 | Immich external libraries moved to `tank-media/Pictures`; real-time backup watcher activated |
| 2026-08-17 | Nextcloud AIO moved to VM 101 (192.168.2.70); backup timers formalized; MeTube verified on LXC 203 |
| 2026-08-18 | OneDrive ↔ `tank-fast/documents` rclone bisync implemented on LXC 214 |
| 2026-08-19 | GitHub repo restructured into current + historical tracks; wiki corrected (`ai-agents` = VM 105, model stack, Pangolin/NPMPlus topology) |
| 2026-08-24 | WD Elements 9.1 TB USB drive added as a removable third backup-copy target |
| 2026-08-27 | Proxmox Backup Server (LXC 107 on N355) retired — its VMID was later reused for the `pve-ups` LXC |
| 2026-09-12 | Rack tidy-up project started; `## Hardware Specs` restored to the main README |
| 2026-09-14 | Switch (Mercusys MS108GS-M2) and power-consumption figures documented |
| 2026-09-30 | All fleet hosts unified on the Europe/Madrid timezone |
| 2026-10-05 | Nine utility LXCs (homer, vaultwarden, uptime-kuma, beszel, it-tools, speedtest, theme-park, nebula-sync, dockhand) migrated Bolex → N355; LXC 221 retired |
| 2026-10–11 | Media acquisition moved off the Windows Server VM onto dedicated LXCs (Gluetun + qBittorrent `.84`, the *arr suite `.85`, Jackett `.87`, FlareSolverr `.88`) |
| 2026-10-27 | Main server RAM upgrade ordered: 4 × 32 GB (128 GB, board maximum) |
| 2026-11-05 | **RAM installed and proven: 128 GB at 3200 MT/s** (one defective kit RMA'd); memory re-divided around ZFS ARC; gpu-vm at 32 GiB, ai-agents at 24 GiB |
| 2026-11-30 | vzdump retention overhauled (`tank-backup` 90 % → 60 %); Dawarich backup split into its own 08:00 job; LXC 231 (atlas) added to backups; 10-inch 9U rack tidy-up ordered |
| 2026-12-06 | `tank-fast` re-provisioned on its 2 TB NVMe; every VM now boots from zvols on that pool (incl. re-provisioned VM 105) |
| 2026-12-09 | **Full fleet documentation refresh** — hardware (128 GB), storage/pool layout, host + LXC inventories, agent roster, backup jobs, media pipeline and per-service runbooks corrected against live state |
| 2026-12-09 | **BentomoNET technical map added** as a third diagram ([`images/BentomoNET-2026-12.png`](images/BentomoNET-2026-12.png), hand-coded SVG from live-verified data: both Proxmox hosts, 6 VMs, 40 LXCs, Pi fleet, Oracle edge path); the illustrated diagrams remain the primary ones |
| 2026-12-10 | **Detailed network diagram updated to the current architecture** — new illustrated map [`images/BentomoNET-2026-12-illustrated.jpg`](images/BentomoNET-2026-12-illustrated.jpg) (image generator, styled on the 2025 cartoon; every label verified against the live inventory) replaces the 2025-era cartoon, which is archived at `.old/images/BentomoNET-2025.png` |
