from .base import BaseAgent
from app.core.guardrails import get_guardrail_prompt as get_guardrails

class ResearchAgent(BaseAgent):
    def __init__(self, mission_id, simulator):
        super().__init__("Nova", "Researcher", mission_id, simulator)

    async def run(self, topic: str) -> str:
        await self.log(f"Starting deep research on topic: {topic}", "info")

        prompt = f"""
        You are an expert YouTube Content Strategist.
        Analyze the topic: '{topic}'.
        Provide:
        1. 3 unique, high-click-through-rate (CTR) video ideas.
        2. Key target audience pain points.
        3. Current trends related to this topic.

        Format the output clearly with headings.
        {get_guardrails()}
        """

        result = await self.generate(prompt)
        await self.save_output("research.md", result)
        await self.log("Research phase complete. Ideas generated.", "success")
        return result
