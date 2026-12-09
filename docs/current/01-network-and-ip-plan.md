# Network and IP Plan

Canonical IP assignments for the Benthem LAN (`192.168.2.0/24`). *Live-verified 2026-12-09.*

## Reserved / network infrastructure

| IP | Role |
|----|------|
| `192.168.2.1` | OPNsense router / firewall (N355) |
| `192.168.2.3` | Keepalived VIP — HTTP (NPMPlus `.100` → `.200` backup) |
| `192.168.2.4` | Keepalived VIP — DNS/VPN (`.200` → `.205`) |
| `192.168.2.5` | Bolex Proxmox host |
| `192.168.2.10` | N355 Proxmox host |

## VMs on Bolex

| IP / ID | Name | Role |
|-----------|------|------|
| VM 100 / `.30` | gpu-vm | RTX 4060 Ti passthrough — Plex, Ollama, Immich, Qdrant, LiteLLM, Open WebUI, Tika |
| VM 101 / `.70` | nextcloud | Nextcloud AIO + EuroOffice |
| VM 102 / `.25` | Windows Server 2025 | Windows-side tooling (MCP server); formerly the download box |
| VM 105 / `.60` | ai-agents | Skynet + family agents; Hermes, Honcho, Wiki, Nesquena, Bridge API, Direct Comm |

## Proxmox hosts — VMs on N355

| IP / ID | Name | Role |
|-----------|------|------|
| VM 100 | OPNSense | Router / firewall (12 GiB) |
| VM 102 | Home-Assistant | Home Assistant OS (6 GiB) |

## LXCs on Bolex

| IP | LXC # | Service | Notes |
|----|-------|---------|-------|
| `.8` | 200 | newt | Pangolin tunnel client (Bolex side) |
| `.41` | 204 | seerr | Plex media requests |
| `.42` | 205 | wizarr | Plex onboarding |
| `.52` | 203 | metube | YouTube downloader |
| `.53` | 213 | searxng | `search.benthem.es` |
| `.54` | 214 | onedrive-sync | rclone bisync to OneDrive |
| `.62` | 229 | crafty-mc | Minecraft server control (Crafty) + MC 25565 + BlueMap |
| `.80` | 212 | tautulli | Plex stats |
| `.81` | 216 | dawarich | Location history |
| `.82` | 217 | convertx | File conversion |
| `.83` | 218 | bolex-es | bolex.es site (HTTP :8190) |
| `.84` | 219 | gluetun | VPN + qBittorrent behind it |
| `.85` | 220 | arr-suite | Radarr, Sonarr, Prowlarr |
| `.87` | 222 | jackett | Indexer proxy |
| `.88` | 223 | flaresolverr | Cloudflare solver |
| `.90` | 225 | crawl4ai | Web crawler for agents |
| `.91` | 226 | kometa | Plex collections |
| `.92` | 227 | presentations | presentations.benthem.es (static decks, :8195) |
| `.93` | 228 | bolextv-tuner | BolexTV channel tuner (tv.bolex.es) |
| `.94` | 230 | openwa | WhatsApp gateway for the agents |
| `.95` | 233 | benthem-tasks | Benthem Tasks app |
| `.96` | 232 | cuentos | Bedtime-story web app |
| `.97` | 231 | atlas | Benthemverse interactive atlas |

## LXCs on N355

| IP | LXC # | Service | Notes |
|----|-------|---------|-------|
| `.7` | 104 | pihole | Pi-hole v6 LAN DNS node |
| `.11` | 101 | guacamole | Apache Guacamole |
| `.20` | 105 | authelia | SSO / 2FA (`auth.bolex.es`) |
| `.31` | 200 | newt | Pangolin tunnel client (N355 side) |
| `.40` | 201 | homer | Homer dashboard (`:8080`) |
| `.43` | 211 | nebula-sync | Pi-hole v6 replication |
| `.44` | 206 | uptime-kuma | Uptime monitoring |
| `.45` | 207 | beszel | Fleet monitoring |
| `.46` | 208 | it-tools | Developer tools |
| `.47` | 209 | speedtest | Speedtest tracker |
| `.48` | 210 | theme-park | Theming service |
| `.49` | 215 | dockhand | Docker management |
| `.50` | 202 | vaultwarden | **Main** password manager (`pass.bentomo.es`) |
| `.100` | 103 | npmplus | NGINX Proxy Manager Plus (direct domains) |
| `.107` | 107 | pve-ups | Proxmox UPS integration |
| `.131` | 106 | cloudflare-ddns | DNS updater |
| `.229` | 229 | printscan | LAN print/scan service |

(PBS `.15` was retired on 2026-08-27; VMID 224 on Bolex was destroyed in November 2026.)

## Other hosts

| IP | Host | Role |
|----|------|------|
| `.200` | PiNet1 | Pi-Hole v6 primary, PiVPN, Vaultwarden + SearXNG replicas |
| `.205` | PiNet2 | Pi-Hole backup, replicas |

## Public edge

| Name | IP / domain | Role |
|------|-------------|------|
| `bolex-cloud` | `79.72.49.182` | Oracle Cloud VPS — Pangolin + Gerbil + Traefik + CrowdSec |
| `wg0` | `85.55.68.44:51820` | PiVPN WireGuard (primary) |
| Gerbil | `79.72.49.182:51822` | Pangolin tunnel backplane |

## Reverse-proxy mapping

See [`../concepts/reverse-proxy-topology`](https://wiki.benthem.es/concepts/reverse-proxy-topology) for which public domain is served by Pangolin vs NPMPlus.

