# VoxGraph — Developer Setup Guide (Local, First‑Try Success)

> **Goal:** Zero‑guesswork bring‑up on a fresh machine. Concrete prerequisites, exact commands, verification steps, and troubleshooting. All **local‑only**.

---

## 1) System Requirements

### Hardware (baseline → ideal)

- **CPU:** 4 cores (baseline), 8+ cores recommended for smoother STT.
- **RAM:** 16 GB baseline, 32 GB recommended (Docker + Node + models).
- **Disk:** 10 GB free minimum (Docker images + models), 20–30 GB recommended.
- **GPU (optional):** NVIDIA w/ CUDA 12+ for faster‑whisper acceleration.

### OS & Tooling

- **Windows 10/11** (WSL2 enabled) or **macOS 13+** (Apple Silicon or Intel) or **Ubuntu 22.04+**.
- **Docker Desktop** 4.30+ (or Docker Engine 24+ on Linux).
- **Node.js 20.x**, **pnpm 9.x**, **Python 3.11+**, **Git**.
- **Open ports:** 3000 (web), 8080 (gateway), 7474/7687 (Neo4j), 6333 (Qdrant), 6379 (Redis), 8000/8001/8002 (services). For strict local exposure, bind to `127.0.0.1` (see §6.2).

---

## 2) Fresh Install by OS

### Windows 10/11

```powershell
# 1) WSL2 + virtualization (if not already)
wsl --install
# 2) Docker Desktop
winget install -e --id Docker.DockerDesktop
# 3) Node & pnpm
winget install -e --id OpenJS.NodeJS.LTS
npm i -g pnpm@9
# 4) Python & Git
winget install -e --id Python.Python.3.11
winget install -e --id Git.Git
# 5) Reboot Docker Desktop once after install
```

### macOS (Apple Silicon or Intel)

```bash
# Homebrew
eval "$([ -x /opt/homebrew/bin/brew ] && echo 'eval $(/opt/homebrew/bin/brew shellenv)' || echo 'eval $(/usr/local/bin/brew shellenv)')"
# Docker Desktop -> download & install from docker.com app (GUI)
# Node, pnpm, Python, Git
brew install node@20 pnpm python@3.11 git
```

### Ubuntu 22.04+

```bash
sudo apt update && sudo apt install -y curl git python3.11 python3.11-venv build-essential
# Node 20
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs
sudo npm i -g pnpm@9
# Docker Engine
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER && newgrp docker
```

**Verify tools**

```bash
node -v && pnpm -v && python3 --version && git --version && docker --version
```

---

## 3) What You’ll Run (Services Overview)

- **gateway** (Node 20): API + WebSocket event relay.
- **stt** (Python): faster‑whisper + VAD, emits `stt.partial` / `stt.final`.
- **nlp** (Python): IdeaCard creation, embeddings scaffold.
- **suggestor** (Python): innovation/link proposals (stub now).
- **graph** (Neo4j): idea nodes/edges via Cypher.
- **vector** (Qdrant): embeddings ANN index (soon wired for linking).
- **redis**: event bus.
- **web** (Next.js): mic page + basic graph view.

---

## 4) Repo Initialization (One‑Time)

> Choose a parent folder and run everything below. This creates the monorepo skeleton + infra.

```bash
mkdir -p ~/code && cd ~/code
mkdir voxgraph && cd voxgraph

# Monorepo & apps
pnpm dlx create-turbo@latest
pnpm create next-app@latest apps/web --ts --eslint --src-dir --app --no-tailwind --use-pnpm
pnpm dlx create-tauri-app@latest apps/desktop

# Services & packages
mkdir -p services/{gateway,nlp,stt,suggestor} packages/{ui,schema} infra media/audio

# pnpm workspace (so workspace commands work)
cat > pnpm-workspace.yaml <<'YML'
packages:
  - "apps/*"
  - "services/*"
  - "packages/*"
YML

# .env template
cat > .env.example <<'ENV'
NEO4J_URI=bolt://graph:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=neo4jpass
QDRANT_URL=http://vector:6333
QDRANT_COLLECTION=voxgraph_ideas
REDIS_URL=redis://redis:6379
NLP_URL=http://nlp:8000
SUGGESTOR_URL=http://suggestor:8001
STT_URL=http://stt:8002
PORT=8080
ENV
cp .env.example .env

# Docker Compose (bind to localhost for strict local‑only)
cat > infra/docker-compose.yml <<'YML'
version: "3.9"
services:
  gateway:
    image: node:20
    working_dir: /app
    volumes: ["../services/gateway:/app"]
    command: ["bash","-lc","pnpm i && pnpm dev"]
    env_file: ../.env
    ports: ["127.0.0.1:8080:8080"]
    depends_on: ["graph","redis","vector","nlp","suggestor","stt"]
  graph:
    image: neo4j:5
    environment:
      - NEO4J_AUTH=neo4j/neo4jpass
    ports: ["127.0.0.1:7474:7474","127.0.0.1:7687:7687"]
  redis:
    image: redis:7
    ports: ["127.0.0.1:6379:6379"]
  vector:
    image: qdrant/qdrant:latest
    ports: ["127.0.0.1:6333:6333"]
  nlp:
    build: ../services/nlp
    ports: ["127.0.0.1:8000:8000"]
  suggestor:
    build: ../services/suggestor
    ports: ["127.0.0.1:8001:8001"]
  stt:
    build: ../services/stt
    environment:
      - MODEL_SIZE=medium.en
      - REDIS_URL=redis://redis:6379
      - MEDIA_DIR=/media/audio
    volumes:
      - ../media/audio:/media/audio
    ports: ["127.0.0.1:8002:8002"]
YML
```

### 4.1 Populate service code

Copy the exact file contents from the **Spec** document sections **B.4–B.7** and **E.2–E.4** into these paths:

- `services/gateway/package.json`
- `services/gateway/src/index.js`
- `services/nlp/Dockerfile`, `services/nlp/app.py`
- `services/suggestor/Dockerfile`, `services/suggestor/app.py`
- `services/stt/Dockerfile`, `services/stt/app.py`
- `apps/web/app/page.tsx`, `apps/web/app/api/graph/route.ts`, `apps/web/app/api/ideas/route.ts`, `apps/web/app/compose/page.tsx`, `apps/web/app/mic/page.tsx`

> **Tip:** If you want a single bootstrap script that writes these files via heredocs, ping me and I’ll drop a ready‑to‑run `bootstrap.sh` that includes all code blocks.

---

## 5) Bring‑Up

```bash
# 1) Start infra
cd infra && docker compose up -d --build && cd ..
# first run may take a few minutes while the STT model downloads inside the container

# 2) Start the web app
pnpm --filter apps/web dev
```

Open [**http://localhost:3000/mic**](http://localhost:3000/mic) → hold **Ctrl+Space** to talk. Finalized utterances create IdeaCards.

---

## 6) Environment & Models

### 6.1 Environment variables

- `MODEL_SIZE` (stt): `small.en` | `base.en` | `medium.en` (default). Smaller = faster/less accurate.
- `MEDIA_DIR` (stt): where WAVs are stored in container; bound to `media/audio` on host.
- `QDRANT_COLLECTION`: name for vector index (to be used when we wire embeddings).
- `NEO4J_*`: auth/bolt URI for graph.

### 6.2 Local‑only binding

Already done in Compose by prefixing ports with `127.0.0.1:`. If you want LAN access later, remove the `127.0.0.1:` prefix.

### 6.3 Pre‑download models (optional/offline)

If you’ll be offline:

```bash
# On an online machine
python3 - <<'PY'
from faster_whisper import WhisperModel
WhisperModel("medium.en")
PY
# This caches model files under ~/.cache/whisper (or XDG_CACHE_HOME)
# Copy ~/.cache/whisper to your project at ./models/whisper

# In docker-compose, mount cache into the stt container
# add under stt:
#   volumes:
#     - ../models/whisper:/root/.cache/whisper
```

---

## 7) Health Checks (verify each)

### 7.1 Containers are up

```bash
docker compose -f infra/docker-compose.yml ps
```

Expect `gateway, graph, redis, vector, nlp, suggestor, stt` to be `Up`.

### 7.2 Redis ping

```bash
docker exec -it $(docker ps --filter name=redis --format '{{.ID}}') redis-cli ping
# PONG
```

### 7.3 Neo4j reachable

Open [http://localhost:7474](http://localhost:7474) in a browser → login `neo4j / neo4jpass`. Or:

```bash
# Should print HTTP HTML from Neo4j browser endpoint
curl -I http://localhost:7474 | head -n1
```

### 7.4 Qdrant

```bash
curl -s http://localhost:6333 | jq .status
# "ok"
```

### 7.5 Gateway graph endpoint

```bash
curl -s http://localhost:8080/graph | jq .nodes | head
```

### 7.6 NLP service

```bash
curl -s -X POST http://localhost:8000/idea_card \
  -H 'Content-Type: application/json' \
  -d '{"text":"Test idea about 3D time spiral layout"}' | jq
```

Expect an IdeaCard JSON with an `id` and `created_at`.

### 7.7 STT events (smoke)

Open **/mic** and say something. In another terminal:

```bash
docker compose -f infra/docker-compose.yml logs -f stt | sed -n '1,80p'
```

You should see the stt container log downloads on first run, then transcriptions.

---

## 8) Optional: GPU Acceleration (NVIDIA)

> Skippable. CPU works fine, just slower on big models.

- Install **NVIDIA drivers** and **nvidia‑container‑toolkit**.
- Add to `stt` service in compose:

```yaml
  deploy:
    resources:
      reservations:
        devices:
          - capabilities: [gpu]
  runtime: nvidia
  environment:
    - CUDA_VISIBLE_DEVICES=all
```

- Inside `services/stt/app.py`, faster‑whisper will auto‑detect GPU; forcing:

```python
WhisperModel(os.getenv("MODEL_SIZE","medium.en"), device="cuda", compute_type="float16")
```

---

## 9) Fallback & Offline Strategies

### 9.1 "Lite Mode" (capture ideas without DBs)

Disable heavy services and keep **stt + nlp + gateway + web + redis**:

```yaml
# In compose, comment out 'graph' and 'vector'
```

You can still capture ideas and export JSON:

```bash
# Create IdeaCard directly via NLP and save
curl -s -X POST http://localhost:8000/idea_card -H 'Content-Type: application/json' \
  -d '{"text":"Offline capture works"}' >> media/ideas.jsonl
```

### 9.2 Service‑down behavior

- **Neo4j down:** gateway still accepts IdeaCards; store to a local file queue `media/pending_neo4j.jsonl` (feature toggle coming). For now: run the curl above as a manual fallback.
- **STT down:** use **/compose** page to paste text and create IdeaCards.
- **Redis down:** no live partial/final events; restart redis (`docker compose restart redis`).

### 9.3 Fully offline bring‑up

- Pre‑pull images on an online machine:

```bash
docker pull neo4j:5 qdrant/qdrant:latest redis:7 node:20 python:3.11-slim
mkdir -p offline && docker save neo4j:5 qdrant/qdrant:latest redis:7 node:20 python:3.11-slim -o offline/voxgraph-images.tar
```

- Move `offline/voxgraph-images.tar` and `models/whisper` to the offline machine, then:

```bash
docker load -i offline/voxgraph-images.tar
```

---

## 10) Troubleshooting (Most Common)

| Symptom                             | Likely Cause                                   | Fix                                                                                               |
| ----------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `stt` container starts slow / hangs | First‑time model download                      | Wait; watch `docker compose logs -f stt`. Pre‑download models (§6.3) if needed.                   |
| `mic` page shows no partials        | Browser mic permission blocked or WS URL wrong | Check browser permissions; ensure `ws://localhost:8002/ws` reachable; see gateway `/events` logs. |
| `ECONNREFUSED` from web to gateway  | gateway not up or port wrong                   | `curl http://localhost:8080/graph`; check `docker compose ps`; restart gateway.                   |
| Neo4j auth error                    | Wrong password                                 | Update `.env` to match compose (`neo4jpass`) or change Neo4j env; restart.                        |
| Qdrant 404 on collections           | Not created yet                                | This is OK pre‑embedding; we’ll upsert when the linker lands.                                     |
| High CPU from `stt`                 | MODEL\_SIZE too big                            | Set `MODEL_SIZE=small.en` and restart `stt`.                                                      |
| Windows: Docker fails to start      | WSL2/Virtualization disabled                   | Enable in Windows Features; `wsl --install`; reboot.                                              |

**Logs cheat‑sheet**

```bash
docker compose -f infra/docker-compose.yml logs -f gateway
docker compose -f infra/docker-compose.yml logs -f stt
```

---

## 11) Makefile (optional quality‑of‑life)

```Makefile
.PHONY: up down logs nuke
up:
	cd infra && docker compose up -d --build
	npx wait-on http://localhost:8080/graph || true

e2e:
	pnpm --filter apps/web dev

down:
	cd infra && docker compose down

logs:
	cd infra && docker compose logs -f --tail=200

nuke:
	cd infra && docker compose down -v
	docker system prune -f
```

---

## 12) Clean Reset

```bash
# Stop & remove containers/volumes
cd infra && docker compose down -v && cd ..
# Remove cached models if needed
rm -rf models/whisper media/audio
# Rebuild
cd infra && docker compose up -d --build && cd ..
```

---

## 13) Verification Matrix (check as you go)

-

---

**You’re greenlit.** If you want a **single bootstrap script** that writes every file (no copy/paste), say the word and I’ll drop `bootstrap.sh` with all heredocs filled in for your exact OS.

