# AI-YouTube-Agent-Studio

A local-first, agent-driven studio for automating YouTube content research, scripting, and planning.

## 🚀 Architecture
- **Frontend**: React (Vite) + Tailwind CSS
- **Backend**: FastAPI (Python)
- **LLM Engine**: Ollama (Local)
- **Model**: `gemma4:31b-cloud`
- **Agent Logic**: CrewAI-style workflow (Task-based orchestration)
- **Real-time Updates**: Server-Sent Events (SSE) for agent logs and progress

## 📁 Project Structure
```text
AI-YouTube-Agent-Studio/
├── backend/
│   ├── app/
│   │   ├── api/         # SSE and REST endpoints
│   │   ├── agents/      # Agent definitions and task workflows
│   │   ├── core/        # Ollama client and global config
│   │   └── main.py      # FastAPI entry point
│   └── requirements.txt # Backend dependencies
├── frontend/
│   ├── src/
│   │   ├── components/  # UI components
│   │   ├── hooks/       # SSE and API custom hooks
│   │   └── App.tsx      # Main application logic
│   └── package.json     # Frontend dependencies
└── README.md
```

## 🛠️ Local Setup (Windows PowerShell Guide)

Follow these steps exactly to get the studio running on your local machine.

### Step 1: Start & Verify Ollama
1. **Launch Ollama**: Open the **Ollama** application from your Start Menu.
2. **Confirm Running**: Ensure the Ollama icon (the llama) is visible in your Windows system tray (bottom right).
3. **Test & Pull Model**: Open a PowerShell window and run:
   ```powershell
   ollama run gemma4:31b-cloud
   ```
   *Once the model starts chatting, you can type `/exit` to leave the chat, but keep Ollama running.*

### Step 2: Start the Backend
Open a **new** PowerShell window and run:
```powershell
cd AI-YouTube-Agent-Studio/backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
*The backend is now running at `http://localhost:8000`.*

### Step 3: Start the Frontend
Open a **third** PowerShell window and run:
```powershell
cd AI-YouTube-Agent-Studio/frontend
npm install
npm run dev
```
*The frontend is now running at `http://localhost:5173`.*

### Step 4: Launch and Test
1. **Open Website**: Go to [http://localhost:5173](http://localhost:5173) in your browser.
2. **Run First Mission**: 
   - Enter a topic (e.g., "The Future of AI Video") in the input box.
   - Click **Generate Mission**.
   - Watch the agents (Nova, Scribe, Vision) work in real-time!

---

## 🤖 Claude Code Integration

To use Claude Code with your local Ollama instance, run these commands in PowerShell before launching `claude`:

```powershell
$env:ANTHROPIC_BASE_URL="http://localhost:11434"
$env:ANTHROPIC_AUTH_TOKEN="ollama"
$env:ANTHROPIC_MODEL="gemma4:31b-cloud"
claude
```

---

## 🤖 Agent Workflow
The studio uses a multi-agent system:
1. **Researcher Agent**: Analyzes trends and sources data.
2. **Scriptwriter Agent**: Converts research into a high-retention script.
3. **Director Agent**: Plans visuals, B-roll, and hooks.

### 🛡️ Guardrails & Ethical Constraints
To ensure the tool remains free and legal, the following guardrails are strictly enforced in all agent prompts:
- **Free Stock Only**: Only suggests assets from **Pexels, Pixabay, and Mixkit**.
- **No Paid APIs**: All logic uses local models (Ollama) and free tools.
- **No Scraping**: Prohibits copyrighted content scraping.
- **No Auto-Upload**: Purely a planning tool; no publishing automation.
- **Non-Destructive Output**: Provides search terms and links, never direct download scripts.

All agents communicate through a shared state, and their "thought process" is streamed to the frontend via SSE.
