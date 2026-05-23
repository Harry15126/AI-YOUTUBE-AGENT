# 📋 TODO — Next Session Priorities

> **Session Goal**: Evolve from a working MVP demo into a real content production pipeline.
> Each item includes context, files to touch, and a suggested approach.

---

## 🎨 1. UI Redesign — "Stitch" Visual Language

**Goal**: Give the dashboard a distinct, polished identity beyond the current glassmorphism template. Inspired by professional broadcast/creative studio tools.

### Tasks
- [ ] **Design System Refresh** — Update `index.css` and `tailwind.config.js`:
  - Replace neon-blue/green palette with a warmer, editorial color system (e.g., amber, cream, deep ink tones)
  - Add Inter/Outfit Google Font import to `index.html`
  - Define new CSS custom properties: `--brand-primary`, `--brand-accent`, `--surface-1`, `--surface-2`
- [ ] **Mission Control Layout** — Redesign `MissionControl.tsx`:
  - Replace top header bar with a vertical left sidebar for navigation
  - Add a "Projects" column to the left to house mission history (see item #6)
  - Widen the output panel to 60% width on desktop
- [ ] **Agent Cards Redesign** — Update `AgentCard.tsx`:
  - Replace flat cards with animated timeline rows (think linear workflow, not a grid)
  - Add agent avatars/icons (unique per agent)
  - Show per-agent elapsed time during active state
- [ ] **Output Tabs Redesign** — Update `OutputTabs.tsx`:
  - Add markdown rendering (install `react-markdown` + `remark-gfm`)
  - Add a "Copy to Clipboard" button per tab
  - Add a "Download as .md" button per tab
- [ ] **Loading State** — Add a mission launch animation:
  - Fullscreen countdown/launch sequence before agents start
  - Particle burst or waveform animation on mission complete

### Files to Modify
- `frontend/src/index.css`
- `frontend/tailwind.config.js`
- `frontend/index.html`
- `frontend/src/components/MissionControl.tsx`
- `frontend/src/components/AgentCard.tsx`
- `frontend/src/components/OutputTabs.tsx`

---

## 🤖 2. Real LLM Outputs — Live Gemini / Ollama Integration

**Goal**: Replace demo mode placeholders with rich, topic-aware, streaming AI responses.

### Tasks
- [ ] **Add Gemini API Mode** — Create `backend/app/services/gemini_client.py`:
  - Use `google-generativeai` Python SDK
  - Add `RUN_MODE="gemini"` to `config.py`
  - Update `OllamaClient` to route to Gemini client when mode is set
  - Store API key in `.env` as `GEMINI_API_KEY`
- [ ] **Streaming Token Output** — Upgrade agent pipeline to stream tokens:
  - Use Ollama's `stream: True` API flag and yield token-by-token
  - Update `stream_updates` in `simulator.py` to pass partial content events
  - Update frontend SSE handler to append tokens to the active output tab in real time
- [ ] **Topic-Aware Demo Simulation** — Improve `_simulate_response()` in `ollama_client.py`:
  - Parse the topic from the prompt and inject it into the simulated output
  - Use template strings rather than static text so every demo run feels unique
- [ ] **Model Selector UI** — Add a dropdown to the header in `MissionControl.tsx`:
  - Options: `Demo`, `Ollama (Local)`, `Gemini API`
  - Sends the selected mode in the `POST /api/start-mission` request body
  - Backend reads `mode` from request and overrides `settings.RUN_MODE` per-mission

### Files to Modify / Create
- `backend/app/services/gemini_client.py` ← **[NEW]**
- `backend/app/services/ollama_client.py`
- `backend/app/core/config.py`
- `backend/app/agents/simulator.py`
- `backend/app/.env` ← **[NEW]**
- `frontend/src/components/MissionControl.tsx`

---

## 🖼️ 3. Asset Sourcing — Live Free Stock Integration

**Goal**: Replace Vision agent's text suggestions with real, clickable, embeddable media links.

### Tasks
- [ ] **Pexels API Integration** — Create `backend/app/services/pexels_client.py`:
  - Free API key from [pexels.com/api](https://www.pexels.com/api/)
  - Extract keyword suggestions from Vision agent output
  - Query Pexels `/v1/videos/search` and `/v1/search` endpoints
  - Return top 3 results per keyword: thumbnail URL, direct page link, license info
- [ ] **Asset Results Panel** — Add a new `AssetGallery.tsx` component:
  - Grid of clickable thumbnail cards linking to Pexels/Pixabay
  - Filter by: Videos / Images / Music
  - "Copy Link" button per result
- [ ] **Keyword Extraction** — Add a utility in `simulator.py` or `asset_agent.py`:
  - Parse the Vision agent's output to extract quoted search terms
  - Pass extracted keywords to `pexels_client` for real-time lookup
- [ ] **Pixabay Fallback** — Add `pixabay_client.py` as a secondary source if Pexels quota is exhausted

### Files to Create / Modify
- `backend/app/services/pexels_client.py` ← **[NEW]**
- `backend/app/services/pixabay_client.py` ← **[NEW]**
- `backend/app/agents/asset_agent.py`
- `frontend/src/components/AssetGallery.tsx` ← **[NEW]**
- `frontend/src/components/OutputTabs.tsx`

---

## 🎙️ 4. Voice Generation — Script-to-Audio

**Goal**: Convert the Scribe agent's script into a narrated audio file using a free TTS service.

### Tasks
- [ ] **TTS Service Integration** — Create `backend/app/services/tts_client.py`:
  - Primary: [Kokoro TTS](https://github.com/hexgrad/kokoro) (local, open-source, high quality)
  - Fallback: `edge-tts` Python package (Microsoft Edge voices, free, no API key needed)
  - Input: script text from Scribe agent
  - Output: `.mp3` file saved to `outputs/{mission_id}/narration.mp3`
- [ ] **Voice Selection UI** — Add a voice picker in `MissionControl.tsx`:
  - Dropdown of available voice presets (e.g., `af_heart`, `am_adam` for Kokoro)
  - Preview button to hear a 5-second clip of each voice
- [ ] **Audio Player in Output** — Add an audio player to `OutputTabs.tsx` under the Script tab:
  - Embed `<audio>` tag that loads `/api/audio/{mission_id}` once generation is complete
  - Show waveform visualizer using `wavesurfer.js` or a CSS animation
- [ ] **New API Endpoint** — Add `GET /api/audio/{mission_id}` in `main.py`:
  - Streams `narration.mp3` from the outputs directory
  - Returns 404 if not yet generated

### Files to Create / Modify
- `backend/app/services/tts_client.py` ← **[NEW]**
- `backend/app/main.py`
- `backend/app/agents/script_agent.py`
- `backend/requirements.txt` (add `edge-tts` or `kokoro`)
- `frontend/src/components/OutputTabs.tsx`
- `frontend/src/components/MissionControl.tsx`

---

## 🎬 5. Video Assembly — Auto-Stitch B-Roll + Audio

**Goal**: Combine the narration audio and sourced stock footage into a rough-cut preview video.

### Tasks
- [ ] **Video Assembly Service** — Create `backend/app/services/video_assembler.py`:
  - Use `moviepy` (free, local) to concatenate stock clips and lay narration audio underneath
  - Sequence: Pexels video clips ordered by scene timestamps from Vision agent output
  - Add simple fade transitions between clips
  - Burn in on-screen text suggestions from the script as subtitles
  - Output: `outputs/{mission_id}/preview.mp4`
- [ ] **Assembly Trigger** — Add a "Assemble Preview" button in the UI (post-mission):
  - Only enabled once all 4 agents are `complete`
  - Sends `POST /api/assemble/{mission_id}`
  - Shows a progress bar while assembly runs in background
- [ ] **New API Endpoints** in `main.py`:
  - `POST /api/assemble/{mission_id}` — triggers MoviePy assembly task
  - `GET /api/video/{mission_id}` — streams the assembled `preview.mp4`
- [ ] **Video Preview Panel** — Add a `VideoPlayer.tsx` component:
  - Appears below the Output Tabs after assembly completes
  - Renders `<video>` tag pointing to `/api/video/{mission_id}`
  - Download button for the output file

### Files to Create / Modify
- `backend/app/services/video_assembler.py` ← **[NEW]**
- `backend/app/main.py`
- `backend/requirements.txt` (add `moviepy`)
- `frontend/src/components/VideoPlayer.tsx` ← **[NEW]**
- `frontend/src/components/MissionControl.tsx`

---

## 💾 6. Mission History — Persistence Between Sessions

**Goal**: Store all past missions in a lightweight database so they survive server restarts and can be browsed or re-opened.

### Tasks
- [ ] **SQLite Database** — Create `backend/app/db/database.py`:
  - Use `SQLModel` (built on SQLAlchemy + Pydantic) for schema definition
  - Table: `missions` — columns: `id`, `topic`, `status`, `progress`, `created_at`, `completed_at`, `output_json`
  - Auto-create DB at startup via `SQLModel.metadata.create_all()`
- [ ] **Persist Mission State** — Update `simulator.py`:
  - Save mission state to DB at each phase completion
  - On server restart, hydrate `self.missions` dict from DB records
- [ ] **New API Endpoints** in `main.py`:
  - `GET /api/missions` — returns list of all past missions (id, topic, status, created_at)
  - `GET /api/missions/{mission_id}` — returns full mission detail including output JSON
  - `DELETE /api/missions/{mission_id}` — deletes a mission and its output files
- [ ] **Mission History Sidebar** — Add `MissionHistory.tsx` component:
  - Left panel listing past missions with topic, status badge, and date
  - Click to reload and display a past mission's output in the main dashboard
  - "New Mission" button to reset state and start fresh

### Files to Create / Modify
- `backend/app/db/database.py` ← **[NEW]**
- `backend/app/db/models.py` ← **[NEW]**
- `backend/app/agents/simulator.py`
- `backend/app/main.py`
- `backend/requirements.txt` (add `sqlmodel`)
- `frontend/src/components/MissionHistory.tsx` ← **[NEW]**
- `frontend/src/components/MissionControl.tsx`

---

## 🧠 7. Agent Memory — Context Chaining & Cross-Session Learning

**Goal**: Give agents access to outputs from previous missions so they improve over time and avoid repetition.

### Tasks
- [ ] **Vector Memory Store** — Create `backend/app/memory/vector_store.py`:
  - Use `chromadb` (already installed in venv) as the local vector database
  - On mission complete, embed each agent's output and store with metadata: `{topic, agent, mission_id, timestamp}`
  - Collection name: `"mission_memory"`
- [ ] **Memory-Augmented Prompts** — Update `BaseAgent.generate()` in `base.py`:
  - Before calling the LLM, query ChromaDB for the top 3 most similar prior outputs on the same agent role
  - Inject retrieved context into the prompt: `"Here are examples from previous successful missions: ..."`
  - Add a `use_memory: bool` flag (default `True`) that can be toggled off
- [ ] **Memory Inspector UI** — Add a `MemoryPanel.tsx` component (optional, dev tool):
  - Displays past similar outputs that were retrieved for the current mission
  - Shows relevance score and source mission ID for each retrieved chunk
- [ ] **Memory Management Endpoint** in `main.py`:
  - `DELETE /api/memory` — clears the entire vector store (fresh start)
  - `GET /api/memory/stats` — returns total stored embeddings count per agent

### Files to Create / Modify
- `backend/app/memory/vector_store.py` ← **[NEW]**
- `backend/app/agents/base.py`
- `backend/app/main.py`
- `frontend/src/components/MemoryPanel.tsx` ← **[NEW]** (optional)

---

## 📦 Session Checklist

```
Priority  Feature                        Effort    Unlocks
────────────────────────────────────────────────────────────
  1 🔴    UI Redesign (Stitch)           Medium    Better UX for all features
  2 🔴    Real LLM Outputs (Gemini)      Low       Actual AI content quality
  3 🟡    Asset Sourcing (Pexels)        Low       Clickable real media links
  4 🟡    Voice Generation (TTS)         Medium    Audio narration output
  5 🟢    Video Assembly (MoviePy)       High      End-to-end video pipeline
  6 🔴    Mission History (SQLite)       Medium    Persistent session data
  7 🟢    Agent Memory (ChromaDB)        High      Cross-session intelligence
```

> 🔴 High Priority — foundational, unlocks other features
> 🟡 Medium Priority — high value, self-contained
> 🟢 Stretch Goal — powerful but requires prior items

---

## 🔧 Quick Setup Reminder

```powershell
# Backend
cd AI-YouTube-Agent-Studio/backend
.\venv\Scripts\activate
$env:RUN_MODE="demo"           # or "local" or "gemini"
python -m uvicorn app.main:app --reload

# Frontend
cd AI-YouTube-Agent-Studio/frontend
npm run dev

# Open
# http://localhost:5173
```
