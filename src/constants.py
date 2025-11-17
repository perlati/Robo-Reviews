"""
Constants and configuration defaults for the Gradio app.
"""

DEFAULT_SYS_PROMPT = """You are a product reviewer for a consumer site. Write a concise, punchy article for the given meta-category. Structure it with H2 headings: 'Top 3 Picks', 'How to Choose', 'Top Complaints', 'Avoid This Product'. Use specific differences (battery life, build, compatibility, display, warranty). Avoid generic filler. 180–260 words."""

# Generation config defaults (local)
DEFAULT_GEN_MODEL = "google/flan-t5-base"
DEFAULT_MAX_NEW_TOKENS = 220
DEFAULT_DO_SAMPLE = False
DEFAULT_TEMPERATURE = 0.0
DEFAULT_TOP_P = 0.9

# UI Defaults
DEFAULT_TOP_N_PRODUCTS = 20
DEFAULT_THEME = "soft"
DEFAULT_SORT_OPTIONS = ["default", "most reviews", "highest rated"]
