from .base import BaseAgent
from app.core.guardrails import get_guardrail_prompt as get_guardrails

class AssetPlannerAgent(BaseAgent):
    def __init__(self, mission_id, simulator):
        super().__init__("Vision", "Director", mission_id, simulator)

    async def run(self, script_data: str) -> str:
        await self.log("Planning visual assets and B-roll...", "info")

        prompt = f"""
        You are a professional YouTube Video Editor and Director.
        Based on this script:
        ---
        {script_data}
        ---
        Create a visual asset plan:
        1. List of B-roll clips needed (timestamps and descriptions).
        2. Suggestions for animations or graphics.
        3. Recommended stock footage keywords.
        4. Visual cues for the editor.

        Format as a scene-by-scene table or list.
        {get_guardrails()}
        """

        result = await self.generate(prompt)
        await self.save_output("assets.md", result)
        await self.log("Asset planning complete.", "success")
        return result
