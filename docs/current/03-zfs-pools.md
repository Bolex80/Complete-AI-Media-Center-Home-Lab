# ZFS Pools

All storage on the Proxmox hosts is managed with ZFS.

## Pool layout on Bolex

| Pool | Devices | Role | Compression | Notes |
|------|---------|------|-------------|-------|
| `rpool` | 1 × 1 TB NVMe | Proxmox root | on | OS and local VM/LXC metadata |
| `tank-fast` | 1 × 2 TB NVMe | Fast VM/LXC disks, DBs | on | Single-disk performance pool — every VM boots from zvols here |
| `tank-immich` | 1 × 1 TB NVMe (Seagate FireCuda 530) | Immich-managed library | on | Single fast NVMe for photos (replaces the former mirror) |
| `tank-media` | 3 × 12 TB HDD (RAIDZ1) | Media, pictures, documents mirror | on | Bulk storage for movies, TV, music, pictures |
| `tank-backup` | 3 × 3 TB HDD (RAIDZ1) | Backup target | on | Strict backup-only pool, not shared |

N355 has its own single-disk pools: `rpool` (host OS) and `VM-Apps` (guest data).

## Datasets of note

| Dataset | Pool | Purpose |
|---------|------|---------|
| `tank-fast/vm` | tank-fast | Proxmox zvol storage for all VM disks (gpu-vm, nextcloud, Windows, ai-agents) |
| `tank-media/multimedia/Music` | tank-media | Music library (MeTube downloads + curated) |
| `tank-media/Pictures` | tank-media | Immich external library (All-Years, Fotos-Boda, Hugo, Marcos, Sofia) |
| `tank-media/backup` | tank-media | Secondary app-config and security backups |
| `tank-fast/documents` | tank-fast | Live documents (OneDrive sync source) |
| `tank-backup/immich` | tank-backup | 3rd copy of Immich library |
| `tank-backup/Pictures` | tank-backup | 3rd copy of pictures |
| `tank-backup/music` | tank-backup | Music backup |
| `tank-backup/vm` | tank-backup | Proxmox vzdump images |

## SMB shares

| Share | Dataset | Access |
|-------|---------|--------|
| `tank-fast-documents` | `tank-fast` documents | RW (OneDrive-sync source) |
| `tank-media` | `tank-media` | RW |
| `tank-immich` | `tank-immich` | RW |
| `external-backup` | WD Elements USB mount | RW |

`tank-backup` is intentionally **not shared**.

## Useful commands

```bash
# Pool status
zpool status

# Space usage
zfs list -o name,used,available,referenced,mountpoint

# Snapshots
zfs list -t snapshot | head

# Create manual snapshot
zfs snapshot tank-media@pre-change-$(date +%Y%m%d-%H%M)
```
