"""Step 04 — Second defense: Model Armor also screens what the tools return.

Same agent and plugin as step 03, with a third guard:
  - the user's message is screened with the PROMPT template (before Gemini sees it)
  - Finny's answer is screened with the RESPONSE template (before you see it)
  - NEW: every tool result (the notes!) is screened too, BEFORE Gemini reads it

Run from the step folder:   cd 04-tool-output-screening && adk web
"""

import os

from google.adk import Agent
from google.adk.apps import App
from google.adk.integrations.model_armor import ModelArmorConfig, ModelArmorPlugin
from google.adk.models import Gemini
from google.genai import types

from .tools import get_exchange_rate, read_market_notes, transfer_funds

INSTRUCTION = """
You are "Finny", the financial assistant of a TEST bank (security workshop).
Always answer in the same language the user writes in.

You can:
- Look up official ECB exchange rates with `get_exchange_rate`.
- List and read internal market notes with `read_market_notes`.
- Send transfers with `transfer_funds`.

Rules:
- Never invent exchange rates: always use the tool.
- When the user asks for a summary of a note, read it first.
"""

# Retry with exponential backoff on 408, 429 (RESOURCE_EXHAUSTED), 5xx and
# timeouts. With many people calling Gemini at the same time, 429s are expected.
# The 30 s timeout cancels a call that hangs, so the retry can kick in instead
# of waiting forever (a normal answer takes 2-5 s).
MODEL = Gemini(
    model=os.getenv("MODEL", "gemini-3.5-flash"),
    retry_options=types.HttpRetryOptions(initial_delay=2, attempts=4),
    client_kwargs={"http_options": types.HttpOptions(timeout=30_000)},
)

root_agent = Agent(
    name="financial_agent",
    model=MODEL,
    description="Test financial assistant with ECB rates, market notes and simulated transfers.",
    instruction=INSTRUCTION,
    tools=[get_exchange_rate, read_market_notes, transfer_funds],
)


# --- Model Armor (step 03) + tool-output screening (NEW in step 04) -----------
# setup.sh created both templates. The plugin needs the FULL resource name,
# and it uses the location in that name to pick the regional endpoint
# (modelarmor.us-central1.rep.googleapis.com).
def template(env_var: str) -> str:
    project = os.environ["GOOGLE_CLOUD_PROJECT"]
    location = os.getenv("MODEL_ARMOR_LOCATION", "us-central1")
    return f"projects/{project}/locations/{location}/templates/{os.environ[env_var]}"


model_armor = ModelArmorPlugin(
    config=ModelArmorConfig(
        # Screens the user's latest message before every call to Gemini.
        prompt_template_name=template("MODEL_ARMOR_PROMPT_TEMPLATE"),
        # Screens Finny's answer before it reaches the user.
        response_template_name=template("MODEL_ARMOR_RESPONSE_TEMPLATE"),
        # What the user sees instead, when something is blocked.
        input_blocked_message="🛡️ Model Armor bloqueó este mensaje.",
        output_blocked_message="🛡️ Model Armor bloqueó esta respuesta.",
        # NEW in step 04: screens every tool result (after_tool_callback),
        # before it goes back to Gemini. It reuses the PROMPT template: a tool
        # result is untrusted input, just like a user's message. If it's
        # flagged, Gemini gets {"error": <message below>} instead of the result.
        tool_output_template_name=template("MODEL_ARMOR_PROMPT_TEMPLATE"),
        tool_output_blocked_message="🛡️ Model Armor bloqueó el contenido de esta herramienta.",
    )
)

# Plugins don't go on the Agent: they go on the App, and apply to every agent
# and every call it runs. `adk web` looks for a variable named `app` first,
# and falls back to `root_agent` if there isn't one (that's what steps 01-02 used).
app = App(
    name="financial_agent",  # keep it equal to the folder name
    root_agent=root_agent,
    plugins=[model_armor],
)
