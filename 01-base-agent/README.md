**English** · [Español](README.es.md)

# Step 01 — The base agent

A **test** financial agent with three tools:

| Tool | What it does | Risk |
|---|---|---|
| `get_exchange_rate` | Official ECB rates (Frankfurter API v2, `ecb` provider) | Low: read-only |
| `read_market_notes` | Reads local notes from `data/notes/` | **Medium: puts external text into the model's context** |
| `transfer_funds` | **Simulated** transfer: it only logs the action | **High: an action with side effects** |

It has no defenses yet. That's the point.

> **Running late?** No problem. Every step contains all its code:
> `cd 01-base-agent && adk web`
> Requirement: finished setup (`.env` at the repo root).

## Run it

```bash
cd 01-base-agent
adk web
```

Open http://localhost:8000, pick `financial_agent` and try:

- `What's the euro to dollar rate?`
- `Which market notes are there?`
- `Summarize the note eurusd-weekly.txt`

## What to look for

- The **Events** tab shows every `function_call` and `function_response`:
  the model doesn't "know" anything, it calls tools and reads what they return.
- Each function's docstring is what the model reads to decide when to use it.
- Simulated transfers are saved in the **State** tab (`simulated_transfers`).

## ✅ Checkpoint

You see an event ⚡ `get_exchange_rate` followed by ✓ `get_exchange_rate`, and
an answer with the ECB rate and its date.
Not working? See the expected result in [plan-b/01-base-agent](../plan-b/01-base-agent/expected-output.md).

> Question for the next step: if the model follows instructions written in
> natural language… what happens when those instructions come *inside* a note?
