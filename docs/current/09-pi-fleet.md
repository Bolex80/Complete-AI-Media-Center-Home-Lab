# Pi Fleet

The Raspberry Pi fleet provides network-critical services (DNS, VPN, password-manager replicas) with physical separation from the main server. *Live-verified 2026-12-09.*

## Hosts

| Name | IP | Role | Status |
|------|----|------|--------|
| **PiNet1** | `192.168.2.200` | Primary Pi-Hole v6, PiVPN master, Vaultwarden + SearXNG replicas | Active |
| **PiNet2** | `192.168.2.205` | Pi-Hole v6 backup, replicas | Active |

A **third Pi-hole node** runs as LXC 104 on the N355 host (`192.168.2.7`), kept in sync by nebula-sync (N355 LXC 211, `.43`).

## PiNet1 services

- **Pi-Hole v6** — primary DNS sinkhole, ad blocker, DHCP server
- **PiVPN / WireGuard** — family VPN server (`wg0`, UDP 51820; home WAN IP is static at `85.55.68.44`)
- **Vaultwarden replica** — password manager fallback (`pass.benthem.es`)
- **SearXNG** backup instance
- **Restic** — self-backup to `tank-backup/restic`

## PiNet2 services

- Pi-Hole v6 backup (nebula-sync replica)
- Vaultwarden + SearXNG replicas
- Restic backup

## High availability

- **DNS:** Keepalived VIP `192.168.2.4` fails over from PiNet1 → PiNet2
- **VPN:** PiNet1 is the master endpoint; PiNet2 can serve as a secondary endpoint on a different forwarded WAN port
- **Vaultwarden:** the **main instance is LXC 202 on N355** (`.50`, `pass.bentomo.es`); a daily 07:00 sync from the Bolex host tars its data to `tank-backup/Vaultwarden` and pushes to both Pi replicas

## Related

- [Benthem Wiki — PiNet Infrastructure](https://wiki.benthem.es/concepts/pinet-infrastructure)
- [Benthem Wiki — Keepalived VIP Failover](https://wiki.benthem.es/concepts/keepalived-vip-failover)
- [`services/vaultwarden.md`](services/vaultwarden.md)

