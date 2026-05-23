import os
import json
from abc import ABC, abstractmethod
from datetime import datetime
from app.core.config import settings
from app.services.ollama_client import ollama_client

class BaseAgent(ABC):
    def __init__(self, name: str, role: str, mission_id: str, simulator):
        self.name = name
        self.role = role
        self.mission_id = mission_id
        self.simulator = simulator
        self.model = settings.MODEL_NAME
        self.output_dir = f"backend/outputs/{mission_id}"
        os.makedirs(self.output_dir, exist_ok=True)

    async def log(self, message: str, log_type: str = "info"):
        await self.simulator._add_log(self.mission_id, f"[{self.name}] {message}", log_type)

    async def save_output(self, filename: str, content: str):
        path = os.path.join(self.output_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return path

    async def generate(self, prompt: str) -> str:
        await self.log(f"Thinking about the task...", "thought")
        # Using the dedicated OllamaClient service to support demo mode.
        # Exceptions are handled by the MissionSimulator to ensure consistent error state.
        return await ollama_client.generate_response(prompt, model_override=self.model)

    @abstractmethod
    async def run(self, input_data: any) -> any:
        pass
