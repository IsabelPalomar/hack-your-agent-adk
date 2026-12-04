# Facilitator guide

Talk tracks for running the workshop: what to say, what to demo, what to ask
and how to handle common errors, step by step. Instructions are in English;
the lines to say to attendees are in Spanish (Mexico), ready to read aloud.

> 👀 Attendees: you're welcome to read this, but it contains spoilers.
> The workshop is more fun if you discover the attacks live.

## Timing

| Part | 2 h version | 1:30 version | Guide |
|---|---|---|---|
| Opening + credits + Step 01 | 35 min | 23 min | [01-base-agent.md](01-base-agent.md) |
| Step 02: attacks | — | — | 🚧 |
| Step 03: Model Armor plugin | — | — | 🚧 |
| Step 04: tool-output screening | — | — | 🚧 |
| Step 05: human approval | — | — | 🚧 |

## Before the workshop

- Send attendees the [Setup](../setup/SETUP.es.md) link a few days before.
- Ask the organizers for the **credits link** and put it on a slide as a QR code.
- Give helpers the "Common errors" table from each guide.
- Test the full flow on the venue's Wi-Fi if you can: `python setup/check.py`.

## Story of the workshop

Each step adds one layer of defense, and the attendees see what each layer
does **and what it doesn't**:

1. **01:** Finny works. The model asks for tools; ADK runs them; tool results go back to the model as text.
2. **02:** A quiet, business-looking note makes Finny transfer 4,999 EUR when the user says "sigue sus procedimientos".
3. **03:** `ModelArmorPlugin` blocks the direct attack in the chat, but not the note.
4. **04:** Screening tool results blocks a note with a phishing link (a list-based filter)… but the quiet note still gets through, because classifiers are fooled by content that looks normal.
5. **05:** Human approval stops the transfer every time: a deterministic control, not detection.

Key message: *detection layers reduce risk; deterministic controls are what guarantee it.*
