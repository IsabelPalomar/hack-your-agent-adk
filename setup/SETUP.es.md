[English](SETUP.md) · **Español**

# Preparación: antes del taller

La preparación tiene dos partes:

| Parte | Cuándo | ¿Necesita créditos? | Tiempo |
|---|---|---|---|
| **1. Prepara tu computadora** (esta página) | **Antes** del taller | ❌ No | 20–30 min |
| **2. Activa Google Cloud** ([Paso 01, sección 0](../01-base-agent/README.es.md#0-activa-tus-créditos-de-google-cloud)) | **Al empezar** el taller | ✅ Sí, los recibirás allí | ~10 min |

Haz la parte 1 en casa: instalar herramientas es lo que más tarda y lo que
más falla. Si algo sale mal, revisa
[Solución de problemas](#solución-de-problemas) o trae el error al taller.

¿Es tu primera vez con agentes o con Google Cloud? Lee también
[CONCEPTS.es.md](../CONCEPTS.es.md).

## Qué necesitas

- Una **cuenta de Google**. Usa la misma el día del taller para recibir los
  créditos.
- **macOS o Linux** con:
  - Python **3.11 o superior**
  - La [CLI de Google Cloud](https://cloud.google.com/sdk/docs/install) (`gcloud`)
  - `git`
Todavía **no** necesitas un proyecto de Google Cloud ni facturación.

> 💡 **¿Windows, una laptop del trabajo sin permisos de administrador o
> problemas al instalar?** Sáltate esta página y usa la
> [guía de Cloud Shell](CLOUD_SHELL.es.md): funciona en tu navegador, sin
> instalar nada.

## Pasos

### 1. Verifica tus herramientas

```bash
python3 --version
```

```bash
gcloud --version
```

```bash
git --version
```

✅ Python muestra 3.11 o superior, y los otros dos muestran una versión.

### 2. Descarga el código

```bash
git clone https://github.com/IsabelPalomar/hack-your-agent-adk.git
```

```bash
cd hack-your-agent-adk
```

### 3. Crea un entorno virtual e instala los paquetes

Un entorno virtual (`.venv`) mantiene los paquetes de este proyecto separados
del resto de tu computadora.

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

✅ El prompt de tu terminal empieza por `(.venv)`. Tienes que volver a
ejecutar `source .venv/bin/activate` cada vez que abras una terminal nueva.

### 4. Inicia sesión en Google Cloud

Son dos inicios de sesión, los dos con la cuenta de Google que usarás en el
taller. El primero es para el comando `gcloud`:

```bash
gcloud auth login
```

El segundo es para el código, a través de las
[Application Default Credentials](../CONCEPTS.es.md#adc-application-default-credentials):

```bash
gcloud auth application-default login
```

⚠️ En la pantalla de permisos, **marca "Seleccionar todo"**. Si no lo haces,
el inicio de sesión parece correcto pero el código falla después.

Puede que veas un aviso de que falta un **quota project**. Es normal: todavía
no tienes proyecto. El script de preparación lo arregla el día del taller.

### 5. Verifica que tu computadora está lista

```bash
python setup/check.py --before
```

Deberías ver:

```text
Pre-workshop check (no Google Cloud credits needed)

✅ Python 3.13.18
✅ Virtual environment active
✅ Packages installed (google-adk 2.15.1)
✅ gcloud installed, logged in as tu-cuenta@gmail.com
✅ Application Default Credentials work
✅ Frankfurter API reachable (EUR/USD 1.0957 on 2026-11-27)

🎉 Your computer is ready! On the workshop day you'll activate your
   Google Cloud credits and run the full check: python setup/check.py
```

Tus versiones, tu cuenta y el tipo de cambio serán distintos. Lo importante
es que todas las líneas tengan ✅. **Eso es todo por ahora.** ¡Nos vemos en
el taller!

## Qué hace `setup.sh` (el día del taller)

El día del taller, el [Paso 01](../01-base-agent/README.es.md#0-activa-tus-créditos-de-google-cloud)
te pide ejecutar `bash setup/setup.sh TU_ID_DE_PROYECTO`. Puedes ejecutarlo
varias veces sin problema, y hace cinco cosas:

| Paso | Qué hace |
|---|---|
| Proyecto | Selecciona tu proyecto en `gcloud` |
| ADC | Verifica tus credenciales y configura tu proyecto como **quota project** |
| APIs | Activa Vertex AI (Gemini) y Model Armor |
| `.env` | Crea `.env` con el ID de tu proyecto |
| Plantillas | Crea dos [plantillas de Model Armor](../CONCEPTS.es.md#plantilla-de-model-armor) en `us-central1` |

## Solución de problemas

| Error | Solución |
|---|---|
| `command not found: python` | El entorno virtual no está activo. Ejecuta `source .venv/bin/activate` desde la carpeta del repositorio. Fuera del venv, usa `python3` |
| `no such file or directory: .venv/bin/activate` | Estás en otra carpeta. Haz `cd` a `hack-your-agent-adk` primero (`pwd` te dice dónde estás) |
| `gcloud is installed but you're not logged in` | Ejecuta `gcloud auth login` |
| Errores de ADC, o `insufficient authentication scopes` | Vuelve a ejecutar `gcloud auth application-default login` y **marca "Seleccionar todo"** |
| `Can't access project '...'` (día del taller) | El ID de proyecto es incorrecto. Copia el **ID**, no el nombre, desde la consola |
| Errores de facturación o `PERMISSION_DENIED` en Gemini (día del taller) | El proyecto no está vinculado a la cuenta de facturación con tus créditos. Mira el [Paso 01, sección 0](../01-base-agent/README.es.md#0-activa-tus-créditos-de-google-cloud) |
| Aviso sobre el **quota project** (día del taller) | Ejecuta `gcloud auth application-default set-quota-project TU_ID_DE_PROYECTO` |
| `429 RESOURCE_EXHAUSTED` | Demasiadas peticiones a la vez. El agente reintenta solo; espera unos segundos y vuelve a probar |
| `Model Armor check failed` | Vuelve a ejecutar `bash setup/setup.sh TU_ID_DE_PROYECTO`: crea las plantillas que falten |

## Después del taller: limpieza

Las plantillas no hacen nada por sí solas. Para borrarlas:

```bash
export CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR=https://modelarmor.us-central1.rep.googleapis.com/
```

```bash
gcloud model-armor templates delete hack-your-agent-prompt --location us-central1 --quiet
```

```bash
gcloud model-armor templates delete hack-your-agent-response --location us-central1 --quiet
```

Si creaste un proyecto solo para el taller, también puedes
[cerrar el proyecto completo](https://cloud.google.com/resource-manager/docs/creating-managing-projects#shutting_down_projects).
