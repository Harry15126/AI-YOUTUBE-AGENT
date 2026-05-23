from .base import BaseAgent
from app.core.guardrails import get_guardrail_prompt as get_guardrails

class ScriptAgent(BaseAgent):
    def __init__(self, mission_id, simulator):
        super().__init__("Scribe", "Scriptwriter", mission_id, simulator)

    async def run(self, research_data: str) -> str:
        await self.log("Developing script based on research...", "info")

        prompt = f"""
        You are a world-class YouTube Scriptwriter specializing in high-retention storytelling.
        Using the following research data:
        ---
        {research_data}
        ---
        Write a full YouTube script. Include:
        - A high-tension hook (first 30 seconds).
        - A structured body with engaging transitions.
        - A strong Call to Action (CTA).
        - Suggestions for on-screen text.

        Make it conversational and punchy.
        {get_guardrails()}
        """

        result = await self.generate(prompt)
        await self.save_output("script.md", result)
        await self.log("Scripting phase complete.", "success")
        return result
