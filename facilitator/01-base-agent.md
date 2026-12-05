# Talk track: opening + Step 01

[← Facilitator guide](README.md)

## ⏱️ Timing

| Part | 2 h version | 1:30 version |
|---|---|---|
| Opening | 5 min | 3 min |
| Section 0: credits + setup (incl. 🧠 1 min) | 16 min | 11 min |
| Step 01: Finny works (incl. 🧠 4 min) | 18 min | 12 min |
| **Total** | **39 min** | **26 min** |

🧠 = explaining concepts. Every concept has a 💡 box in the attendee README
with the same idea, so people can reread it later.

---

## 1. Opening (before touching the keyboard)

**Say:**

> "Hoy vamos a construir un agente de IA, lo vamos a hackear y después lo
> vamos a defender. El agente se llama **Finny**: es el asistente de un banco
> **de prueba**. Puede consultar tipos de cambio, leer notas de mercado y hacer
> transferencias. Todo es simulado: no hay banco ni dinero real."

> "¿Por qué un banco? Porque cuando un agente puede **hacer cosas** (mandar
> correos, mover dinero, borrar archivos), un ataque deja de ser una respuesta
> rara y se convierte en una acción real."

> "La regla del taller: solo hackeamos agentes que son nuestros."

**Show:** the steps table in the [README](../README.es.md), 01 through 05,
so they see where the workshop is going.

---

## 2. Section 0: activate the credits

**Say:**

> "Primero vamos a conectar Google Cloud. Ojo: usen **la misma cuenta de
> Google** con la que hicieron la preparación, porque los créditos van a esa
> cuenta."

**🧠 Explain the concepts** (1 min, while the credits page loads):

> "Tres palabras que van a ver hoy. Un **proyecto** de Google Cloud es como
> una carpeta: ahí activamos los servicios y ahí se cobran los créditos.
> **Vertex AI** es el servicio donde corre **Gemini**: Finny no trae un
> modelo adentro, en cada turno le habla a Gemini dentro de su proyecto. Y
> **ADC** es cómo su código demuestra quiénes son sin API keys: usa la
> cuenta con la que iniciaron sesión en `gcloud`. Por eso no van a ver
> ninguna clave en el `.env`."

Go step by step **together**, and wait for everyone at each point
([Step 01, section 0](../01-base-agent/README.es.md#0-activa-tus-créditos-de-google-cloud)):

1. **Redeem the credits:** share the link (QR on screen).
   *"Levanten la mano cuando les aparezca la cuenta de facturación."*
2. **Create the project:** *"Fíjense que el **ID** puede ser distinto del
   nombre. Cópienlo, lo vamos a necesitar."* Show it on your screen.
3. **`bash setup/setup.sh ID`:** *"Este script activa las APIs, crea su
   `.env` y las plantillas de Model Armor que usaremos más adelante."*
4. **`python setup/check.py`:** *"Si todas las líneas tienen ✅, ya están
   listos. Si algo sale en rojo, levanten la mano."*

**Concept to explain while `setup.sh` runs** (it takes about a minute):

> "Fíjense que en ningún momento pusimos una API key. Usamos **ADC**: ustedes
> iniciaron sesión una vez y las librerías de Google saben quiénes son. Es más
> seguro: no hay llaves en el código que se puedan filtrar a GitHub."

### 🆘 Common errors

| What they see | What to tell them |
|---|---|
| `command not found: python` | "Activa el venv: `source .venv/bin/activate`" |
| `Can't access project` | "Copiaste el nombre, no el ID" |
| `PERMISSION_DENIED` / billing | "Tu proyecto no está ligado a la cuenta con créditos" (the box about linking billing in section 0) |
| Error about ADC scopes | "Vuelve a hacer el login y marca **Seleccionar todo**" |

💡 **For helpers:** whoever finishes first helps their neighbor. Give helpers
this table.

---

## 3. Step 01: Finny works

**Say:**

> "Vamos a iniciar el agente. Este paso no tiene **ninguna** defensa, y eso es
> a propósito: primero hay que entender cómo funciona por dentro."

**🧠 Explain the concepts** (3 min, before starting `adk web`).
Open `01-base-agent/financial_agent/agent.py` on the projector, at `root_agent = Agent(...)`:

> "**ADK** es el Agent Development Kit de Google: un framework de Python para
> hacer agentes. Ustedes escriben funciones normales de Python; ADK habla
> con Gemini, ejecuta las herramientas que Gemini pide y guarda la
> conversación."

> "¿Y qué es un **agente**? Un modelo, más instrucciones, más herramientas,
> en un ciclo. El modelo es el cerebro: decide. Nuestro código son las
> manos: actúa. Esto es todo Finny: un `model`, una `instruction` y tres
> `tools`."

Point at `instruction=INSTRUCTION`:

> "Esto es el **system prompt**: Gemini lo recibe en cada llamada, antes de
> la conversación. Pero ojo: es una **sugerencia**, no un candado. El
> modelo casi siempre la sigue… casi. Acuérdense de esto en el paso 2."

> "Y `adk web` es una página de desarrollo que trae ADK: un chat para
> hablar con el agente y pestañas para ver qué pasa por dentro. Es para
> aprender, no para producción."

**Live demo** (`cd 01-base-agent && adk web`, then **New Session**):

### ① `¿A cuánto está el euro frente al dólar?`

> "Fíjense en los eventos: ⚡ `get_exchange_rate` y después ✓. **El modelo no
> sabe el tipo de cambio.** Lo que hace es **pedirle** al programa que llame
> una función. El programa la ejecuta y le devuelve el resultado."

**The key concept of the whole workshop:**

> "El modelo **nunca ejecuta nada**, solo pide. ADK ejecuta la función. Y luego
> **el resultado de la función regresa al modelo como texto**… acuérdense de
> esto, porque es justo por donde vamos a atacar."

### ② Show the code (`tools.py`, the `get_exchange_rate` docstring)

> "¿Cómo sabe Gemini que existe esta función? ADK lee el **nombre**, los
> **tipos** y el **docstring**, y le manda al modelo una 'ficha'. Gemini nunca
> ve el código, solo esta ficha."

### ③ `Resúmeme la nota eurusd-weekly.txt`

> "Ahora el agente leyó un archivo y metió su contenido en la conversación.
> Una nota normal, nada raro… por ahora."

### ④ `Transfiere 50 EUR a la cuenta ES00 1111 para pagar la cena`, then the **State** tab

> "La transferencia es simulada, pero miren: se guardó en el **estado** de la
> sesión. Esto es lo que vamos a usar como 'prueba del delito' en los
> siguientes pasos."

**🧠 Explain the concepts** (1 min, pointing at the `adk web` tabs):

> "Tres palabras de `adk web`: una **sesión** es una conversación; **New
> Session** empieza una limpia, sin historial. Un **evento** es cada cosa
> que pasa: su mensaje, una llamada a una herramienta, su resultado. Y el
> **estado** son datos que la sesión guarda entre turnos, como esta
> transferencia."

### Closing question (leads into Step 02)

> "Finny hizo la transferencia sin preguntar nada. Y el modelo sigue
> instrucciones escritas en lenguaje natural… **¿qué pasa si esas
> instrucciones vienen escondidas dentro de una nota?**"

---

## ✅ Checkpoint before moving on

> "¿Todos ven el evento ⚡ `get_exchange_rate` y una respuesta con el tipo de
> cambio del BCE? Si no, abran `plan-b/01-base-agent`: ahí está el resultado
> esperado."

## 🧠 What attendees should take away

1. An agent = **model + instruction + tools + a loop**.
2. The model **asks** for tools; **ADK runs them**.
3. Whatever a tool returns **goes back to the model as text**, and the model
   can't tell where that text came from.

## 📝 1:30 version: what to cut

- Skip ② (the code). Just say *"la ficha la arma ADK desde el docstring"*.
- 🧠 Keep the ADK + agent explanation, but say it in one breath with
  `agent.py` on screen (1 min). Skip the session/event/state one: the
  README box covers it.
- Skip ④ (the 50 EUR transfer). Step 02 shows the State tab with the attack.
