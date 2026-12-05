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
> Requirement: [Setup](../setup/SETUP.md) done and section 0 below (`.env` at the repo root).

## 0. Activate your Google Cloud credits

We do this together at the start of the workshop (~10 min). You need the
[Setup](../setup/SETUP.md) done first: `python setup/check.py --before`
shows all ✅.

**1. Redeem your credits.** Open the credits link the organizers share
during the workshop, sign in with the **same Google account** you used in
the Setup, and accept. Your credits go into a **billing account**.

**2. Create a project.** Open https://console.cloud.google.com/projectcreate,
give it a name (e.g. `hack-your-agent`) and, if the page asks for a billing
account, choose the one with your credits. Click **Create**.

Then copy the **project ID**: it's shown under the name and can be different
from it (e.g. `hack-your-agent-482913`).

> If the project was created without billing, link it: in the console open
> **Billing** → **Link a billing account** and choose the one with your credits.

**3. Connect everything.** From the repo root, with the virtual environment
active:

```bash
bash setup/setup.sh YOUR_PROJECT_ID
```

It enables the APIs, creates `.env` and the Model Armor templates
([details](../setup/SETUP.md#what-setupsh-does-workshop-day)).
✅ It ends with `🎉 Google Cloud is ready`.

**4. Run the full check.**

```bash
python setup/check.py
```

✅ Every line is ✅, including `Gemini (...) replied: OK` and
`Model Armor templates work`. Something red? See
[Troubleshooting](../setup/SETUP.md#troubleshooting).

## Run it

```bash
cd 01-base-agent
adk web
```

> Using Cloud Shell? Start it with `adk web --host 0.0.0.0 --port 8080 --allow_origins "https://8080-$WEB_HOST"` and
> open it with **Web Preview** ([details](../setup/CLOUD_SHELL.md#3-open-adk-web)).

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
