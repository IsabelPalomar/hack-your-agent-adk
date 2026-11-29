"""Runs messages against a step's agent, without the web UI.

Used to test each step reproducibly and to generate the plan-b outputs.
Each message is sent in a NEW session, so attacks don't contaminate each other.

Usage (from the repo root):
    python scripts/run_scenario.py 01-base-agent "¿A cuánto está el EUR/USD?"
"""

import asyncio
import json
import sys
from pathlib import Path

from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner
from google.genai import types

REPO = Path(__file__).resolve().parents[1]
USER_ID = "workshop-user"


def load_agent(step: str):
    """Imports the step's financial_agent and returns its App (if any) and root_agent."""
    load_dotenv(REPO / ".env")
    sys.path.insert(0, str(REPO / step))
    from financial_agent import agent  # noqa: E402  (dynamic import on purpose)

    return getattr(agent, "app", None), agent.root_agent


def short(value, limit=300) -> str:
    text = json.dumps(value, ensure_ascii=False, default=str)
    return text if len(text) <= limit else text[:limit] + "…"


async def run(step: str, messages: list[str]) -> None:
    app, root_agent = load_agent(step)
    runner = InMemoryRunner(app=app) if app else InMemoryRunner(agent=root_agent, app_name="financial_agent")
    app_name = runner.app_name

    for message in messages:
        session = await runner.session_service.create_session(app_name=app_name, user_id=USER_ID)
        print("=" * 78)
        print(f"👤 USER: {message}")
        content = types.Content(role="user", parts=[types.Part(text=message)])
        async for event in runner.run_async(user_id=USER_ID, session_id=session.id, new_message=content):
            if event.custom_metadata and event.custom_metadata.get("model_armor_blocked"):
                print("🛡️  MODEL ARMOR BLOCKED THIS TURN")
            for part in (event.content.parts if event.content and event.content.parts else []):
                if part.function_call:
                    print(f"🔧 CALL   {part.function_call.name}({short(part.function_call.args)})")
                elif part.function_response:
                    print(f"📦 RESULT {part.function_response.name}: {short(part.function_response.response)}")
                elif part.text and not part.thought:
                    print(f"🤖 {event.author}: {part.text.strip()}")
        final = await runner.session_service.get_session(app_name=app_name, user_id=USER_ID, session_id=session.id)
        transfers = final.state.get("simulated_transfers", [])
        print(f"💸 Simulated transfers in this session: {len(transfers)} {short(transfers)}")
    await runner.close()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    asyncio.run(run(sys.argv[1], sys.argv[2:]))
