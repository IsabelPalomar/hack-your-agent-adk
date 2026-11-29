**English** · [Español](SETUP.es.md)

# Setup: before the workshop

Do this **before** the workshop (about 20–30 minutes). At the end, one
command tells you if you're ready. If something fails, check
[Troubleshooting](#troubleshooting) or bring the error to the workshop.

New to agents or Google Cloud? Read [CONCEPTS.md](../CONCEPTS.md) too.

## What you need

- A Google account and a **Google Cloud project** with billing or workshop
  credits. You'll need its **project ID** (e.g. `my-workshop-123`), shown on the
  [Google Cloud console](https://console.cloud.google.com) home page.
- **macOS or Linux** with:
  - Python **3.11 or newer**
  - The [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) (`gcloud`)
  - `git`
- **Windows**, a work laptop without admin rights, or problems installing?
  Use [Cloud Shell](#option-b-cloud-shell) instead: it has everything
  preinstalled.

## Option A: your laptop

### 1. Check your tools

```bash
python3 --version
```

```bash
gcloud --version
```

```bash
git --version
```

✅ Python shows 3.11 or higher, and the other two print a version.

### 2. Get the code

```bash
git clone https://github.com/IsabelPalomar/hack-your-agent-adk.git
```

```bash
cd hack-your-agent-adk
```

### 3. Create a virtual environment and install the packages

A virtual environment (`.venv`) keeps this project's packages separate from
the rest of your computer.

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

✅ Your terminal prompt starts with `(.venv)`. You need to run
`source .venv/bin/activate` again every time you open a new terminal.

### 4. Log in to Google Cloud

```bash
gcloud auth login
```

A browser window opens: log in with the account that owns your project.

### 5. Run the setup script

Replace `YOUR_PROJECT_ID` with your project ID:

```bash
bash setup/setup.sh YOUR_PROJECT_ID
```

It does five things, and it's safe to run again:

| Step | What it does |
|---|---|
| Project | Selects your project in `gcloud` |
| ADC | Checks [Application Default Credentials](../CONCEPTS.md#adc-application-default-credentials). If you don't have them, a browser opens: log in and **tick "Select all"** on the permissions screen |
| APIs | Enables Vertex AI (Gemini) and Model Armor |
| `.env` | Creates `.env` with your project ID |
| Templates | Creates two [Model Armor templates](../CONCEPTS.md#model-armor-template) in `us-central1` |

✅ It ends with `🎉 Google Cloud is ready`.

### 6. Check that you're ready

```bash
python setup/check.py
```

You should see:

```text
✅ Python 3.13.18
✅ Virtual environment active
✅ Packages installed (google-adk 2.15.1)
✅ .env found, project my-workshop-123
✅ Application Default Credentials work
✅ Gemini (gemini-3.5-flash) replied: OK
✅ Model Armor templates work in us-central1 (test injection detected)
✅ Frankfurter API reachable (EUR/USD 1.0957 on 2026-11-27)

🎉 You're ready for the workshop!
```

Your versions, project and rate will be different. What matters is that every line is ✅.

### 7. (Optional) Meet Finny

```bash
cd 01-base-agent && adk web
```

Open http://127.0.0.1:8000, choose `financial_agent`, and ask
`What's the euro to dollar rate?`. Stop it with `Ctrl+C`.

## Option B: Cloud Shell

> 🚧 Being tested. These instructions will be confirmed before the workshop.

[Cloud Shell](https://shell.cloud.google.com) is a terminal in your browser,
with `gcloud`, Python and `git` already installed. You don't need to install
anything on your computer.

1. Open https://shell.cloud.google.com and select your project.
2. Follow **Option A** from [step 2](#2-get-the-code). Skip step 4: you're
   already logged in.
3. To open `adk web`, start it on all interfaces:

   ```bash
   cd 01-base-agent && adk web --host 0.0.0.0 --port 8080
   ```

   Then click **Web Preview** (top right) → **Preview on port 8080**.

Good to know: Cloud Shell disconnects after about 40 minutes without
activity. Your files stay, but you need to `cd hack-your-agent-adk`,
`source .venv/bin/activate` and start `adk web` again.

## Troubleshooting

| Error | Fix |
|---|---|
| `command not found: python` | The virtual environment isn't active. Run `source .venv/bin/activate` from the repo folder. Outside the venv, use `python3` |
| `no such file or directory: .venv/bin/activate` | You're in the wrong folder. `cd` into `hack-your-agent-adk` first (`pwd` shows where you are) |
| `Can't access project '...'` | Wrong project ID, or you skipped `gcloud auth login` |
| ADC errors, or `insufficient authentication scopes` | Run `gcloud auth application-default login` again and **tick "Select all"** |
| Warning about a **quota project** | Run `gcloud auth application-default set-quota-project YOUR_PROJECT_ID` |
| `PERMISSION_DENIED` on Gemini or Model Armor | The APIs aren't enabled, or billing isn't active. Run `bash setup/setup.sh YOUR_PROJECT_ID` again, and check billing in the console |
| `429 RESOURCE_EXHAUSTED` | Too many requests at once. The agent retries on its own; wait a few seconds and try again |
| `Model Armor check failed` | Run `bash setup/setup.sh YOUR_PROJECT_ID` again: it creates any missing template |

## After the workshop: clean up

The templates don't do anything on their own. To delete them:

```bash
export CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR=https://modelarmor.us-central1.rep.googleapis.com/
```

```bash
gcloud model-armor templates delete hack-your-agent-prompt --location us-central1 --quiet
```

```bash
gcloud model-armor templates delete hack-your-agent-response --location us-central1 --quiet
```

If you created a project only for the workshop, you can
[shut down the whole project](https://cloud.google.com/resource-manager/docs/creating-managing-projects#shutting_down_projects) instead.
