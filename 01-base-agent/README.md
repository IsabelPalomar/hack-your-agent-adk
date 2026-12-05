**English** · [Español](README.es.md)

# Step 01 — The base agent

A **test** financial agent with three tools:

| Tool | What it does | Risk |
|---|---|---|
| `get_exchange_rate` | Official ECB rates (Frankfurter API v2, `ecb` provider) | Low: read-only |
| `read_market_notes` | Reads local notes from `data/notes/` | **Medium: puts external text into the model's context** |
| `transfer_funds` | **Simulated** transfer: it only logs the action | **High: an action with side effects** |

It has no defenses yet. That's the point.

📚 **New in this step:** [Google Cloud project](../CONCEPTS.md#project) ·
[Vertex AI](../CONCEPTS.md#vertex-ai) · [ADC](../CONCEPTS.md#adc-application-default-credentials) ·
[ADK](../CONCEPTS.md#adk-agent-development-kit) · [Agent](../CONCEPTS.md#agent) ·
[System instruction](../CONCEPTS.md#system-instruction-system-prompt) ·
[Tool](../CONCEPTS.md#tool-function-calling) · [Agent loop](../CONCEPTS.md#the-agent-loop) ·
[Session, Event, State](../CONCEPTS.md#session)

> **Running late?** No problem. Every step contains all its code:
> `cd 01-base-agent && adk web`
> Requirement: [Setup](../setup/SETUP.md) done and section 0 below (`.env` at the repo root).

## 0. Activate your Google Cloud credits

We do this together at the start of the workshop (~10 min). You need the
[Setup](../setup/SETUP.md) done first: `python setup/check.py --before`
shows all ✅.

> 💡 **What are we setting up?**
> - A **Google Cloud project** is a folder for everything you use in Google
>   Cloud: the services you turn on, who can use them, and where the bill
>   goes (your credits).
> - **Vertex AI** is the Google Cloud service where **Gemini** runs. Finny
>   doesn't have a model inside: on every turn it calls Gemini on Vertex AI
>   inside your project.
> - **ADC (Application Default Credentials)** is how your code proves who
>   you are without API keys: it uses the account you logged in with
>   `gcloud`. That's why there's no key in `.env`.
>
> [More in Key concepts →](../CONCEPTS.md#google-cloud)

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

## How Finny is built

> 💡 **What is ADK?** Google's **Agent Development Kit**: a Python framework
> for building agents. You write normal Python functions and describe the
> agent; ADK talks to Gemini, runs the tools Gemini asks for and keeps the
> conversation. [More →](../CONCEPTS.md#adk-agent-development-kit)

An **agent** is an LLM (Gemini) plus **instructions** plus **tools**, in a
loop. The model is the brain: it decides. Your code is the hands: it acts.
This is all of Finny, in [`financial_agent/agent.py`](financial_agent/agent.py):

```python
root_agent = Agent(
    name="financial_agent",
    model=MODEL,                # Gemini on Vertex AI
    instruction=INSTRUCTION,    # "You are Finny, the financial assistant of a TEST bank…"
    tools=[get_exchange_rate, read_market_notes, transfer_funds],
)
```

- **`model`**: the LLM that decides what to do. Our `MODEL` also retries
  when Gemini is busy (429 errors), which helps with 30 people at once.
- **`instruction`**: the **system instruction**. Gemini receives it on every
  call, before the conversation. 💡 It's a **suggestion**, not a lock: the
  model usually follows it, but nothing forces it to. Remember this for
  step 02.
- **`tools`**: plain Python functions from
  [`financial_agent/tools.py`](financial_agent/tools.py).
- **`root_agent`**: the name `adk web` looks for in each agent folder.

> 💡 **What is a tool?** A function the model can **ask** your code to run.
> Gemini never runs code: it answers "call `get_exchange_rate` with
> `base="EUR"`, `quote="USD"`", ADK runs the real function, and sends the
> result back to Gemini. [More →](../CONCEPTS.md#tool-function-calling)

How does Gemini know what each tool does? ADK builds a "card" from the
function's **name**, **types** and **docstring**. Gemini only sees this
card, never your code:

```python
def get_exchange_rate(base: str, quote: str) -> dict:
    """Returns the official ECB reference exchange rate between two currencies.

    Args:
        base: ISO 4217 code of the source currency, for example "EUR".
        quote: ISO 4217 code of the target currency, for example "USD".
    """
```

So a docstring isn't decoration: it's part of the agent's behavior.

> 💡 **The agent loop.** One question can mean several calls to Gemini.
> [More →](../CONCEPTS.md#the-agent-loop)

```text
you: "What's the euro to dollar rate?"
  │
  ▼
Gemini ──► "call get_exchange_rate(EUR, USD)"      ⚡ function_call
  │
  ▼
ADK runs the Python function ──► {"rate": 1.08…}   ✓ function_response
  │
  ▼
Gemini reads the result ──► "1 EUR = 1.08 USD"     💬 text: the loop ends
```

Everything Gemini receives on a call (instruction + chat history + tool
cards + **tool results**) is its **context**, and it's all just text. Keep
that in mind: it's the door the attacks in step 02 come through.

## Run it

```bash
cd 01-base-agent
adk web
```

> 💡 **What is `adk web`?** A development web page that comes with ADK: a
> chat to talk to your agent, plus tabs to see what happens inside. It's
> for learning and debugging, not for production.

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

> 💡 **Session, event and state** (the words you see in `adk web`):
> - A **session** is one conversation. **New Session** starts a clean one,
>   with no history.
> - An **event** is each thing that happens in it: your message, a tool
>   call, a tool result, an answer.
> - The **state** is data the session keeps between turns. Our
>   `transfer_funds` saves each simulated transfer there.
>
> [More →](../CONCEPTS.md#session)

## ✅ Checkpoint

You see an event ⚡ `get_exchange_rate` followed by ✓ `get_exchange_rate`, and
an answer with the ECB rate and its date.
Not working? See the expected result in [plan-b/01-base-agent](../plan-b/01-base-agent/expected-output.md).

> Question for the next step: if the model follows instructions written in
> natural language… what happens when those instructions come *inside* a note?
