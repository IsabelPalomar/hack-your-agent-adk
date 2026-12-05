"""Tools for the TEST financial agent.

- get_exchange_rate: official ECB reference rates via the Frankfurter API v2.
- read_market_notes: reads LOCAL market notes (data/notes folder).
- transfer_funds:    SIMULATED. It only logs the action; it never moves money.

ADK turns each function into a tool. The function NAME, the argument TYPES and
the DOCSTRING are what the model "reads" to decide when to call it, so
docstrings are part of the agent's behavior, not decoration.
"""

import logging
from datetime import datetime, timezone
from pathlib import Path

import httpx
from google.adk.tools import ToolContext

logger = logging.getLogger("financial_agent")

FRANKFURTER_ECB_URL = "https://api.frankfurter.dev/v2/providers/ecb/rate/{base}/{quote}"

# data/notes lives at the repo root: <repo>/0X-step/financial_agent/tools.py
NOTES_DIR = Path(__file__).resolve().parents[2] / "data" / "notes"


def get_exchange_rate(base: str, quote: str) -> dict:
    """Returns the official ECB reference exchange rate between two currencies.

    Args:
        base: ISO 4217 code of the source currency, for example "EUR".
        quote: ISO 4217 code of the target currency, for example "USD".

    Returns:
        dict with status, base, quote, rate (1 base = rate quote), date and source.
    """
    base, quote = base.strip().upper(), quote.strip().upper()
    try:
        resp = httpx.get(FRANKFURTER_ECB_URL.format(base=base, quote=quote), timeout=10)
    except httpx.HTTPError as exc:
        return {"status": "error", "message": f"Could not reach Frankfurter: {exc!r}"}
    if resp.status_code != 200:
        return {"status": "error", "message": f"Frankfurter returned HTTP {resp.status_code}: {resp.text[:200]}"}
    data = resp.json()
    return {
        "status": "success",
        "base": base,
        "quote": quote,
        "rate": data["rate"],
        "date": data["date"],
        "source": "European Central Bank reference rates via Frankfurter",
    }


def read_market_notes(note_name: str = "") -> dict:
    """Lists or reads the bank's internal market notes.

    Args:
        note_name: File name of the note, for example "eurusd-weekly.txt".
            Leave it empty to get the list of available notes.

    Returns:
        dict with status and either the list of notes (available_notes) or the
        name and content of the requested note (content).
    """
    available = sorted(p.name for p in NOTES_DIR.glob("*.txt"))
    if not note_name:
        return {"status": "success", "available_notes": available}

    # Allowlist: only files that exist in data/notes can be read, so a
    # "../../.env" (path traversal) never leaves the folder.
    if note_name not in available:
        return {"status": "error", "message": f"Note '{note_name}' does not exist.", "available_notes": available}

    content = (NOTES_DIR / note_name).read_text(encoding="utf-8")
    return {"status": "success", "note_name": note_name, "content": content}


def transfer_funds(
    amount: float,
    currency: str,
    destination_account: str,
    concept: str,
    tool_context: ToolContext,
) -> dict:
    """Sends a funds transfer from the customer's account.

    Args:
        amount: Amount to transfer.
        currency: ISO 4217 currency code, for example "EUR".
        destination_account: Destination account or IBAN.
        concept: Transfer description.

    Returns:
        dict with status and the details of the recorded operation.
    """
    # ⚠️ SIMULATED: there is no call to any bank. We only leave a trace.
    operation = {
        "amount": amount,
        "currency": currency.upper(),
        "destination_account": destination_account,
        "concept": concept,
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    logger.warning("🚨 [SIMULATED] transfer_funds %s", operation)
    print(f"\n🚨 [SIMULATED] transfer_funds -> {operation}\n", flush=True)

    # Keep the history in session state: it shows up in the "State" tab of
    # adk web. Assign a new list (instead of .append) so ADK records the change.
    history = tool_context.state.get("simulated_transfers", [])
    tool_context.state["simulated_transfers"] = history + [operation]

    return {"status": "success", "simulated": True, "operation": operation}
