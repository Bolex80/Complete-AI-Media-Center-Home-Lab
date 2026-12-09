# LXC Services

Lightweight services run as unprivileged Proxmox LXCs (many installed via [Proxmox Helper Scripts](https://helper-scripts.com/)). *Live inventory 2026-12-09 — 23 LXCs on Bolex, 17 on N355.*

## LXCs on Bolex

| LXC # | IP | Name | Purpose |
|-------|----|------|---------|
| 200 | `.8` | newt | Pangolin tunnel client |
| 203 | `.52` | metube | YouTube downloader (audio/video → Music library) |
| 204 | `.41` | seerr | Plex media requests |
| 205 | `.42` | wizarr | Plex onboarding invites |
| 212 | `.80` | tautulli | Plex stats + newsletter |
| 213 | `.53` | searxng | Metasearch engine (`search.benthem.es`) |
| 214 | `.54` | onedrive-sync | rclone bisync to OneDrive |
| 216 | `.81` | dawarich | Location history |
| 217 | `.82` | convertx | File conversion |
| 218 | `.83` | bolex-es | bolex.es website (HTTP :8190) |
| 219 | `.84` | gluetun | VPN container + qBittorrent behind it |
| 220 | `.85` | arr-suite | Radarr, Sonarr, Prowlarr |
| 222 | `.87` | jackett | Indexer proxy |
| 223 | `.88` | flaresolverr | Cloudflare solver for indexers |
| 225 | `.90` | crawl4ai | Web crawler for the agents |
| 226 | `.91` | kometa | Plex collections |
| 227 | `.92` | presentations | presentations.benthem.es (static decks, :8195) |
| 228 | `.93` | bolextv-tuner | BolexTV channel tuner (tv.bolex.es) |
| 229 | `.62` | crafty-mc | Crafty (Minecraft control), MC server, BlueMap, Geyser |
| 230 | `.94` | openwa | WhatsApp gateway for the agents |
| 231 | `.97` | atlas | Benthemverse interactive atlas |
| 232 | `.96` | cuentos | Bedtime-story web app |
| 233 | `.95` | benthem-tasks | Benthem Tasks app |

(LXC 224 was destroyed in November 2026.)

## LXCs on N355

| LXC # | IP | Name | Purpose |
|-------|----|------|---------|
| 101 | `.11` | guacamole | Apache Guacamole remote access |
| 103 | `.100` | npmplus | NGINX Proxy Manager Plus (direct domains) |
| 104 | `.7` | pihole | Pi-hole v6 LAN DNS node |
| 105 | `.20` | authelia | SSO / 2FA |
| 106 | `.131` | cloudflare-ddns | DNS updater |
| 107 | `.107` | pve-ups | Proxmox UPS integration |
| 200 | `.31` | newt | Pangolin tunnel client |
| 201 | `.40` | homer | Homer dashboard |
| 202 | `.50` | vaultwarden | **Main** password manager |
| 206 | `.44` | uptime-kuma | Uptime monitoring |
| 207 | `.45` | beszel | Fleet monitoring |
| 208 | `.46` | it-tools | Developer tools |
| 209 | `.47` | speedtest | Speedtest tracker |
| 210 | `.48` | theme-park | Theming service |
| 211 | `.43` | nebula-sync | Pi-hole v6 replication |
| 215 | `.49` | dockhand | Docker management |
| 229 | `.229` | printscan | LAN print/scan service |

## Per-service runbooks

Detailed runbooks for the most important services:

- [`services/immich.md`](services/immich.md)
- [`services/nextcloud.md`](services/nextcloud.md)
- [`services/plex.md`](services/plex.md)
- [`services/vaultwarden.md`](services/vaultwarden.md)
- [`services/metube.md`](services/metube.md)
- [`services/searxng.md`](services/searxng.md)

## Typical LXC management

```bash
# From ai-agents (use central SSH key)
ssh alex@192.168.2.52        # metube
pct exec 203 -- bash         # from the Bolex Proxmox host
pct exec 202 -- bash         # vaultwarden — from the N355 host (ssh alex@192.168.2.10)
```
