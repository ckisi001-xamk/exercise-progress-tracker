# Local AI Coaching Setup (Ollama)

Exercise Progress Tracker uses a local [Ollama](https://ollama.com/) instance by default (`AI_PROVIDER=ollama`) to generate personalized, user-scoped training insights (`POST /ai/insights`) without cloud billing or paid API keys.

## 1. Install Ollama and pull the default model

1. Install Ollama for Windows, macOS, or Linux from [ollama.com/download](https://ollama.com/download).
2. Verify the installation and pull the default lightweight model configured in `.env.example`:
   - `ollama --version`
   - `ollama pull llama3.2:3b`
   - `ollama list`
3. Confirm the local HTTP API responds on port `11434`:
   - `curl http://localhost:11434/api/tags`

## 2. Environment configuration

Copy `.env.example` to `.env` if you have not already done so. The relevant AI settings are:

| Variable | Default | Description |
| :--- | :--- | :--- |
| `AI_PROVIDER` | `ollama` | Active AI backend (`ollama` or `cloud` stub) |
| `OLLAMA_BASE_URL` | `http://host.docker.internal:11434` | URL used by the `api` container to reach host Ollama (`http://localhost:11434` if running API directly on host) |
| `OLLAMA_MODEL` | `llama3.2:3b` | Model name pulled into Ollama |
| `OLLAMA_TIMEOUT_SECONDS` | `90.0` | HTTP read timeout for local generation |

### Optional Docker Compose profile (`ollama`)

By default, `docker compose up -d` starts only `db`, `api`, and `web`. To run Ollama inside Docker instead of on the host:

- `OLLAMA_BASE_URL=http://ollama:11434 docker compose --profile ollama up -d`
- `docker compose exec ollama ollama pull llama3.2:3b`

## 3. Demo walkthrough (Success & Soft Failure)

1. **Happy path (Ollama running):**
   - Ensure Ollama is running (`ollama serve`) and `llama3.2:3b` is pulled.
   - Log in at `http://localhost:5173`, open **AI-valmentaja (Insights)** (or use the Dashboard CTA), select `week` or `month`, and submit.
   - The UI displays structured sections (`summary`, `strengths`, `recommendations`, `caveats`) generated strictly from your own sessions, goals, and stats.
2. **Soft-failure path (Ollama stopped):**
   - Stop the local Ollama service.
   - Request an insight again: `POST /ai/insights` returns `503 Service Unavailable` and the UI displays an actionable error banner while **Sessions**, **Progress**, **Calendar**, and **Goals** continue working normally.

## 4. Troubleshooting

- **Model not found:** Run `ollama pull llama3.2:3b` and verify with `ollama list`.
- **Connection refused from Docker API:** Ensure `OLLAMA_BASE_URL=http://host.docker.internal:11434` (or `http://ollama:11434` when using `--profile ollama`).
- **Slow first response / timeout:** Cold-loading the model into RAM/VRAM can take 10-20 seconds; increase `OLLAMA_TIMEOUT_SECONDS` if needed.
