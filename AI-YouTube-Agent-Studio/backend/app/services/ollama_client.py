import os
import httpx
import asyncio
import random
from app.core.config import settings

class OllamaClient:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = os.getenv("OLLAMA_MODEL", settings.MODEL_NAME)
        self.run_mode = settings.RUN_MODE

    async def check_connection(self) -> bool:
        """Verify if Ollama is reachable. Always true in demo mode."""
        if self.run_mode == "demo":
            return True
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.base_url}/api/tags", timeout=2.0)
                return response.status_code == 200
        except Exception:
            return False

    async def generate_response(self, prompt: str, model_override: str = None) -> str:
        """Generic wrapper for Ollama chat completion. Uses simulation in demo mode."""
        if self.run_mode == "demo":
            return await self._simulate_response(prompt)

        model = model_override or self.model
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/api/chat",
                    json={
                        "model": model,
                        "messages": [{"role": "user", "content": prompt}],
                        "stream": False
                    },
                    timeout=120.0
                )
                response.raise_for_status()
                data = response.json()
                return data['message']['content']
        except Exception as e:
            print(f"Ollama connection failure: {str(e)}. Falling back to simulated response.")
            return await self._simulate_response(prompt)

    async def _simulate_response(self, prompt: str) -> str:
        """Simulates an AI response based on the agent's prompt."""
        await asyncio.sleep(random.uniform(1.0, 3.0))

        if "Strategist" in prompt or "Research" in prompt:
            return "DEMO MODE: [Research Results]\n1. The Paradox of Local AI\n2. Why 31B models are the sweet spot\n3. Top 5 Ollama setups for 2026\n\nAudience: AI enthusiasts, developers, and tech-curious creators."
        elif "Scriptwriter" in prompt or "Script" in prompt:
            return "DEMO MODE: [Script Draft]\n(Sfx: Digital glitch)\nHOST: Welcome to the future. Today, we're not just talking about AI, we're running it locally...\n\n(Cut to: B-roll of server racks and code screens)"
        elif "Director" in prompt or "Asset" in prompt:
            return "DEMO MODE: [Asset Plan]\n00:00-00:10: Cinematic zoom on GPU\n00:10-00:30: Montage of open-source logos\nSuggested keywords: ' futuristic server', 'cyberpunk code', 'minimalist tech office'"
        elif "SEO" in prompt or "Optimizer" in prompt:
            return "DEMO MODE: [SEO Bundle]\nTitle: local-AI: The Secret Weapon for Creators\nDescription: Stop paying for APIs. Run your agents locally.\nTags: #AI #Ollama #LocalLLM #CreatorEconomy"

        return "DEMO MODE: A simulated response to the requested prompt."

ollama_client = OllamaClient()
