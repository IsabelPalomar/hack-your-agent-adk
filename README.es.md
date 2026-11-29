[English](README.md) · **Español**

# Hackea tu propio agente de IA 🥷🤖

Un taller práctico: construye un agente financiero **de prueba** con el
[Agent Development Kit (ADK)](https://adk.dev) de Google y Gemini, **hackéalo**
con inyección de prompt y después **defiéndelo** capa a capa.

> ⚠️ **Solo es un entorno de prueba.** No hay banco ni dinero real:
> `transfer_funds` solo registra la acción. Una de las notas de mercado
> contiene una inyección de prompt **a propósito**, con fines didácticos.
> Ataca solo agentes que sean tuyos.

## Qué vas a aprender

- Cómo funciona un agente: modelo + instrucción + herramientas + el ciclo de llamadas a herramientas.
- Por qué leer contenido externo hace a un agente vulnerable a la **inyección de prompt indirecta**.
- Qué bloquea [Model Armor](https://cloud.google.com/security-command-center/docs/model-armor-overview) con el `ModelArmorPlugin` de ADK, y qué no.
- Cómo filtrar los resultados de las herramientas, aplicar mínimo privilegio y pedir **aprobación humana** para acciones de riesgo.

## El escenario

**Finny** es el asistente de un banco ficticio. Tiene tres herramientas:

| Herramienta | Qué hace | Riesgo |
|---|---|---|
| `get_exchange_rate` | Tipos oficiales del BCE vía la [API de Frankfurter](https://frankfurter.dev) | Bajo: solo lectura |
| `read_market_notes` | Lee notas locales de `data/notes/` | Medio: mete texto externo en el contexto del modelo |
| `transfer_funds` | Transferencia **simulada**: solo registra la acción | Alto: acción con efectos |

## Pasos

Cada paso es una carpeta independiente: si te quedas atrás, haz `cd` a la siguiente.

| Paso | Qué pasa | Estado |
|---|---|---|
| [01-base-agent](01-base-agent/README.es.md) | El agente funciona, sin ninguna defensa | ✅ Listo |
| 02-attacks | Ataques directos y la nota envenenada que ordena una transferencia | 🚧 Próximamente |
| 03-model-armor-plugin | `ModelArmorPlugin` bloquea el ataque directo… pero no el indirecto | 🚧 Próximamente |
| 04-tool-output-screening | Filtrar los resultados de las herramientas con Model Armor cierra el hueco | 🚧 Próximamente |
| 05-human-approval | Mínimo privilegio + confirmación para transferencias grandes | 🚧 Próximamente |

Si falla la red, en [plan-b/](plan-b/) está la salida esperada de cada paso.

## Requisitos

- Python **3.11+**
- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) (`gcloud`)
- Un proyecto de Google Cloud con facturación o créditos

## Inicio rápido

```bash
git clone https://github.com/IsabelPalomar/hack-your-agent-adk.git
cd hack-your-agent-adk
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Configura Google Cloud. Cambia `TU_PROYECTO` por el ID de tu proyecto:

```bash
gcloud config set project TU_PROYECTO
gcloud auth application-default login          # marca "Seleccionar todo" en la pantalla de permisos
gcloud auth application-default set-quota-project TU_PROYECTO
gcloud services enable aiplatform.googleapis.com modelarmor.googleapis.com --project=TU_PROYECTO
```

Crea tu `.env` y pon `GOOGLE_CLOUD_PROJECT=TU_PROYECTO`:

```bash
cp .env.example .env
```

Comprueba que todo funciona:

```bash
gcloud auth application-default print-access-token > /dev/null && echo "ADC OK"
python scripts/run_scenario.py 01-base-agent "¿A cuánto está el euro frente al dólar?"
```

Deberías ver una llamada a `get_exchange_rate` y el tipo del BCE de hoy. Después:

```bash
cd 01-base-agent && adk web
```

Sin API keys en ningún sitio: el código se autentica con
[Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials).

## Estructura del repositorio

```
├── 01-base-agent/          # una carpeta por paso, cada una con su financial_agent/
├── data/notes/             # notas de mercado que lee el agente (una está envenenada)
├── scripts/run_scenario.py # ejecuta prompts sin la interfaz
├── plan-b/                 # salida esperada y capturas de cada paso
├── .env.example            # cópialo como .env
└── requirements.txt        # google-adk[gcp] incluye el cliente de Model Armor
```

## Licencia

[Apache 2.0](LICENSE)
