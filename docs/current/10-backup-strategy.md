# Backup Strategy

The backup strategy is **layered and automated**: VM images, Restic dedup, and rsync timers cover different failure modes. *Canonical list synced with the wiki's backup-mechanisms page on 2026-11-30; re-verified 2026-12-09.*

## Jobs

| # | System | Managed by | Schedule | Source → Target |
|---|--------|------------|----------|-----------------|
| 1 | Bolex PVE VM/LXC backup (4 VMs + 22 LXCs) | Proxmox vzdump | Daily 02:00 | all guests → `tank-backup/vm` (retention: keep-last=2, keep-daily=1, keep-monthly=2) |
| 2 | Bolex Dawarich LXC 216 | Proxmox vzdump (separate job) | Daily 08:00 | excludes the 129 GB tileserver basemap; avoids the 02:00 vzdump lock |
| 3 | N355 PVE VM/LXC backup | Proxmox vzdump | Daily 02:00 + 23:00 | N355 guests → N355 local pool |
| 4 | N355 off-host transfer | `n355-transfer.sh` cron | Daily 02:30 | N355 local dumps → Bolex `tank-backup/vm/n355` (`--delete`) |
| 5 | Immich library | systemd timers | Daily 03:00 + 03:45 | `tank-immich` → `tank-media/immich` → `tank-backup/immich` |
| 6 | Pictures (external library) | systemd timer + inotify watcher | Daily 04:00 + real-time | `tank-media/Pictures` → `tank-backup/Pictures` |
| 7 | tank-media/backup | systemd timer | Daily 04:30 | `tank-media/backup` → `tank-backup/backup` |
| 8 | Music | systemd timer | Daily 04:45 | `tank-media/multimedia/Music` → `tank-backup/music` |
| 9 | Documents | systemd timer | Daily 05:00 | `tank-fast/documents` → `tank-media/documents` + `tank-backup/documents` |
| 10 | Raspberry Pi Restic | Pi local cron | Weekly Sun 02:00 | PiNet1 + PiNet2 → `tank-backup/restic` via SMB |
| 11 | Vaultwarden sync (main on N355 LXC 202) | Bolex cron | Daily 07:00 | LXC 202 → `tank-backup/Vaultwarden` + both Pi replicas |
| 12 | ai-agents app backup | user cron | Daily 03:10 | `hermes_data` + `.hermes` + `workspace` → `tank-backup/Agents-backup/AiAgents` |
| 13 | bolex-cloud offsite (pull) | ai-agents cron | Daily 03:40 Madrid | `bolex-cloud:backups/` → `tank-backup/bolex-cloud` |
| 14 | Pi Restic monitor + external USB off-pool copies | Hermes cron / systemd timers | Sun 06:00 / daily 04:10–05:10 | monitor PiNet restic repos / `tank-media` + documents → WD Elements USB |

Proxmox Backup Server (PBS) was **retired on 2026-08-27** — every guest it covered is already copied off-host by jobs 1–4.

## Quick checks (on Bolex host)

```bash
# Recent PVE dumps
ls -laht /mnt/tank-backup/vm/dump/ | head

# Recent Immich library logs
tail -3 /var/log/immich-library-sync.log
tail -3 /var/log/immich-library-backup.log

# Active timers
systemctl list-timers immich-library-sync immich-library-backup pictures-backup media-backup-to-tank-backup music-backup documents-sync --no-pager
```

## Known gaps

| # | System | Status |
|---|--------|--------|
| 1 | Honcho file-level dump (ai-agents) | Missing — covered by the VM image backup |
| 2 | OPNSense config export | Not explicitly backed up |
| 3 | Home Assistant backup addon | VM image only, addon not verified |
| 4 | PBS independence | **Resolved 2026-08-27** (PBS retired) |
| 5 | External USB third copy | **Paused since 2026-09-08** — the WD Elements volume is flagged dirty (unclean shutdown); needs a Windows `chkdsk /f`, then the automount restarts |

## Related

- [Benthem Wiki — Backup Mechanisms](https://wiki.benthem.es/concepts/backup-mechanisms)
- [Benthem Wiki — Immich Storage Layout](https://wiki.benthem.es/concepts/immich-storage-layout)

