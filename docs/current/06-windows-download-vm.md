# Windows Server VM

The Windows Server 2025 VM (`192.168.2.25`, VM 102 on Bolex, 16 GiB) used to be the lab's media-acquisition box — qBittorrent, the *arr stack and a VPN all lived here. In late 2026 that workload **moved to dedicated LXCs on Bolex**:

| Moved workload | New home |
|----------------|----------|
| qBittorrent + VPN | LXC 219 `gluetun` (`.84`) |
| Radarr / Sonarr / Prowlarr | LXC 220 `arr-suite` (`.85`) |
| Jackett | LXC 222 (`.87`) |
| FlareSolverr | LXC 223 (`.88`) |

See [`11-media-pipeline.md`](11-media-pipeline.md) for the current pipeline. The VM now serves **Windows-side tooling** (an MCP server and assorted Windows-only utilities) while keeping its 200 GB system zvol on `tank-fast`.

## Management

```powershell
# WinRM from ai-agents / LAN
# NOTE: credentials are NOT stored in this repo. Use your password manager
# (Vaultwarden) or the environment variable $env:WINRM_PASSWORD.
$pw = ConvertTo-SecureString $env:WINRM_PASSWORD -AsPlainText -Force
$cred = New-Object System.Management.Automation.PSCredential("alex", $pw)
Enter-PSSession -ComputerName 192.168.2.25 -Credential $cred
```

## Related

- [Benthem Wiki — Media Pipeline](https://wiki.benthem.es/projects/plex-media-requests-pipeline)
- [Benthem Wiki — Plex Integration](https://wiki.benthem.es/entities/plex-integration)
