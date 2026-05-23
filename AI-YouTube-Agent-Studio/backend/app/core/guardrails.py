# Agent Guardrails and Constraints

# These constraints are injected into agent prompts to ensure compliance with free-tooling and legal requirements.

# Asset Sources
FREE_STOCK_SOURCES = "Pexels, Pixabay, and Mixkit"

# Core Constraints
CONSTRAINTS = [
    "Use ONLY free stock sources (Pexels, Pixabay, Mixkit) for any visual/audio asset suggestions.",
    "DO NOT suggest or use any paid APIs or subscription services.",
    "DO NOT attempt to perform copyrighted scraping of restricted content.",
    "DO NOT provide direct download links or automation scripts for downloading; provide search terms and official site links only.",
    "Do not suggest any auto-uploading or API-based publishing to YouTube."
]

def get_guardrail_prompt() -> str:
    return "\n\n### ⚠️ STRICT MISSION GUARDRAILS:\n" + "\n".join([f"- {c}" for c in CONSTRAINTS])
