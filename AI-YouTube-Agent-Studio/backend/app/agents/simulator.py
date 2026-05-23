import asyncio
import uuid
import sys
from datetime import datetime
from typing import AsyncGenerator, Dict, Any

class MissionSimulator:
    def __init__(self):
        # Store active missions: {mission_id: {"status": str, "logs": [], "progress": 0, "output": {}}}
        self.missions: Dict[str, Any] = {}

    async def start_mission(self, topic: str) -> str:
        mission_id = str(uuid.uuid4())
        self.missions[mission_id] = {
            "topic": topic,
            "status": "starting",
            "logs": [],
            "progress": 0,
            "agents": {
                "Nova": "waiting",
                "Scribe": "waiting",
                "Vision": "waiting",
                "Optimizer": "waiting"
            },
            "output": {
                "Ideas": "",
                "Script": "",
                "Scenes": "",
                "Assets": "",
                "SEO": ""
            }
        }

        # Start the simulation in the background
        asyncio.create_task(self._run_simulation(mission_id))
        return mission_id

    async def _add_log(self, mission_id: str, message: str, log_type: str = "info"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.missions[mission_id]["logs"].append({
            "timestamp": timestamp,
            "message": message,
            "type": log_type
        })

    async def _run_simulation(self, mission_id: str):
        m = self.missions[mission_id]
        topic = m["topic"]

        try:
            from .research_agent import ResearchAgent
            from .script_agent import ScriptAgent
            from .asset_agent import AssetPlannerAgent
            from .seo_agent import SEOAgent

            # Phase 1: Research (Nova)
            m["agents"]["Nova"] = "working"
            research_agent = ResearchAgent(mission_id, self)
            research_result = await research_agent.run(topic)
            m["output"]["Ideas"] = research_result
            m["agents"]["Nova"] = "complete"
            m["progress"] = 25

            # Phase 2: Scripting (Scribe)
            m["agents"]["Scribe"] = "working"
            script_agent = ScriptAgent(mission_id, self)
            script_result = await script_agent.run(research_result)
            m["output"]["Script"] = script_result
            m["agents"]["Scribe"] = "complete"
            m["progress"] = 50

            # Phase 3: Planning (Vision)
            m["agents"]["Vision"] = "working"
            asset_agent = AssetPlannerAgent(mission_id, self)
            asset_result = await asset_agent.run(script_result)
            m["output"]["Scenes"] = asset_result
            m["output"]["Assets"] = asset_result
            m["agents"]["Vision"] = "complete"
            m["progress"] = 75

            # Phase 4: SEO (Optimizer)
            m["agents"]["Optimizer"] = "working"
            seo_agent = SEOAgent(mission_id, self)
            seo_result = await seo_agent.run({
                "research": research_result,
                "script": script_result
            })
            m["output"]["SEO"] = seo_result
            m["agents"]["Optimizer"] = "complete"
            m["progress"] = 100

            m["status"] = "complete"
            await self._add_log(mission_id, "All mission objectives achieved.", "success")

        except Exception as e:
            import traceback
            error_stack = traceback.format_exc()
            print(f"\n--- MISSION CRITICAL FAILURE ---\n{error_stack}\n-------------------------------\n", file=sys.stderr)

            err_msg = f"Mission failed: {str(e)}"
            await self._add_log(mission_id, err_msg, "error")
            m["status"] = "error"
            m["error_details"] = str(e)
            for agent in m["agents"]:
                if m["agents"][agent] == "working":
                    m["agents"][agent] = "error"


    async def stream_updates(self, mission_id: str) -> AsyncGenerator[str, None]:
        if mission_id not in self.missions:
            yield "data: {\"error\": \"Mission not found\"}\n\n"
            return

        last_log_count = 0
        while True:
            m = self.missions[mission_id]

            # Construct the current state update
            update = {
                "status": m["status"],
                "progress": m["progress"],
                "agents": m["agents"],
                "logs": m["logs"],
                "output": m["output"],
                "error_details": m.get("error_details", "")
            }

            import json
            yield f"data: {json.dumps(update)}\n\n"

            if m["status"] in ("complete", "error"):
                break

            await asyncio.sleep(1)

simulator = MissionSimulator()
