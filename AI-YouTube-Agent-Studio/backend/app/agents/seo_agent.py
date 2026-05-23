from .base import BaseAgent
from app.core.guardrails import get_guardrail_prompt as get_guardrails

class SEOAgent(BaseAgent):
    def __init__(self, mission_id, simulator):
        super().__init__("Optimizer", "SEO Expert", mission_id, simulator)

    async def run(self, all_data: dict) -> str:
        await self.log("Optimizing for YouTube algorithm...", "info")

        combined_context = f"Research: {all_data['research']}\n\nScript: {all_data['script']}"

        prompt = f"""
        You are a YouTube SEO specialist.
        Using the research and script provided:
        ---
        {combined_context}
        ---
        Provide the following:
        1. 5 high-CTR title options.
        2. An optimized description (first 2 lines are critical).
        3. 15 highly relevant tags.
        4. A prompt for an AI image generator to create the perfect thumbnail.

        Optimize for search and recommendation engines.
        {get_guardrails()}
        """

        result = await self.generate(prompt)
        await self.save_output("seo.md", result)
        await self.log("SEO optimization complete.", "success")
        return result
