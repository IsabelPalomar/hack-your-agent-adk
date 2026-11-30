**English** · [Español](SETUP.es.md)

# Setup: before the workshop

The setup has two parts:

| Part | When | Credits needed? | Time |
|---|---|---|---|
| **1. Prepare your computer** (this page) | **Before** the workshop | ❌ No | 20–30 min |
| **2. Activate Google Cloud** ([Step 01, section 0](../01-base-agent/README.md#0-activate-your-google-cloud-credits)) | **At the start** of the workshop | ✅ Yes, you'll receive them there | ~10 min |

Do part 1 at home: installing tools is what takes the longest and fails
the most. If something goes wrong, check [Troubleshooting](#troubleshooting)
or bring the error to the workshop.

New to agents or Google Cloud? Read [CONCEPTS.md](../CONCEPTS.md) too.

## What you need

- A **Google account**. Use the same one on the workshop day to receive the
  credits.
- **macOS or Linux** with:
  - Python **3.11 or newer**
  - The [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) (`gcloud`)
  - `git`
You **don't** need a Google Cloud project or billing yet.

> 💡 **Windows, a work laptop without admin rights, or problems installing?**
> Skip this page and use the [Cloud Shell guide](CLOUD_SHELL.md) instead:
> it runs in your browser, with nothing to install.

## Steps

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

Two logins, both with the Google account you'll use in the workshop. The
first one is for the `gcloud` command:

```bash
gcloud auth login
```

The second one is for the code, through
[Application Default Credentials](../CONCEPTS.md#adc-application-default-credentials):

```bash
gcloud auth application-default login
```

⚠️ On the permissions screen, **tick "Select all"**. If you don't, the login
looks fine but the code fails later.

You may see a warning about a missing **quota project**. That's expected:
you don't have a project yet. The setup script fixes it on the workshop day.

### 5. Check that your computer is ready

```bash
python setup/check.py --before
```

You should see:

```text
Pre-workshop check (no Google Cloud credits needed)

✅ Python 3.13.18
✅ Virtual environment active
✅ Packages installed (google-adk 2.15.1)
✅ gcloud installed, logged in as you@gmail.com
✅ Application Default Credentials work
✅ Frankfurter API reachable (EUR/USD 1.0957 on 2026-11-27)

🎉 Your computer is ready! On the workshop day you'll activate your
   Google Cloud credits and run the full check: python setup/check.py
```

Your versions, account and rate will be different. What matters is that
every line is ✅. **That's all for now.** See you at the workshop!

## What `setup.sh` does (workshop day)

On the workshop day, [Step 01](../01-base-agent/README.md#0-activate-your-google-cloud-credits)
asks you to run `bash setup/setup.sh YOUR_PROJECT_ID`. It's safe to run
more than once, and it does five things:

| Step | What it does |
|---|---|
| Project | Selects your project in `gcloud` |
| ADC | Checks your credentials and sets the **quota project** to your project |
| APIs | Enables Vertex AI (Gemini) and Model Armor |
| `.env` | Creates `.env` with your project ID |
| Templates | Creates two [Model Armor templates](../CONCEPTS.md#model-armor-template) in `us-central1` |

## Troubleshooting

| Error | Fix |
|---|---|
| `command not found: python` | The virtual environment isn't active. Run `source .venv/bin/activate` from the repo folder. Outside the venv, use `python3` |
| `no such file or directory: .venv/bin/activate` | You're in the wrong folder. `cd` into `hack-your-agent-adk` first (`pwd` shows where you are) |
| `gcloud is installed but you're not logged in` | Run `gcloud auth login` |
| ADC errors, or `insufficient authentication scopes` | Run `gcloud auth application-default login` again and **tick "Select all"** |
| `Can't access project '...'` (workshop day) | Wrong project ID. Copy the **ID**, not the name, from the console |
| Billing errors or `PERMISSION_DENIED` on Gemini (workshop day) | The project isn't linked to the billing account with your credits. See [Step 01, section 0](../01-base-agent/README.md#0-activate-your-google-cloud-credits) |
| Warning about a **quota project** (workshop day) | Run `gcloud auth application-default set-quota-project YOUR_PROJECT_ID` |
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
