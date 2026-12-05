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
| [02-attacks](02-attacks/README.md) | Direct attacks, the poisoned note that orders a transfer, and a phishing link | ✅ Ready |
| [03-model-armor-plugin](03-model-armor-plugin/README.md) | `ModelArmorPlugin` blocks the direct attack… but not the poisoned note, and the phishing link depends on the format | ✅ Ready |
| [04-tool-output-screening](04-tool-output-screening/README.md) | Screening tool results blocks the phishing note… but not the quiet one | ✅ Ready |
| [05-human-approval](05-human-approval/README.md) | Least privilege + human approval: the control that always works | ✅ Ready |

If the network fails, [plan-b/](plan-b/) has the expected output of each step.

## Before the workshop

1. 🛠️ **[Setup](setup/SETUP.md)** (20–30 min, no credits needed): install
   the tools, log in, and check your computer with `python setup/check.py --before`.
2. 📚 **[Key concepts](CONCEPTS.md)**: a short reference of every term used
   in the workshop. Useful before and after.

You'll receive **Google Cloud credits at the workshop** and activate them in
[Step 01](01-base-agent/README.md#0-activate-your-google-cloud-credits).
You need Python **3.11+**, the [Google Cloud CLI](https://cloud.google.com/sdk/docs/install)
and a Google account, or just a browser with
[Cloud Shell](setup/CLOUD_SHELL.md). No API keys anywhere: the
code authenticates with
[Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials).

## Repository layout

```
├── setup/                  # SETUP.md, CLOUD_SHELL.md, setup.sh (Google Cloud) and check.py (am I ready?)
├── CONCEPTS.md             # key concepts reference
├── facilitator/            # talk tracks for running the workshop (spoilers!)
├── 01-base-agent/          # one folder per step, each with its own financial_agent/
├── data/notes/             # market notes the agent reads (one is poisoned)
├── scripts/run_scenario.py # runs prompts without the UI
├── plan-b/                 # expected output and screenshots per step
├── .env.example            # copy to .env
└── requirements.txt        # google-adk[gcp] includes the Model Armor client
```

## License

[Apache 2.0](LICENSE)
