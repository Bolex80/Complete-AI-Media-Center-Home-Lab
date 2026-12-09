# Media Pipeline

The media pipeline is **event-driven**: requests come in through Seerr, acquisition runs in dedicated LXCs on Bolex, and an HTTP listener on Bolex promotes finished downloads into the final Plex library. *Live-verified 2026-12-09.*

## Flow

1. **Request** — Seerr (LXC 204, `.41:5055`) receives a movie/TV request.
2. **Acquisition** — Radarr/Sonarr (LXC 220 `arr-suite`, `.85`) resolve through Prowlarr/Jackett (`.85`/`.87`, with FlareSolverr `.88` for Cloudflare-protected indexers) and push to **qBittorrent inside Gluetun** (LXC 219, `.84`).
3. **Download** — qBittorrent downloads into a staging folder.
4. **Import** — Radarr/Sonarr rename and move into the staging "temp" library.
5. **Promotion** — on import completion, Radarr/Sonarr fire webhooks to the **media promotion listener** on Bolex (`media-promote`, port 8765).
6. **Final library** — the listener routes the file by genre into the correct Plex folder on `tank-media`:
   - 4K → `Movies 4K` / `TV Shows 4K`
   - Spanish → `Movies Spanish` / `TV Shows Spanish`
   - Animation → `Cartoons HD`
   - Documentary → `Documentaries/...`
   - Generic → `Movies HD` / `TV Shows`

## Services

| Service | Host | Port | Role |
|---------|------|------|------|
| Seerr | LXC 204 (Bolex) `.41` | `5055` | Request UI |
| Wizarr | LXC 205 (Bolex) `.42` | `5690` | Plex onboarding invites |
| Radarr / Sonarr / Prowlarr | LXC 220 (Bolex) `.85` | `7878` / `8989` / `9696` | Movies / TV / Indexers |
| qBittorrent | LXC 219 (Bolex) `.84` behind Gluetun | `8080` | Downloads (VPN) |
| Jackett | LXC 222 (Bolex) `.87` | `9117` | Indexer proxy |
| FlareSolverr | LXC 223 (Bolex) `.88` | `8191` | Cloudflare solver |
| Plex | GPU VM `.30` | `32400` | Playback |
| Tautulli | LXC 212 (Bolex) `.80` | `8181` | Stats and newsletter |
| Media promote listener | Bolex host `.5` | `8765` | Webhook → file promotion |

> The Windows Server VM (`.25`) used to run the acquisition stack; it moved to the LXCs above in late 2026 (see [`06-windows-download-vm.md`](06-windows-download-vm.md)).

## qBittorrent seed policy

qBittorrent is configured to auto-remove torrents (and their files) once a ratio of `1.0` is reached. This clears staging leftovers after the library copy is made.

## Related

- [Benthem Wiki — Media Pipeline](https://wiki.benthem.es/projects/plex-media-requests-pipeline)
- [Benthem Wiki — Plex Integration](https://wiki.benthem.es/entities/plex-integration)
- [Benthem Wiki — MeTube MP3 Pipeline](https://wiki.benthem.es/concepts/metube-mp3-pipeline)

