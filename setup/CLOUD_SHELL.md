**English** · [Español](CLOUD_SHELL.es.md)

# Setup with Cloud Shell (no installs)

> ✅ Tested in Cloud Shell on 4 Dec 2026 (Python 3.12, ADK 2.15.1): clone,
> install, `check.py --before` and a chat with Finny through Web Preview.

Use this guide **only if you can't install the tools on your computer**:
Windows, a work laptop without admin rights, or installation problems.
Everyone else: follow the normal [Setup](SETUP.md).

[Cloud Shell](https://shell.cloud.google.com) is a terminal in your browser,
with `gcloud`, Python and `git` already installed. It's free and you can use
it before you have credits.

## Before the workshop (no credits needed)

### 1. Open Cloud Shell

Open https://shell.cloud.google.com with the **same Google account** you'll
use in the workshop. The first time, it may take a minute to start.

### 2. Get the code

```bash
git clone https://github.com/IsabelPalomar/hack-your-agent-adk.git
```

```bash
cd hack-your-agent-adk
```

### 3. Create a virtual environment and install the packages

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

✅ Your prompt starts with `(.venv)`.

You don't need to log in: Cloud Shell already knows who you are. If it
shows an **Authorize Cloud Shell** window, click **Authorize**.

### 4. Check that everything is ready

```bash
python setup/check.py --before
```

✅ Every line is ✅. If `Application Default Credentials` fails, run this
and **tick "Select all"**:

```bash
gcloud auth application-default login
```

**That's all for now.** See you at the workshop!

## On the workshop day

### 1. Go back to the repo

Cloud Shell may have restarted since last time. Your files are still there:

```bash
cd ~/hack-your-agent-adk
```

```bash
source .venv/bin/activate
```

### 2. Activate your credits

Follow [Step 01, section 0](../01-base-agent/README.md#0-activate-your-google-cloud-credits)
like everyone else: redeem the credits, create the project, run
`setup.sh` and the full check.

### 3. Open `adk web`

Cloud Shell has no `localhost` in your browser, so `adk web` needs three
extra options:

```bash
cd 01-base-agent && adk web --host 0.0.0.0 --port 8080 --allow_origins "https://8080-$WEB_HOST"
```

- `--host 0.0.0.0 --port 8080`: listen where **Web Preview** can reach it.
- `--allow_origins "https://8080-$WEB_HOST"`: for security, `adk web` only
  accepts the browser from `localhost`. Web Preview opens it from a
  `https://8080-cs-….cloudshell.dev` address, so we tell ADK to trust that
  one. Cloud Shell keeps your address in the `$WEB_HOST` variable.

Then click **Web Preview** (the icon at the top right of Cloud Shell) →
**Preview on port 8080**. The agent's interface opens in a new tab.

| What you see | What to do |
|---|---|
| A **black page**, and `403 Forbidden` lines in the terminal | You forgot `--allow_origins`. `Ctrl+C` and start it again with the full command |
| `No API key was provided` in the chat | `.env` is missing or still has `your-project-id`: repeat [Activate your credits](#2-activate-your-credits) and restart `adk web` |

## Good to know

- Cloud Shell disconnects after about **40 minutes without activity**. Your
  files stay. To continue, repeat [Go back to the repo](#1-go-back-to-the-repo)
  and start `adk web` again.
- You have **50 hours of Cloud Shell per week**, more than enough for the
  workshop.
- To stop `adk web`, press `Ctrl+C` in the terminal.
