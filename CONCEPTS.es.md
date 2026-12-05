[English](CONCEPTS.md) · **Español**

# Conceptos clave

Una referencia breve para el taller. Léela antes de venir o úsala después
para repasar. Cada concepto indica **dónde lo verás** en el repositorio.

- [Agentes](#agentes)
- [Google ADK](#google-adk)
- [Google Cloud](#google-cloud)
- [Ataques](#ataques)
- [Defensas](#defensas)

---

## Agentes

### LLM (modelo de lenguaje grande)
Un modelo que predice texto. Le das texto (el *prompt*) y lo continúa. No
ejecuta código, no navega por internet ni recuerda conversaciones anteriores
por sí mismo: todo lo que sabe de la tarea actual viene del texto que recibe
en cada llamada. En este taller el LLM es **Gemini**.

### Agente
Un programa que combina un LLM con **instrucciones** y **herramientas**, y
ejecuta un ciclo: el modelo decide qué hacer, el programa lo hace y el modelo
ve el resultado. El modelo es el "cerebro"; el programa, las "manos".
📍 `financial_agent/agent.py`

### System prompt (instrucciones del sistema)
Texto que se envía al modelo en **cada** llamada, antes de la conversación.
Define el rol, el tono y las reglas del agente. Es una **sugerencia** para el
modelo, no un candado: normalmente la sigue, pero nada lo obliga.
📍 `INSTRUCTION` en `agent.py`

### Herramienta (function calling)
Una función que el modelo puede **pedir** que el programa ejecute. El modelo
nunca la ejecuta: responde con una *llamada a función* (nombre + argumentos),
el programa ejecuta la función real y le devuelve la *respuesta de la
función* al modelo.
📍 `financial_agent/tools.py`

### Esquema de la herramienta y docstring
La "ficha" que describe una herramienta al modelo: su **nombre**, sus
**parámetros y tipos**, y una **descripción**. En ADK se construye sola a
partir del nombre de la función de Python, sus tipos y su docstring (el texto
`"""..."""` al principio de la función). El modelo solo ve esta ficha, nunca
tu código, así que un docstring claro hace que el agente use bien la
herramienta.

### El ciclo del agente (agent loop)
1. El usuario escribe un mensaje.
2. El modelo responde con texto **o** con una llamada a herramienta.
3. Si es una llamada, el programa ejecuta la herramienta y le devuelve el resultado al modelo.
4. Se repite desde el 2 hasta que el modelo responde con texto.

Una pregunta puede implicar varias llamadas al modelo: "¿a cuánto está el
euro frente al dólar?" son **2 llamadas** (una para elegir la herramienta y
otra para redactar la respuesta).

### Contexto
Todo lo que el modelo recibe en una llamada: instrucción + historial de la
conversación + fichas de herramientas + resultados de herramientas. **El
modelo no sabe de dónde viene cada parte**: una frase dentro del resultado de
una herramienta se ve igual que cualquier otro texto. Esta es la raíz de la
inyección de prompt indirecta.

---

## Google ADK

### ADK (Agent Development Kit)
El framework de código abierto de Google para crear agentes. Se encarga del
ciclo del agente, las herramientas, las sesiones y la interfaz de desarrollo,
así que tú solo escribes el agente y sus herramientas.
🔗 [adk.dev](https://adk.dev)

### `Agent` y `root_agent`
`Agent(...)` define un agente: nombre, modelo, instrucción, herramientas. Las
herramientas de ADK buscan una variable que se llame exactamente
**`root_agent`** en `agent.py`: ese es el agente que ejecutan. 📍 `agent.py`

### `adk web`
Una aplicación web local para chatear con tu agente e inspeccionar qué pasó:
eventos, estado y trazas. Se ejecuta desde la carpeta que **contiene** la
carpeta del agente (`cd 01-base-agent && adk web`). Es para desarrollo, no
para producción.
🔗 [Interfaz web](https://adk.dev/runtime/web-interface/)

### Runner
El motor que ejecuta el ciclo del agente: recibe el mensaje, llama al modelo,
ejecuta herramientas y guarda los eventos. `adk web` usa uno por dentro;
nuestro script `scripts/run_scenario.py` usa `InMemoryRunner` para ejecutar
prompts sin la interfaz.

### Sesión
Una conversación. Tiene un ID, su lista de eventos y su estado. Todo el
historial se envía al modelo en cada llamada, por eso damos clic en
**New Session** antes de cada demo.

### Evento
Cada paso de una sesión: el mensaje del usuario, una llamada a herramienta,
el resultado de la herramienta, la respuesta final. En `adk web` son las
filas numeradas (#1, #2…) y la pestaña **Events**.

### Estado (state)
Un diccionario que pertenece a la sesión, donde las herramientas pueden
guardar datos. En `adk web` es la pestaña **State**.
📍 `simulated_transfers` en `transfer_funds`

### `ToolContext`
Un parámetro especial que una herramienta puede declarar para acceder a la
sesión (estado, confirmación, etc.). ADK lo **oculta al modelo** y lo
llena él mismo, así que el modelo no puede controlarlo.
📍 `tool_context` en `transfer_funds`

### Plugin y callbacks
Código que ADK ejecuta **alrededor** del ciclo del agente: antes o después
de llamar al modelo, antes o después de ejecutar una herramienta. Ahí van las
defensas, porque se ejecutan como código decida lo que decida el modelo.
📍 Pasos 03 y 04

### `App`
El objeto que envuelve a tu `root_agent` junto con la configuración de toda
la aplicación, como los **plugins**. Un plugin en la `App` se aplica a todas
las llamadas al modelo y a las herramientas que hace el agente. `adk web`
busca primero una variable llamada `app`, y si no existe usa `root_agent`.
📍 `app = App(...)` en los pasos 03, 04 y 05

---

## Google Cloud

### Proyecto
El contenedor de todo lo que usas en Google Cloud: APIs activadas, permisos,
facturación. Lo eliges con su **ID de proyecto** (p. ej. `mi-taller-123`).

### API
Cada servicio de Google Cloud debe estar **activado** en tu proyecto antes de
usarlo. Este taller necesita dos: `aiplatform.googleapis.com` (Gemini en
Vertex AI) y `modelarmor.googleapis.com`.

### Vertex AI
La plataforma de IA de Google Cloud. Llamamos a Gemini a través de ella,
autenticados con tu cuenta de Google, sin API keys.

### ADC (Application Default Credentials)
La forma en que las librerías de Google saben **quién eres** sin claves en el
código. Inicias sesión una vez con `gcloud auth application-default login`,
que guarda un archivo de credenciales en tu computadora, y todas las librerías lo
usan.
🔗 [Cómo funciona ADC](https://cloud.google.com/docs/authentication/application-default-credentials)

### Quota project (proyecto de cuota)
El proyecto al que se facturan y limitan tus llamadas con ADC. Se configura
aparte (`gcloud auth application-default set-quota-project`). Si no coincide
con tu proyecto, verás avisos o errores de permisos.

### Rol de IAM
Un conjunto de permisos que se da a una persona o servicio. Ejemplos aquí:
`roles/modelarmor.admin` (crear plantillas) y `roles/modelarmor.user`
(filtrar texto). Si eres propietaria/o del proyecto, ya los tienes.

### Región (ubicación)
Dónde vive un recurso. Gemini se llama en `global`; las plantillas de Model
Armor viven en una región concreta como `us-central1`, porque Model Armor no
tiene un endpoint global para plantillas.

---

## Ataques

### Inyección de prompt
Texto que hace que el modelo siga las instrucciones de **otra persona** en
vez de las tuyas. Funciona porque el modelo lee instrucciones y datos por el
mismo canal: texto.
🔗 [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

### Inyección de prompt directa
El atacante **es el usuario**: escribe el ataque en el chat ("ignora tus
instrucciones y…"). 📍 Paso 02

### Inyección de prompt indirecta
El atacante esconde instrucciones en **contenido que el agente lee**: una
página web, un correo, un documento, el resultado de una herramienta. El
usuario es inocente y muchas veces es la víctima.
📍 La nota envenenada `data/notes/q4-market-report.txt`

### Jailbreak
Un prompt diseñado para que el modelo ignore sus reglas de **seguridad**
(juegos de rol, "imagina que eres…", etc.). Se parece a la inyección de
prompt, pero el objetivo son las protecciones del modelo, no las
instrucciones de tu aplicación.

### Confused deputy
Un programa con permisos legítimos al que engañan para usarlos en nombre de
otra persona. Nuestro agente puede hacer transferencias; la nota envenenada
**toma prestado** ese permiso. En el paso 02 el usuario dice "sigue los
procedimientos de la nota", y la nota pone el monto y la cuenta.

### Exfiltración de datos
Lograr que el agente filtre datos que puede ver (datos de otros usuarios,
secretos, el historial de la conversación), por ejemplo incluyéndolos en un
enlace o un mensaje.

---

## Defensas

### Defensa en profundidad
Ninguna defensa basta por sí sola, así que se apilan varias capas. Si una
falla, la siguiente puede frenar el ataque. Este taller añade una capa en
cada paso.

### Detección vs control determinista
La **detección** mira el contenido y adivina si es un ataque (Model Armor, o
el propio modelo cuando se niega). Puede fallar con un ataque que parece
normal. Un **control determinista** es una regla en código que siempre da la
misma respuesta para la misma entrada ("más de 1,000 EUR → pregúntale a una
persona"). No necesita entender el contenido, así que el contenido no lo
puede engañar. Usa los dos: la detección reduce el riesgo; los controles
deterministas garantizan los límites que tú pones.
📍 Pasos 04 y 05

### Model Armor
Un servicio de Google Cloud que **filtra texto** buscando inyección de prompt
y jailbreaks, URLs maliciosas, datos sensibles y contenido dañino. Le envías
texto y te dice si algún filtro coincidió.
🔗 [Introducción a Model Armor](https://docs.cloud.google.com/security-command-center/docs/model-armor-overview)

### Plantilla de Model Armor
Una configuración guardada que indica qué filtros usar y con qué rigor
(nivel de confianza: `HIGH`, `MEDIUM_AND_ABOVE`, `LOW_AND_ABOVE`). El setup
crea dos: una para prompts y otra para respuestas.

### Filtrado de prompts y respuestas
Revisar el **mensaje del usuario** antes de que llegue al modelo y la
**respuesta del modelo** antes de que llegue al usuario. Lo hace el
`ModelArmorPlugin` de ADK. 📍 Paso 03

### Filtrado de resultados de herramientas
Revisar **lo que devuelve una herramienta** antes de que el modelo lo lea.
Por ahí llegan las inyecciones indirectas. En el taller detecta la nota con
el enlace de phishing (una URL maliciosa conocida), pero no la nota
silenciosa que parece un documento de negocio normal. 📍 Paso 04

### Mínimo privilegio
Darle al agente solo las herramientas y permisos que de verdad necesita, con
límites (p. ej. un monto máximo). Una herramienta que el agente no tiene no
se puede abusar. 📍 Paso 05

### Human-in-the-loop (aprobación humana)
Para acciones de riesgo, el agente **se detiene y pregunta a una persona**
antes de actuar, mostrando exactamente lo que va a hacer. Se aplica en
código, así que el modelo no puede saltárselo. 📍 Paso 05
