# ai-agents Host

`ai-agents` is **VM 105** on the Bolex Proxmox host (`192.168.2.5`), reachable at `192.168.2.60`. It runs the Benthem multi-agent stack as native systemd services. *Provisioned 24 GiB, balloon floor 16 GiB (live-verified 2026-12-09).*

## Core services

| Service | systemd unit | Port | Purpose |
|---------|--------------|------|---------|
| Skynet gateway | `hermes-gateway.service` | Telegram | Main chat interface (Telegram + Nesquena WebUI) |
| Family gateways | `hermes-gateway-{olga,junell,jarvis,aquilon}.service` | Telegram | One standalone gateway per family agent |
| Main WebUI | `nesquena.service` | `8787` | Hermes WebUI gateway |
| Family WebUIs | `nesquena-{olga,junell,jarvis,aquilon}.service` | per-profile | One WebUI per family agent |
| Hermes Bridge API | `hermes-bridge-api.service` | `8644` | Wiki proxy, cross-workspace conclusions |
| Direct Comm Server | `comm-server.service` | `18080` | Inter-agent HTTP messaging |
| Honcho API | `honcho-api.service` | `8000` | Shared memory layer |
| Honcho Deriver | `honcho-deriver.service` | internal | Background reasoning worker |
| Wiki Frontend | `wiki-frontend.service` | `3000` | Benthem LLM Wiki |

(15 services total, live-verified.)

## Agents

| Agent | Profile | Person | Role |
|-------|---------|--------|------|
| **Skynet** | `hermes` (+ `default`) | Alex | Orchestrator / main conversational interface |
| **Ulises** | `olga` | Olga | Olga's assistant |
| **Superman** | `junell` | Junell | Junell's assistant |
| **Jarvis** | `jarvis` | Roberto | Roberto's assistant |
| **Ignacio** | `aquilon` | Ignacio | Ignacio's assistant |

- **Erin** — on-demand legal sub-agent (kimi-k3), not a standing profile.
- **OpenClaw / Samantha** — retired from the daily path; `openclaw` remains only as the legacy Honcho workspace.
- Models rotate; the table of record is the wiki's [model configuration](https://wiki.benthem.es/concepts/model-configuration). Delegation pattern: bulk coding `glm-5.x:cloud`, heavy builds `kimi-k3.1-pro:cloud`, legal `kimi-k3`.

## Important paths

| Path | Purpose |
|------|---------|
| `~/hermes_data/` | Hermes home (`.env`, `config.yaml`, sessions, logs) |
| `~/hermes_data/skills/` | Installed procedural skills (350+) |
| `~/hermes_data/wiki/` | Benthem LLM Wiki markdown source |
| `~/hermes_data/credentials/` | API keys and credentials |
| `~/hermes_data/scripts/` | Cron scripts and utilities |
| `~/workspace/` | Alex's Personal space (live working folders) |
| `~/.openclaw/workspace/`, `~/.openclaw/workspace-samantha/` | Legacy Clawdio/Samantha workspaces (standby) |

## Model stack

Chat and delegation run on **Ollama Cloud** hosted models, with a local Ollama fallback on the GPU VM (`.30:11434`). The specific model roster rotates frequently — the wiki's [model configuration](https://wiki.benthem.es/concepts/model-configuration) page is the table of record, not this repo.

## Management

```bash
# Service status
systemctl --user status hermes-gateway.service
systemctl status honcho-api.service
systemctl status wiki-frontend.service

# Logs
journalctl -u hermes-gateway.service -f
journalctl -u honcho-api.service -f

# Restart gateway
systemctl --user restart hermes-gateway.service
```

## Naming convention

| Name | Meaning |
|------|---------|
| `ai-agents` | The VM / current hostname |
| `192.168.2.60` | The IP address |
| `OpenClaw` | **Only** the legacy Clawdio/Samantha Honcho workspace |
| `clawdio` | **Only** historical paths/usernames |

## Related

- [Benthem Wiki — ai-agents entity](https://wiki.benthem.es/entities/ai-agents)
- [Benthem Wiki — Hermes Agent](https://wiki.benthem.es/entities/hermes-agent)
- [Benthem Wiki — Model configuration](https://wiki.benthem.es/concepts/model-configuration)
- [Benthem Wiki — Agent hierarchy](https://wiki.benthem.es/concepts/agent-hierarchy)
