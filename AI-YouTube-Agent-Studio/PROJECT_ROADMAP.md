# 🗺️ AI-YouTube-Agent-Studio — Project Roadmap

> A local-first, AI-powered studio that automates YouTube content research, scripting, visual planning, and SEO optimization through a multi-agent pipeline — all streamed live to a futuristic Mission Control dashboard.

---

## ✅ Current MVP (v1.0.0)

The first working version is fully operational end-to-end in **demo mode** and is locally runnable with Ollama in **local mode**.

### What Works Today
| Feature | Status |
|---|---|
| Mission Control UI (React + Tailwind) | ✅ Live |
| Topic input → mission trigger | ✅ Live |
| Multi-agent sequential pipeline (4 agents) | ✅ Live |
| Real-time SSE log streaming to dashboard | ✅ Live |
| Agent status cards (IDLE → ACTIVE → DONE) | ✅ Live |
| Mission progress timeline (0% → 100%) | ✅ Live |
| Output tabs: Ideas, Script, Scenes, Assets, SEO | ✅ Live |
| Fallback demo simulation (no AI required) | ✅ Live |
| Local AI mode via Ollama | ✅ Live |
| Agent outputs saved to `backend/outputs/{id}/` | ✅ Live |
| Guardrail injection into all prompts | ✅ Live |
| Error handling + graceful stream termination | ✅ Live |

---

## 🏗️ Architecture

```
┌────────────────────────────────────────────────────────┐
│                  Browser (localhost:5173)               │
│                                                        │
│  ┌──────────────────────────────────────────────────┐  │
│  │            Mission Control Dashboard             │  │
│  │   (React 18 + Vite + Tailwind CSS)               │  │
│  │                                                  │  │
│  │  [Header / Topic Input / Generate Mission]       │  │
│  │  [Agent Cards]  [Activity Log]  [Output Tabs]    │  │
│  │  [Progress Timeline]                             │  │
│  └──────────────┬────────────────┬─────────────────┘  │
└─────────────────┼────────────────┼────────────────────┘
                  │ POST           │ SSE Stream
                  ▼                ▼
┌────────────────────────────────────────────────────────┐
│              FastAPI Backend (localhost:8000)           │
│                                                        │
│  POST /api/start-mission  → starts background task     │
│  GET  /api/mission-stream/{id} → SSE event stream      │
│  GET  /health             → status check               │
│                                                        │
│  ┌──────────────────────────────────────────────────┐  │
│  │             MissionSimulator                     │  │
│  │   Orchestrates agents + manages mission state    │  │
│  └──────────┬─────────────────────────────┬────────┘  │
│             │                             │            │
│  ┌──────────▼──────┐           ┌──────────▼─────────┐ │
│  │  Agent Pipeline  │           │  OllamaClient       │ │
│  │                  │           │                    │ │
│  │  1. ResearchAgent│           │  local mode:       │ │
│  │  2. ScriptAgent  │──prompt──►│  POST /api/chat    │ │
│  │  3. AssetAgent   │◄─result──│  (gemma4:31b-cloud) │ │
│  │  4. SEOAgent     │           │                    │ │
│  └──────────────────┘           │  demo mode:        │ │
│                                 │  simulated output   │ │
│  ┌───────────────────┐          └────────────────────┘ │
│  │  Core / Config    │                                  │
│  │  Guardrails       │                                  │
│  └───────────────────┘                                  │
└────────────────────────────────────────────────────────┘
                          │
            ┌─────────────▼──────────────┐
            │  Ollama (localhost:11434)   │
            │  Model: gemma4:31b-cloud    │
            │  (only in "local" mode)     │
            └────────────────────────────┘
```

---

## 🤖 Agent Pipeline (4-Stage Sequential Flow)

Each agent receives the prior agent's output as context, forming a knowledge chain.

```
Topic Input
    │
    ▼
┌─────────────────────────────────────────────────────┐
│  Stage 1 — Nova (Researcher)                        │
│  • Analyzes topic for YouTube potential             │
│  • Generates 3 high-CTR video ideas                 │
│  • Identifies target audience pain points           │
│  • Surfaces current trends                          │
│  → Saves: outputs/{id}/research.md                  │
└───────────────────────┬─────────────────────────────┘
                        │ research_result
                        ▼
┌─────────────────────────────────────────────────────┐
│  Stage 2 — Scribe (Scriptwriter)                    │
│  • Writes a full YouTube script from research       │
│  • High-tension hook (first 30 seconds)             │
│  • Engaging transitions and body                    │
│  • Strong Call to Action (CTA)                      │
│  • On-screen text suggestions                       │
│  → Saves: outputs/{id}/script.md                    │
└───────────────────────┬─────────────────────────────┘
                        │ script_result
                        ▼
┌─────────────────────────────────────────────────────┐
│  Stage 3 — Vision (Director)                        │
│  • Plans B-roll clips with timestamps               │
│  • Suggests animations and graphics                 │
│  • Recommends free stock footage keywords           │
│  • Provides scene-by-scene editor cues              │
│  → Saves: outputs/{id}/assets.md                    │
└───────────────────────┬─────────────────────────────┘
                        │ asset_result
                        ▼
┌─────────────────────────────────────────────────────┐
│  Stage 4 — Optimizer (SEO Expert)                   │
│  • Generates 5 high-CTR title options               │
│  • Writes an optimized description                  │
│  • Produces 15 relevant tags                        │
│  • Creates AI thumbnail generation prompt           │
│  → Saves: outputs/{id}/seo.md                       │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
             Mission Complete ✅
```

### Guardrails (Injected into Every Agent Prompt)
All agents operate under strict ethical and legal constraints:
- ✅ **Free Stock Only** — Only suggest Pexels, Pixabay, Mixkit assets
- ✅ **No Paid APIs** — Prohibit subscription or paid service suggestions
- ✅ **No Scraping** — Do not suggest copyrighted content extraction
- ✅ **No Direct Downloads** — Provide search terms, not download scripts
- ✅ **No Auto-Publishing** — This is a planning tool only

---

## 🎭 Demo Mode vs. Local Mode

| | Demo Mode | Local Mode |
|---|---|---|
| **Activation** | `$env:RUN_MODE="demo"` | Default (no env var needed) |
| **AI Required** | ❌ No | ✅ Yes (Ollama running) |
| **Speed** | ~10 seconds total | 2–5 minutes (GPU dependent) |
| **Output Quality** | Simulated placeholder text | Real AI-generated content |
| **Cost** | Free | Free (local compute) |
| **Use Case** | UI testing, demos, development | Real content creation |
| **Fallback** | — | Auto-falls back to demo on Ollama failure |

---

## ⚠️ Known Limitations (v1.0.0)

| Limitation | Impact | Priority |
|---|---|---|
| Frontend uses mock `useEffect` hooks (no SSE reconnect logic) | Stream won't resume after page refresh | Medium |
| `backend/outputs/` path is relative to CWD, not the app root | Outputs may save to unexpected locations depending on launch path | Low |
| No mission history or persistence between server restarts | All mission data is lost on restart | Medium |
| No authentication or rate limiting on API endpoints | Anyone on the local network can trigger missions | Low |
| `test_e2e.py` is a dev script, not a proper test suite | No CI integration | Low |
| Demo mode responses are static strings, not topic-aware | Output quality is poor for demos with specific topics | Medium |

---

## 🚀 Next Upgrades (Roadmap)

### Phase 2 — Polish & Persistence
- [ ] **Mission History**: Store missions in SQLite or a JSON file so they survive server restarts
- [ ] **Topic-Aware Simulation**: Make demo mode use the input topic in its simulated output instead of static strings
- [ ] **SSE Reconnect**: Add `EventSource` reconnect logic on the frontend so refreshing mid-mission re-joins the stream
- [ ] **Fix Output Directory**: Make `output_dir` in `BaseAgent` resolve relative to the backend root, not CWD

### Phase 3 — AI Integration
- [ ] **Google Gemini API Mode**: Add a third `RUN_MODE="gemini"` that uses the Gemini API as an alternative to Ollama
- [ ] **Streaming Token Output**: Stream individual tokens from Ollama to the frontend as they are generated (character-by-character)
- [ ] **Model Selection UI**: Allow the user to pick the model from the Mission Control dashboard

### Phase 4 — Content Tools
- [ ] **Thumbnail Generator**: Use an AI image API (Stability AI free tier or DALL·E) to auto-generate thumbnails from the SEO agent's prompt
- [ ] **YouTube Trend Integration**: Pull real trending topics from YouTube's public RSS feeds as mission suggestions
- [ ] **Export to PDF/Markdown**: Add a download button to export the complete mission output as a formatted document

### Phase 5 — Deployment
- [ ] **Docker Compose**: Package backend + frontend into a single `docker-compose.yml` for one-command startup
- [ ] **Vercel/Render Deploy**: Deploy the demo mode version for zero-install public access
- [ ] **Environment Variable UI**: Allow API keys and model selection to be configured from the dashboard without touching env files

---

## 📂 File Map (Source Files Only)

```
AI-YouTube-Agent-Studio/
├── .gitignore                          # Excludes venv/, dist/, outputs/, __pycache__/
├── backend/
│   ├── app/
│   │   ├── main.py                     # FastAPI app, CORS, route definitions
│   │   ├── agents/
│   │   │   ├── base.py                 # BaseAgent: log, save_output, generate()
│   │   │   ├── simulator.py            # MissionSimulator: orchestrates pipeline + SSE
│   │   │   ├── research_agent.py       # Nova: topic research
│   │   │   ├── script_agent.py         # Scribe: YouTube scriptwriting
│   │   │   ├── asset_agent.py          # Vision: B-roll and visual planning
│   │   │   └── seo_agent.py            # Optimizer: titles, tags, description
│   │   ├── core/
│   │   │   ├── config.py               # Pydantic settings (MODEL_NAME, RUN_MODE, etc.)
│   │   │   └── guardrails.py           # Free-first ethical constraint prompts
│   │   └── services/
│   │       └── ollama_client.py        # Ollama HTTP client + demo mode simulation
│   ├── requirements.txt                # Python dependencies
│   └── test_e2e.py                     # End-to-end integration test script
└── frontend/
    ├── src/
    │   ├── App.tsx                     # Root component
    │   ├── index.css                   # Tailwind + custom CSS (glass, neon, grid)
    │   ├── main.tsx                    # React DOM entry point
    │   └── components/
    │       ├── MissionControl.tsx      # Main layout, SSE logic, state management
    │       ├── AgentCard.tsx           # Per-agent status card (IDLE/ACTIVE/DONE/FAILED)
    │       ├── ActivityLog.tsx         # Scrollable real-time mission log
    │       ├── OutputTabs.tsx          # Tabbed output viewer (Ideas/Script/Scenes/Assets/SEO)
    │       └── ProgressTimeline.tsx    # Step-by-step mission progress bar
    ├── package.json
    └── tailwind.config.js
```
