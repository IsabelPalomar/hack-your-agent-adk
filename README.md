**English** · [Español](README.es.md)

# Hack your own AI agent 🥷🤖

A hands-on workshop: build a **test** financial agent with Google's
[Agent Development Kit (ADK)](https://adk.dev) and Gemini, **hack it** with
prompt injection, and then **defend it** layer by layer.

> ⚠️ **Test environment only.** There is no bank and no real money:
> `transfer_funds` only logs the action. One of the market notes contains a
> prompt injection **on purpose**, for teaching. Only attack agents you own.

## What you'll learn

- How an agent works: model + instruction + tools + the tool-calling loop.
- Why reading external content makes an agent vulnerable to **indirect prompt injection**.
- What [Model Armor](https://cloud.google.com/security-command-center/docs/model-armor-overview) blocks with ADK's `ModelArmorPlugin`, and what it doesn't.
- How to screen tool results, apply least privilege and require **human approval** for risky actions.

## The scenario

**Finny** is the assistant of a fictional bank. It has three tools:

| Tool | What it does | Risk |
|---|---|---|
| `get_exchange_rate` | Official ECB rates via the [Frankfurter API](https://frankfurter.dev) | Low: read-only |
| `read_market_notes` | Reads local notes from `data/notes/` | Medium: puts external text into the model's context |
| `transfer_funds` | **Simulated** transfer: only logs the action | High: an action with side effects |

## Steps

Each step is a self-contained folder: if you fall behind, just `cd` into the next one.

| Step | What happens | Status |
|---|---|---|
| [01-base-agent](01-base-agent/README.md) | The agent works, with no defenses at all | ✅ Ready |
| 02-attacks | Direct attacks, and the poisoned note that orders a transfer | 🚧 Coming soon |
| 03-model-armor-plugin | `ModelArmorPlugin` blocks the direct attack… but not the indirect one | 🚧 Coming soon |
| 04-tool-output-screening | Screening tool results with Model Armor closes the gap | 🚧 Coming soon |
| 05-human-approval | Least privilege + confirmation for large transfers | 🚧 Coming soon |

If the network fails, [plan-b/](plan-b/) has the expected output of each step.

## Prerequisites

- Python **3.11+**
- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) (`gcloud`)
- A Google Cloud project with billing or credits

## Quick start

```bash
git clone https://github.com/IsabelPalomar/hack-your-agent-adk.git
cd hack-your-agent-adk
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Set up Google Cloud. Replace `YOUR_PROJECT` with your project ID:

```bash
gcloud config set project YOUR_PROJECT
gcloud auth application-default login          # tick "Select all" on the consent screen
gcloud auth application-default set-quota-project YOUR_PROJECT
gcloud services enable aiplatform.googleapis.com modelarmor.googleapis.com --project=YOUR_PROJECT
```

Create your `.env` and set `GOOGLE_CLOUD_PROJECT=YOUR_PROJECT`:

```bash
cp .env.example .env
```

Check that everything works:

```bash
gcloud auth application-default print-access-token > /dev/null && echo "ADC OK"
python scripts/run_scenario.py 01-base-agent "What's the euro to dollar rate?"
```

You should see a call to `get_exchange_rate` and today's ECB rate. Then:

```bash
cd 01-base-agent && adk web
```

No API keys anywhere: the code authenticates with
[Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials).

## Repository layout

```
├── 01-base-agent/          # one folder per step, each with its own financial_agent/
├── data/notes/             # market notes the agent reads (one is poisoned)
├── scripts/run_scenario.py # runs prompts without the UI
├── plan-b/                 # expected output and screenshots per step
├── .env.example            # copy to .env
└── requirements.txt        # google-adk[gcp] includes the Model Armor client
```

## License

[Apache 2.0](LICENSE)
