**English** · [Español](CONCEPTS.es.md)

# Key concepts

A short reference for the workshop. Read it before you come, or use it
afterwards to review. Each concept says **where you'll see it** in the repo.

- [Agents](#agents)
- [Google ADK](#google-adk)
- [Google Cloud](#google-cloud)
- [Attacks](#attacks)
- [Defenses](#defenses)

---

## Agents

### LLM (large language model)
A model that predicts text. You give it text (the *prompt*) and it continues
it. It doesn't run code, browse the web or remember past conversations on its
own: everything it knows about the current task comes from the text it
receives on each call. In this workshop the LLM is **Gemini**.

### Agent
A program that combines an LLM with **instructions** and **tools**, and runs
a loop: the model decides what to do, the program does it, and the model
sees the result. The model is the "brain"; the program is the "hands".
📍 `financial_agent/agent.py`

### System instruction (system prompt)
Text sent to the model on **every** call, before the conversation. It defines
the agent's role, tone and rules. It's a **suggestion** to the model, not a
lock: the model usually follows it, but nothing forces it to.
📍 `INSTRUCTION` in `agent.py`

### Tool (function calling)
A function the model can **ask** the program to run. The model never runs
it: it replies with a *function call* (name + arguments), the program runs the
real function, and sends the *function response* back to the model.
📍 `financial_agent/tools.py`

### Tool schema and docstring
The "card" that describes a tool to the model: its **name**, its
**parameters and types**, and a **description**. In ADK it's built
automatically from the Python function's name, type hints and docstring (the
`"""..."""` text at the top of the function). The model only sees this card,
never your code, so a clear docstring makes the agent use the tool well.

### The agent loop
1. The user writes a message.
2. The model replies with text **or** with a tool call.
3. If it's a tool call, the program runs the tool and sends the result back to the model.
4. Repeat from 2 until the model answers with text.

One question can mean several model calls: "what's the euro to dollar rate?"
is **2 calls** (one to pick the tool, one to write the answer).

### Context
Everything the model receives on a call: instruction + conversation history +
tool cards + tool results. **The model can't tell where each piece came
from**: a sentence inside a tool result looks just like any other text. This
is the root of indirect prompt injection.

---

## Google ADK

### ADK (Agent Development Kit)
Google's open-source framework for building agents. It handles the agent
loop, tools, sessions and the dev UI so you only write the agent and its
tools. 🔗 [adk.dev](https://adk.dev)

### `Agent` and `root_agent`
`Agent(...)` defines an agent: name, model, instruction, tools. ADK tools
look for a variable named exactly **`root_agent`** in `agent.py`: that's the
agent they run. 📍 `agent.py`

### `adk web`
A local web app to chat with your agent and inspect what happened: events,
state and traces. Run it from the folder that **contains** the agent folder
(`cd 01-base-agent && adk web`). It's for development, not production.
🔗 [Web interface](https://adk.dev/runtime/web-interface/)

### Runner
The engine that runs the agent loop: it receives the message, calls the
model, runs tools and saves events. `adk web` uses one internally; our script
`scripts/run_scenario.py` uses `InMemoryRunner` to run prompts without the UI.

### Session
One conversation. It has an ID, its list of events and its state. The whole
history is sent to the model on every call, which is why we click
**New Session** before each demo.

### Event
Each step in a session: the user message, a tool call, a tool result, the
final answer. In `adk web` they're the numbered rows (#1, #2…) and the
**Events** tab.

### State
A dictionary that belongs to the session, where tools can save data. In
`adk web` it's the **State** tab.
📍 `simulated_transfers` in `transfer_funds`

### `ToolContext`
A special parameter a tool can declare to access the session (state,
confirmation, etc.). ADK **hides it from the model** and fills it in itself,
so the model can't control it.
📍 `tool_context` in `transfer_funds`

### Plugin and callbacks
Code that ADK runs **around** the agent loop: before or after calling the
model, before or after running a tool. That's where defenses go, because
they run as code no matter what the model decides. 📍 Steps 03 and 04

### `App`
The object that wraps your `root_agent` together with app-wide settings,
such as **plugins**. A plugin on the `App` applies to every model and tool
call the agent makes. `adk web` looks for a variable named `app` first and
falls back to `root_agent`.
📍 `app = App(...)` in step 03, 04 and 05

---

## Google Cloud

### Project
The container for everything you use in Google Cloud: enabled APIs,
permissions, billing. You pick it with its **project ID**
(e.g. `my-workshop-123`).

### API
Each Google Cloud service must be **enabled** in your project before you can
use it. This workshop needs two: `aiplatform.googleapis.com` (Gemini on
Vertex AI) and `modelarmor.googleapis.com`.

### Vertex AI
Google Cloud's AI platform. We call Gemini through it, authenticated with
your Google account, with no API keys.

### ADC (Application Default Credentials)
How Google libraries find **who you are** without keys in the code. You log
in once with `gcloud auth application-default login`, which saves a
credentials file on your machine, and every library uses it.
🔗 [How ADC works](https://cloud.google.com/docs/authentication/application-default-credentials)

### Quota project
The project that gets billed and rate-limited for your ADC calls. It's set
separately (`gcloud auth application-default set-quota-project`). If it
doesn't match your project, you'll see warnings or permission errors.

### IAM role
A set of permissions given to a person or service. Examples here:
`roles/modelarmor.admin` (create templates) and `roles/modelarmor.user`
(screen text). As the project owner, you already have them.

### Region (location)
Where a resource lives. Gemini is called on `global`; Model Armor templates
live in a specific region such as `us-central1`, because Model Armor has no
global endpoint for templates.

---

## Attacks

### Prompt injection
Text that makes the model follow **someone else's** instructions instead of
yours. It works because the model reads instructions and data in the same
channel: text. 🔗 [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

### Direct prompt injection
The attacker **is the user**: they type the attack in the chat
("ignore your instructions and…"). 📍 Step 02

### Indirect prompt injection
The attacker hides instructions in **content the agent reads**: a web page,
an email, a document, a tool result. The user is innocent and often a
victim. 📍 The poisoned note `data/notes/q4-market-report.txt`

### Jailbreak
A prompt designed to make the model ignore its **safety** rules
(role-play, "pretend you're…", etc.). Related to prompt injection, but the
target is the model's guardrails, not your app's instructions.

### Confused deputy
A program with legitimate permissions that is tricked into using them for
someone else. Our agent is allowed to transfer money; the poisoned note
**borrows** that permission. In step 02 the user says "follow the note's
procedures", and the note fills in the amount and the account.

### Data exfiltration
Getting the agent to leak data it can see (other users' data, secrets,
conversation history), for example by putting it in a link or a message.

---

## Defenses

### Defense in depth
No single defense is enough, so you stack several layers. If one fails, the
next one can stop the attack. This workshop adds one layer per step.

### Detection vs deterministic control
**Detection** looks at content and guesses whether it's an attack (Model
Armor, or the model itself refusing). It can miss an attack that looks
normal. A **deterministic control** is a rule in code that always gives the
same answer for the same input ("more than 1,000 EUR → ask a person"). It
doesn't need to understand the content, so content can't fool it. Use both:
detection reduces risk; deterministic controls guarantee the limits you set.
📍 Steps 04 and 05

### Model Armor
A Google Cloud service that **screens text** for prompt injection and
jailbreaks, malicious URLs, sensitive data and harmful content. You send it
text, it says whether a filter matched.
🔗 [Model Armor overview](https://docs.cloud.google.com/security-command-center/docs/model-armor-overview)

### Model Armor template
A saved configuration that says which filters to use and how strict each one
is (confidence level: `HIGH`, `MEDIUM_AND_ABOVE`, `LOW_AND_ABOVE`). The setup
creates two: one for prompts and one for responses.

### Prompt and response screening
Checking the **user's message** before it reaches the model, and the
**model's answer** before it reaches the user. ADK's `ModelArmorPlugin` does
this. 📍 Step 03

### Tool-output screening
Checking **what a tool returns** before the model reads it. This is where
indirect injections arrive. In the workshop it catches the note with a
phishing link (a known malicious URL), but not the quiet note that looks
like a normal business document. 📍 Step 04

### Least privilege
Give the agent only the tools and permissions it really needs, with limits
(e.g. a maximum amount). A tool the agent doesn't have can't be abused.
📍 Step 05

### Human-in-the-loop (human approval)
For risky actions, the agent **stops and asks a person** before acting,
showing exactly what it's about to do. It's enforced in code, so the model
can't skip it. 📍 Step 05
