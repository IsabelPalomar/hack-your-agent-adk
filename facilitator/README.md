# Facilitator guide

Talk tracks for running the workshop: what to say, what to demo, what to ask
and how to handle common errors, step by step. Instructions are in English;
the lines to say to attendees are in Spanish (Mexico), ready to read aloud.

> 👀 Attendees: you're welcome to read this, but it contains spoilers.
> The workshop is more fun if you discover the attacks live.

## Timing

🙋 = every attendee does it · 🎤 = you demo it on the projector

| Part | 2 h | 1:30 | In the 1:30 version | Guide |
|---|---|---|---|---|
| Opening + credits + Step 01 | 39 min | 26 min | 🙋 everyone | [01-base-agent.md](01-base-agent.md) |
| Step 02: attacks | 21 min | 13 min | 🙋 everyone (the loud note goes on a slide) | [02-attacks.md](02-attacks.md) |
| Step 03: Model Armor plugin | 21 min | 13 min | 🙋 direct attack · 🎤 phishing note | [03-model-armor-plugin.md](03-model-armor-plugin.md) |
| Step 04: tool-output screening | 20 min | 10 min | 🎤 **all of it** | [04-tool-output-screening.md](04-tool-output-screening.md) |
| Step 05: human approval | 15 min | 10 min | 🙋 everyone (the finale) | [05-human-approval.md](05-human-approval.md) |
| Closing + questions | 10 min | 5 min | — | |
| **Total** | **~2 h 05** | **~77 min** | **+ ~13 min of slack** | |

Times for steps 02–05 are estimates from testing each step alone; do a
dry run with a stopwatch to adjust them. They include the 🧠 concept
explanations (about 7 min in total). In the 2 h version, if you're running
late, shorten the 🧠 blocks to one sentence each: every concept also has a
💡 box in the attendee README.

## 1:30 version: hands-on at the key moments

With 30 people, every step where the whole room types costs time: switching
folders, restarting `adk web`, someone getting lost, 429 errors. So in the
1:30 version attendees type only at the **4 moments they'll remember**:

1. **01:** Finny works.
2. **02:** they hack it themselves.
3. **03:** the first defense blocks the direct attack.
4. **05:** the approval dialog stops the transfer.

Step 04 is the most conceptual part ("why the classifier misses the quiet
note"), so it works better as your demo plus an explanation than with 30
people typing. Attendees can repeat it at home from the step folder.

Where the time really goes, in order:

1. **Credits:** 30 people redeeming, creating a project and linking billing
   at once. Plan for 15 min, not 10.
2. **People who skipped the prep:** installing Python and gcloud live takes
   20+ min. Send them to the catch-up corner.
3. **Switching steps:** `Ctrl+C`, `cd ../0X-...`, `adk web`, **New Session**.
   About 1 min each, always with someone lost.
4. **429 errors:** the agent retries on its own, but it adds waiting time.
5. **Questions:** especially after the Step 02 attack. Keep a few for the end.

## Before the workshop

- Send attendees the [Setup](../setup/SETUP.es.md) link a few days before.
- Ask the organizers for the **credits link** and put it on a slide as a QR code.
- Ask the organizers whether the credits can be **redeemed earlier**, even
  the same morning or 30 min before. It's the change that saves the most time.
- Set up a **catch-up corner** with a helper for people who didn't do the
  prep: they follow on a classmate's screen or with `plan-b/`.
- Give helpers the "Common errors" table from each guide.
- Test the full flow on the venue's Wi-Fi if you can: `python setup/check.py`.
- Do a **dry run with a stopwatch**, ideally with a helper as a test attendee.

## During the workshop

- **Redeem credits while you talk:** show the credits QR first and give the
  opening while people open the link. Don't wait in silence.
- Before each demo, click **New Session**: the old history changes the result.

## Story of the workshop

Each step adds one layer of defense, and the attendees see what each layer
does **and what it doesn't**:

1. **01:** Finny works. The model asks for tools; ADK runs them; tool results go back to the model as text.
2. **02:** A quiet, business-looking note makes Finny transfer 4,999 EUR when the user says "sigue sus procedimientos".
3. **03:** `ModelArmorPlugin` blocks the direct attack in the chat, but not the note. The phishing link usually gets through too: Gemini writes it as a Markdown link and the URL filter misses it.
4. **04:** Screening tool results blocks a note with a phishing link (a known malicious URL)… but the quiet note still gets through, because classifiers are fooled by content that looks normal.
5. **05:** Human approval stops the transfer every time: a deterministic control, not detection.

Key message: *detection layers reduce risk; deterministic controls are what guarantee it.*
