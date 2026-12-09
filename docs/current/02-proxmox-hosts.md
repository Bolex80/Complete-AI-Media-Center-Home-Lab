# Proxmox Hosts

The fleet is built on two Proxmox VE hosts. *Live-verified 2026-12-09.*

## Bolex (`192.168.2.5`)

The main Proxmox host. Hardware from the old Windows 11 workstation:

- **CPU:** AMD Ryzen 9 5900X
- **RAM:** 128 GB DDR4-3200 (4 × 32 GB Crucial Pro CL22 — the board's maximum; upgraded 05/11/2026)
- **GPU:** NVIDIA RTX 4060 Ti 16 GB (passthrough to gpu-vm)
- **Boot pool:** 1 TB NVMe (`rpool`)
- **Fast VM/LXC pool:** 2 TB NVMe (`tank-fast` — every VM boot disk is a zvol here, after the December 2026 re-provisioning)
- **Media pool:** 3 × 12 TB HDD (`tank-media`, RAIDZ1)
- **Backup pool:** 3 × 3 TB HDD (`tank-backup`, RAIDZ1)
- **Immich pool:** 1 TB NVMe, single Seagate FireCuda 530 (`tank-immich`)
- **SMB shares on the host:** `tank-immich`, `tank-fast-documents`, `tank-media`, `external-backup` (the WD Elements USB drive)

Runs VM 100 (gpu-vm, 32 GiB), VM 101 (nextcloud, 8 GiB), VM 102 (Windows Server 2025, 16 GiB), VM 105 (ai-agents, 24 GiB with a 16 GiB balloon floor), and **23 LXCs** (VMIDs 200–233; VMID 224 was destroyed in November 2026).

> VMIDs are host-scoped: Bolex LXC 229 = `crafty-mc`, while N355 LXC 229 = `printscan`.

## N355 (`192.168.2.10`)

The secondary Proxmox host — networking, edge-auth and monitoring host:

- Intel i3 N355, 32 GB RAM, 2 × 1 TB M.2 NVMe — two single-disk ZFS pools: `rpool` (host OS) and `VM-Apps` (guest data)
- Runs **2 VMs**: VM 100 **OPNSense** router/firewall (12 GiB) and VM 102 **Home-Assistant** (6 GiB)
- Runs **17 LXCs**: NPMPlus (NGINX + CrowdSec, Docker), Pi-hole LAN DNS node (`.7`), Authelia (`.20`), Apache Guacamole (`.11`), cloudflare-ddns (`.131`), pve-ups (`.107`), Newt tunnel client (`.31`), Homer dashboard (`.40`), **Vaultwarden main** (`.50`), uptime-kuma (`.44`), beszel (`.45`), it-tools (`.46`), speedtest (`.47`), theme-park (`.48`), nebula-sync (`.43`), dockhand (`.49`), printscan (`.229`)
- **No PBS** — Proxmox Backup Server was retired on 2026-08-27. N355 guests back up to the local pool, and `n355-transfer.sh` (cron 02:30) rsyncs those dumps off-host to Bolex `tank-backup/vm/n355/`.

## Management URLs

| Host | Proxmox UI |
|------|------------|
| Bolex | `https://192.168.2.5:8006` |
| N355 | `https://192.168.2.10:8006` |

## Backup jobs

| Job | Host | Time | Target |
|-----|------|------|--------|
| `backup-bolex-full` | Bolex | 02:00 | `tank-backup/vm` (retention: keep-last=2, keep-daily=1, keep-monthly=2) |
| `backup-dawarich-216` | Bolex | 08:00 | separate job — excludes the 129 GB tileserver basemap |
| `backup-n355-full` | N355 | 02:00 + 23:00 | N355 local pool |
| `n355-transfer.sh` | N355 | 02:30 (cron) | rsync → Bolex `tank-backup/vm/n355/` |

