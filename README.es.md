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

## Antes del taller

1. 🛠️ **[Preparación](setup/SETUP.es.md)** (20–30 min): instala las
   herramientas, ejecuta un script y comprueba que estás lista/o con
   `python setup/check.py`.
2. 📚 **[Conceptos clave](CONCEPTS.es.md)**: una referencia breve de todos
   los términos del taller. Útil antes y después.

Necesitas Python **3.11+**, la [CLI de Google Cloud](https://cloud.google.com/sdk/docs/install)
y un proyecto de Google Cloud con facturación o créditos, o solo un navegador
con [Cloud Shell](setup/SETUP.es.md#opción-b-cloud-shell). Sin API keys en
ningún sitio: el código se autentica con
[Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials).

## Estructura del repositorio

```
├── setup/                  # SETUP.md, setup.sh (Google Cloud) y check.py (¿estoy lista/o?)
├── CONCEPTS.md             # referencia de conceptos clave
├── 01-base-agent/          # una carpeta por paso, cada una con su financial_agent/
├── data/notes/             # notas de mercado que lee el agente (una está envenenada)
├── scripts/run_scenario.py # ejecuta prompts sin la interfaz
├── plan-b/                 # salida esperada y capturas de cada paso
├── .env.example            # cópialo como .env
└── requirements.txt        # google-adk[gcp] incluye el cliente de Model Armor
```

## Licencia

[Apache 2.0](LICENSE)
