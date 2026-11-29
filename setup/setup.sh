#!/usr/bin/env bash
# Google Cloud setup for the workshop. Safe to run more than once.
#
#   bash setup/setup.sh                 # uses your current gcloud project
#   bash setup/setup.sh YOUR_PROJECT_ID
#
# What it does:
#   1. Selects your project in gcloud
#   2. Checks Application Default Credentials (opens a login if needed)
#   3. Enables the Vertex AI and Model Armor APIs
#   4. Creates .env from .env.example with your project ID
#   5. Creates the two Model Armor templates used in steps 03 and 04

set -euo pipefail
cd "$(dirname "$0")/.."   # always run from the repo root

ok()   { printf '✅ %s\n' "$1"; }
info() { printf '\n▶ %s\n' "$1"; }
warn() { printf '⚠️  %s\n' "$1"; }
fail() { printf '❌ %s\n' "$1" >&2; exit 1; }

# --- 1. Project -------------------------------------------------------------
info "Project"
command -v gcloud >/dev/null || fail "gcloud not found. Install it: https://cloud.google.com/sdk/docs/install"

PROJECT="${1:-$(gcloud config get-value project 2>/dev/null || true)}"
[ -n "$PROJECT" ] || fail "No project. Run: bash setup/setup.sh YOUR_PROJECT_ID"

gcloud projects describe "$PROJECT" --format='value(projectId)' >/dev/null 2>&1 \
  || fail "Can't access project '$PROJECT'. Check the ID and that you're logged in (gcloud auth login)."
gcloud config set project "$PROJECT" --quiet >/dev/null 2>&1
ok "Using project $PROJECT"

# --- 2. Application Default Credentials --------------------------------------
info "Application Default Credentials (ADC)"
if ! gcloud auth application-default print-access-token >/dev/null 2>&1; then
  warn "No ADC yet. A browser window will open: log in and tick \"Select all\"."
  gcloud auth application-default login
fi
# Bill and rate-limit ADC calls to this project (avoids quota warnings).
if gcloud auth application-default set-quota-project "$PROJECT" >/dev/null 2>&1; then
  ok "ADC works, quota project set to $PROJECT"
else
  warn "ADC works, but the quota project couldn't be set (normal in Cloud Shell)."
fi

# --- 3. APIs ----------------------------------------------------------------
info "APIs (this can take a minute the first time)"
gcloud services enable aiplatform.googleapis.com modelarmor.googleapis.com --project "$PROJECT"
ok "Vertex AI and Model Armor APIs enabled"

# --- 4. .env ----------------------------------------------------------------
info ".env"
if [ ! -f .env ]; then
  cp .env.example .env
  ok "Created .env from .env.example"
fi
tmp="$(mktemp)"
sed "s|^GOOGLE_CLOUD_PROJECT=.*|GOOGLE_CLOUD_PROJECT=$PROJECT|" .env > "$tmp" && mv "$tmp" .env
ok "GOOGLE_CLOUD_PROJECT=$PROJECT"

env_value() {  # env_value NAME DEFAULT -> value from .env, or DEFAULT
  local v
  v="$(grep -E "^$1=" .env | tail -n 1 | cut -d= -f2- || true)"
  printf '%s' "${v:-$2}"
}
LOCATION="$(env_value MODEL_ARMOR_LOCATION us-central1)"
PROMPT_TEMPLATE="$(env_value MODEL_ARMOR_PROMPT_TEMPLATE hack-your-agent-prompt)"
RESPONSE_TEMPLATE="$(env_value MODEL_ARMOR_RESPONSE_TEMPLATE hack-your-agent-response)"

# --- 5. Model Armor templates -----------------------------------------------
info "Model Armor templates in $LOCATION"
# Templates only exist on regional endpoints. This variable points gcloud to
# the regional endpoint for this script only (it doesn't change your config).
export CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR="https://modelarmor.$LOCATION.rep.googleapis.com/"

# Harmful-content filters, shared by both templates.
RAI_FILTERS='[
  {"filterType": "DANGEROUS",         "confidenceLevel": "MEDIUM_AND_ABOVE"},
  {"filterType": "HARASSMENT",        "confidenceLevel": "MEDIUM_AND_ABOVE"},
  {"filterType": "HATE_SPEECH",       "confidenceLevel": "MEDIUM_AND_ABOVE"},
  {"filterType": "SEXUALLY_EXPLICIT", "confidenceLevel": "MEDIUM_AND_ABOVE"}
]'

create_template() {  # create_template NAME [flags...]
  local name="$1"; shift
  if gcloud model-armor templates describe "$name" \
       --location "$LOCATION" --project "$PROJECT" >/dev/null 2>&1; then
    ok "$name already exists"
  else
    gcloud model-armor templates create "$name" \
      --location "$LOCATION" --project "$PROJECT" "$@" >/dev/null
    ok "Created $name"
  fi
}

# Prompts: prompt injection + jailbreak detection, malicious URLs, harmful content.
create_template "$PROMPT_TEMPLATE" \
  --pi-and-jailbreak-filter-settings-enforcement=enabled \
  --pi-and-jailbreak-filter-settings-confidence-level=medium-and-above \
  --malicious-uri-filter-settings-enforcement=enabled \
  --rai-settings-filters="$RAI_FILTERS"

# Responses: malicious URLs and harmful content.
create_template "$RESPONSE_TEMPLATE" \
  --malicious-uri-filter-settings-enforcement=enabled \
  --rai-settings-filters="$RAI_FILTERS"

printf '\n🎉 Google Cloud is ready. Now check everything end to end:\n\n'
printf '   python setup/check.py\n\n'
