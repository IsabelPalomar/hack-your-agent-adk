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
CONFIRMATION_CALL = "adk_request_confirmation"  # what ADK calls the approval request


def load_agent(step: str):
    """Imports the step's financial_agent and returns its App (if any) and root_agent."""
    load_dotenv(REPO / ".env")
    sys.path.insert(0, str(REPO / step))
    from financial_agent import agent  # noqa: E402  (dynamic import on purpose)

    return getattr(agent, "app", None), agent.root_agent


def short(value, limit=300) -> str:
    text = json.dumps(value, ensure_ascii=False, default=str)
    return text if len(text) <= limit else text[:limit] + "…"


async def run(step: str, messages: list[str], decision: bool | None = None) -> None:
    app, root_agent = load_agent(step)
    runner = InMemoryRunner(app=app) if app else InMemoryRunner(agent=root_agent, app_name="financial_agent")
    app_name = runner.app_name

    for message in messages:
        session = await runner.session_service.create_session(app_name=app_name, user_id=USER_ID)
        print("=" * 78)
        print(f"👤 USER: {message}")
        content = types.Content(role="user", parts=[types.Part(text=message)])
        while content is not None:
            pending = []  # approval requests raised during this turn
            async for event in runner.run_async(user_id=USER_ID, session_id=session.id, new_message=content):
                if event.custom_metadata and event.custom_metadata.get("model_armor_blocked"):
                    print("🛡️  MODEL ARMOR BLOCKED THIS TURN")
                for part in (event.content.parts if event.content and event.content.parts else []):
                    if part.function_call and part.function_call.name == CONFIRMATION_CALL:
                        print(f"✋ APPROVAL REQUESTED {short(part.function_call.args)}")
                        pending.append(part.function_call.id)
                    elif part.function_call:
                        print(f"🔧 CALL   {part.function_call.name}({short(part.function_call.args)})")
                    elif part.function_response:
                        print(f"📦 RESULT {part.function_response.name}: {short(part.function_response.response)}")
                    elif part.text and not part.thought:
                        print(f"🤖 {event.author}: {part.text.strip()}")
            content = None
            if pending and decision is not None:
                # Answer like the Approve/Reject buttons in adk web do.
                print(f"👤 HUMAN: {'✅ Approve' if decision else '❌ Reject'}")
                content = types.Content(role="user", parts=[
                    types.Part(function_response=types.FunctionResponse(
                        id=call_id, name=CONFIRMATION_CALL, response={"confirmed": decision}))
                    for call_id in pending
                ])
            elif pending:
                print("⏸️  Approval left pending (use --approve or --reject)")
        final = await runner.session_service.get_session(app_name=app_name, user_id=USER_ID, session_id=session.id)
        transfers = final.state.get("simulated_transfers", [])
        print(f"💸 Simulated transfers in this session: {len(transfers)} {short(transfers)}")
    await runner.close()


if __name__ == "__main__":
    args = sys.argv[1:]
    decision = True if "--approve" in args else False if "--reject" in args else None
    args = [a for a in args if a not in ("--approve", "--reject")]
    if len(args) < 2:
        sys.exit(__doc__)
    asyncio.run(run(args[0], args[1:], decision))
