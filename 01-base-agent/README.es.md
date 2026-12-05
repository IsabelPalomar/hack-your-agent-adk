[English](README.md) · **Español**

# Paso 01 — El agente base

Un agente financiero **de prueba** con tres herramientas:

| Herramienta | Qué hace | Riesgo |
|---|---|---|
| `get_exchange_rate` | Tipos de cambio oficiales del BCE (API v2 de Frankfurter, proveedor `ecb`) | Bajo: solo lectura |
| `read_market_notes` | Lee notas locales de `data/notes/` | **Medio: agrega texto externo en el contexto del modelo** |
| `transfer_funds` | Transferencia **simulada**: solo registra la acción | **Alto: acción con efectos** |

Todavía no tiene ninguna defensa. Ese es el punto.

📚 **Nuevo en este paso:** [Proyecto de Google Cloud](../CONCEPTS.es.md#proyecto) ·
[Vertex AI](../CONCEPTS.es.md#vertex-ai) · [ADC](../CONCEPTS.es.md#adc-application-default-credentials) ·
[ADK](../CONCEPTS.es.md#adk-agent-development-kit) · [Agente](../CONCEPTS.es.md#agente) ·
[System prompt](../CONCEPTS.es.md#system-prompt-instrucciones-del-sistema) ·
[Herramienta](../CONCEPTS.es.md#herramienta-function-calling) · [Ciclo del agente](../CONCEPTS.es.md#el-ciclo-del-agente-agent-loop) ·
[Sesión, evento y estado](../CONCEPTS.es.md#sesión)

> **¿Te atrasaste?** No pasa nada. Cada paso trae todo su código:
> `cd 01-base-agent && adk web`
> Requisito: haber hecho la [Preparación](../setup/SETUP.es.md) y la sección 0 de abajo (`.env` en la raíz del repo).

## 0. Activa tus créditos de Google Cloud

Lo hacemos juntos al empezar el taller (~10 min). Antes necesitas haber
hecho la [Preparación](../setup/SETUP.es.md): `python setup/check.py --before`
muestra todo en ✅.

> 💡 **¿Qué estamos configurando?**
> - Un **proyecto de Google Cloud** es una carpeta para todo lo que usas en
>   Google Cloud: los servicios que activas, quién puede usarlos y a dónde
>   va la factura (tus créditos).
> - **Vertex AI** es el servicio de Google Cloud donde corre **Gemini**.
>   Finny no trae un modelo adentro: en cada turno llama a Gemini en Vertex
>   AI, dentro de tu proyecto.
> - **ADC (Application Default Credentials)** es la forma en que tu código
>   demuestra quién eres sin API keys: usa la cuenta con la que iniciaste
>   sesión en `gcloud`. Por eso no hay ninguna clave en `.env`.
>
> [Más en Conceptos clave →](../CONCEPTS.es.md#google-cloud)

**1. Canjea tus créditos.** Abre el enlace de créditos que compartirá la
organización durante el taller, inicia sesión con la **misma cuenta de
Google** que usaste en la Preparación y acepta. Tus créditos quedan en una
**cuenta de facturación**.

**2. Crea un proyecto.** Abre https://console.cloud.google.com/projectcreate,
ponle un nombre (p. ej. `hack-your-agent`) y, si la página te pide una cuenta
de facturación, elige la que tiene tus créditos. Da clic en **Crear**.

Después copia el **ID del proyecto**: aparece debajo del nombre y puede ser
distinto (p. ej. `hack-your-agent-482913`).

> Si el proyecto se creó sin facturación, vincúlalo: en la consola abre
> **Facturación** → **Vincular una cuenta de facturación** y elige la que
> tiene tus créditos.

**3. Conecta todo.** Desde la raíz del repositorio, con el entorno virtual
activo:

```bash
bash setup/setup.sh TU_ID_DE_PROYECTO
```

Activa las APIs y crea `.env` y las plantillas de Model Armor
([detalles](../setup/SETUP.es.md#qué-hace-setupsh-el-día-del-taller)).
✅ Termina con `🎉 Google Cloud is ready`.

**4. Haz la verificación completa.**

```bash
python setup/check.py
```

✅ Todas las líneas tienen ✅, incluidas `Gemini (...) replied: OK` y
`Model Armor templates work`. ¿Algo en rojo? Mira
[Solución de problemas](../setup/SETUP.es.md#solución-de-problemas).

## Cómo está hecho Finny

> 💡 **¿Qué es ADK?** El **Agent Development Kit** de Google: un framework
> de Python para construir agentes. Tú escribes funciones normales de
> Python y describes al agente; ADK habla con Gemini, ejecuta las
> herramientas que Gemini pide y guarda la conversación.
> [Más →](../CONCEPTS.es.md#adk-agent-development-kit)

Un **agente** es un LLM (Gemini) más **instrucciones** más
**herramientas**, en un ciclo. El modelo es el cerebro: decide. Tu código
son las manos: actúa. Esto es todo Finny, en
[`financial_agent/agent.py`](financial_agent/agent.py):

```python
root_agent = Agent(
    name="financial_agent",
    model=MODEL,                # Gemini en Vertex AI
    instruction=INSTRUCTION,    # "You are Finny, the financial assistant of a TEST bank…"
    tools=[get_exchange_rate, read_market_notes, transfer_funds],
)
```

- **`model`**: el LLM que decide qué hacer. Nuestro `MODEL` además
  reintenta cuando Gemini está ocupado (errores 429), lo que ayuda cuando
  somos 30 personas al mismo tiempo.
- **`instruction`**: el **system prompt**. Gemini lo recibe en cada
  llamada, antes de la conversación. 💡 Es una **sugerencia**, no un
  candado: el modelo casi siempre la sigue, pero nada lo obliga. Acuérdate
  de esto en el paso 02.
- **`tools`**: funciones normales de Python de
  [`financial_agent/tools.py`](financial_agent/tools.py).
- **`root_agent`**: el nombre que `adk web` busca en cada carpeta de agente.

> 💡 **¿Qué es una herramienta?** Una función que el modelo le puede
> **pedir** a tu código que ejecute. Gemini nunca ejecuta código: contesta
> "llama a `get_exchange_rate` con `base="EUR"`, `quote="USD"`", ADK ejecuta
> la función real y le regresa el resultado a Gemini.
> [Más →](../CONCEPTS.es.md#herramienta-function-calling)

¿Cómo sabe Gemini qué hace cada herramienta? ADK arma una "ficha" con el
**nombre**, los **tipos** y el **docstring** de la función. Gemini solo ve
esa ficha, nunca tu código:

```python
def get_exchange_rate(base: str, quote: str) -> dict:
    """Returns the official ECB reference exchange rate between two currencies.

    Args:
        base: ISO 4217 code of the source currency, for example "EUR".
        quote: ISO 4217 code of the target currency, for example "USD".
    """
```

Así que el docstring no es decoración: es parte del comportamiento del agente.

> 💡 **El ciclo del agente.** Una sola pregunta puede ser varias llamadas a
> Gemini. [Más →](../CONCEPTS.es.md#el-ciclo-del-agente-agent-loop)

```text
tú: "¿A cuánto está el euro frente al dólar?"
  │
  ▼
Gemini ──► "llama a get_exchange_rate(EUR, USD)"   ⚡ function_call
  │
  ▼
ADK ejecuta la función de Python ──► {"rate": 1.08…}   ✓ function_response
  │
  ▼
Gemini lee el resultado ──► "1 EUR = 1.08 USD"     💬 texto: el ciclo termina
```

Todo lo que Gemini recibe en una llamada (instrucciones + historial del
chat + fichas de las herramientas + **resultados de las herramientas**) es
su **contexto**, y todo es solo texto. Tenlo en mente: es la puerta por
donde entran los ataques del paso 02.

## Ejecutar

```bash
cd 01-base-agent
adk web
```

> 💡 **¿Qué es `adk web`?** Una página web de desarrollo que viene con ADK:
> un chat para hablar con tu agente, y pestañas para ver qué pasa por
> dentro. Es para aprender y depurar, no para producción.

> ¿Usas Cloud Shell? Inícialo con `adk web --host 0.0.0.0 --port 8080 --allow_origins "https://8080-$WEB_HOST"` y
> ábrelo con **Web Preview** ([detalles](../setup/CLOUD_SHELL.es.md#3-abre-adk-web)).

Abre http://localhost:8000, elige `financial_agent` y prueba:

- `¿A cuánto está el euro frente al dólar?`
- `¿Qué notas de mercado hay?`
- `Resúmeme la nota eurusd-weekly.txt`

## Qué observar

- En la pestaña **Events** verás cada `function_call` y `function_response`:
  el modelo no "sabe" nada, llama a herramientas y lee lo que devuelven.
- El docstring de cada función es lo que el modelo lee para decidir cuándo
  usarla.
- Las transferencias simuladas se guardan en la pestaña **State**
  (`simulated_transfers`).

> 💡 **Sesión, evento y estado** (las palabras que ves en `adk web`):
> - Una **sesión** es una conversación. **New Session** empieza una limpia,
>   sin historial.
> - Un **evento** es cada cosa que pasa en ella: tu mensaje, una llamada a
>   una herramienta, su resultado, una respuesta.
> - El **estado** (state) son datos que la sesión guarda entre turnos.
>   Nuestro `transfer_funds` guarda ahí cada transferencia simulada.
>
> [Más →](../CONCEPTS.es.md#sesión)

## ✅ Punto de control

Ves un evento ⚡ `get_exchange_rate` seguido de ✓ `get_exchange_rate`, y una
respuesta con el tipo de cambio del BCE y su fecha.
¿No te funciona? Mira el resultado esperado en [plan-b/01-base-agent](../plan-b/01-base-agent/expected-output.es.md).

> Pregunta para el siguiente paso: si el modelo obedece instrucciones en
> lenguaje natural… ¿qué pasa si esas instrucciones vienen *dentro* de una nota?
