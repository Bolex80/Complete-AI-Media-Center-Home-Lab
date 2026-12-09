# Vaultwarden

Self-hosted Bitwarden-compatible password manager.

## Main instance

| Property | Value |
|----------|-------|
| Host | **LXC 202 on the N355 host** (migrated from Bolex on 2026-10-05), IP `192.168.2.50` |
| Domain | `pass.bentomo.es` (via Pangolin) |
| Fallback | `pass.benthem.es` on PiNet1 / PiNet2 replicas |
| Data path | inside the container: `/home/alex/docker/vaultwarden/data/` |

## Sync

A daily sync (`vaultwarden-sync.sh`, cron on the **Bolex** host at **07:00**, reaching LXC 202 over SSH→N355):

1. Stops the main container.
2. Tars `db.sqlite3`, `attachments/`, `sends/`, `rsa_key.pem`, `icon_cache/` to `tank-backup/Vaultwarden/` (keeps last 7).
3. Pushes to PiNet1 and PiNet2 replicas (data only — the Pis run their own aarch64 image).
4. Restarts all three; a tar failure never leaves the main instance down.

## Restart

```bash
# From the N355 host (ssh alex@192.168.2.10)
pct stop 202 && pct start 202
# or inside the LXC
docker compose restart
```

## Related

- [Benthem Wiki — Backup Mechanisms](https://wiki.benthem.es/concepts/backup-mechanisms)
