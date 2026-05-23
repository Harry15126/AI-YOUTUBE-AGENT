from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.agents.simulator import simulator
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MissionRequest(BaseModel):
    topic: str

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": settings.MODEL_NAME}

@app.post("/api/start-mission")
async def start_mission(request: MissionRequest):
    if not request.topic:
        raise HTTPException(status_code=400, detail="Topic is required")

    mission_id = await simulator.start_mission(request.topic)
    return {"mission_id": mission_id}

@app.get("/api/mission-stream/{mission_id}")
async def mission_stream(mission_id: str):
    return StreamingResponse(
        simulator.stream_updates(mission_id),
        media_type="text/event-stream"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
