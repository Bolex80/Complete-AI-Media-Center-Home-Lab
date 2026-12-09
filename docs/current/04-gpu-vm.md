# GPU VM

The GPU VM (`gpu-vm`, `192.168.2.30`) is an Ubuntu VM on Bolex with the NVIDIA RTX 4060 Ti 16 GB passed through. It hosts all CUDA-dependent and AI/ML services.

## Services

| Service | Port | Purpose |
|---------|------|---------|
| Ollama | `11434` | Local LLM inference server (chat fallback + embeddings) |
| Immich server + machine-learning | `2283` | Photo/video library with AI search and GPU transcoding |
| Plex | `32400` | Media server (library on `tank-media`) |
| Open WebUI | `4000` | Chat interface for Ollama |
| LiteLLM | internal | Multi-provider LLM proxy used by the agent stack |
| Qdrant | `6333` | Vector database for RAG |
| Postgres (`postgres-ai`) | internal | Shared database |
| Tika | `9998` | Document parsing |
| TTS (`openai-edge-tts`, `speaches`) | internal | Text-to-speech services |
| `hawser`, `immich-frame` | internal | Auxiliary containers (see the wiki for current roles) |

*Live check 2026-12-09: 15 containers running. n8n was retired with the old WSL2 stack.*

## GPU allocation

Resident VRAM (measured **8.6 GB / 16 GB used**, 2026-12-09):

- Ollama (chat fallback + `nomic-embed-text-v2-moe` embeddings) ≈ 5.4 GB, kept resident (`OLLAMA_KEEP_ALIVE=-1`)
- Immich ML (CLIP `XLM-Roberta-Base-ViT-B-32`) loads on demand (`MACHINE_LEARNING_MODEL_TTL=31536000`). When both stay resident the 16 GB card saturates and Immich search can fail — restarting `immich-server` + `immich-machine-learning` clears all VRAM (see the wiki GPU-VRAM note).

## Management

```bash
# From ai-agents or LAN
ssh alex@192.168.2.30

# Check GPU
nvidia-smi

# Restart Ollama
cd /home/alex/docker/ollama && docker compose restart

# Restart Immich
cd /home/alex/docker/immich && docker compose restart
```

## Data paths

| Path | Purpose |
|------|---------|
| `/home/alex/docker/ollama` | Ollama compose + models |
| `/home/alex/docker/immich` | Immich compose + `.env` |
| `/home/alex/docker/qdrant` | Qdrant storage |
| `/mnt/tank-media/Pictures` | Immich external library (NFS from Bolex) |
| `/mnt/tank-immich/immich` | Immich-managed originals (NFS from Bolex) |

## Related

- [Benthem Wiki — Immich storage layout](https://wiki.benthem.es/concepts/immich-storage-layout)
- [Benthem Wiki — Model configuration](https://wiki.benthem.es/concepts/model-configuration)
- [Benthem Wiki — Qdrant RAG](https://wiki.benthem.es/concepts/qdrant-rag)
