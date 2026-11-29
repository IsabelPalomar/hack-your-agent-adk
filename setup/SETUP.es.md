[English](SETUP.md) · **Español**

# Preparación: antes del taller

Haz esto **antes** del taller (unos 20–30 minutos). Al final, un comando te
dice si ya estás lista/o. Si algo falla, revisa
[Solución de problemas](#solución-de-problemas) o trae el error al taller.

¿Es tu primera vez con agentes o con Google Cloud? Lee también
[CONCEPTS.es.md](../CONCEPTS.es.md).

## Qué necesitas

- Una cuenta de Google y un **proyecto de Google Cloud** con facturación o
  créditos del taller. Necesitarás su **ID de proyecto** (p. ej.
  `mi-taller-123`), que aparece en la página de inicio de la
  [consola de Google Cloud](https://console.cloud.google.com).
- **macOS o Linux** con:
  - Python **3.11 o superior**
  - La [CLI de Google Cloud](https://cloud.google.com/sdk/docs/install) (`gcloud`)
  - `git`
- ¿**Windows**, un portátil del trabajo sin permisos de administrador o
  problemas al instalar? Usa [Cloud Shell](#opción-b-cloud-shell): ya trae
  todo instalado.

## Opción A: tu portátil

### 1. Comprueba tus herramientas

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
del resto de tu ordenador.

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

```bash
gcloud auth login
```

Se abre una ventana del navegador: inicia sesión con la cuenta dueña de tu
proyecto.

### 5. Ejecuta el script de preparación

Cambia `TU_ID_DE_PROYECTO` por el ID de tu proyecto:

```bash
bash setup/setup.sh TU_ID_DE_PROYECTO
```

Hace cinco cosas, y puedes ejecutarlo varias veces sin problema:

| Paso | Qué hace |
|---|---|
| Proyecto | Selecciona tu proyecto en `gcloud` |
| ADC | Comprueba las [Application Default Credentials](../CONCEPTS.es.md#adc-application-default-credentials). Si no las tienes, se abre el navegador: inicia sesión y **marca "Seleccionar todo"** en la pantalla de permisos |
| APIs | Activa Vertex AI (Gemini) y Model Armor |
| `.env` | Crea `.env` con el ID de tu proyecto |
| Plantillas | Crea dos [plantillas de Model Armor](../CONCEPTS.es.md#plantilla-de-model-armor) en `us-central1` |

✅ Termina con `🎉 Google Cloud is ready`.

### 6. Comprueba que estás lista/o

```bash
python setup/check.py
```

Deberías ver:

```text
✅ Python 3.13.18
✅ Virtual environment active
✅ Packages installed (google-adk 2.15.1)
✅ .env found, project mi-taller-123
✅ Application Default Credentials work
✅ Gemini (gemini-3.5-flash) replied: OK
✅ Model Armor templates work in us-central1 (test injection detected)
✅ Frankfurter API reachable (EUR/USD 1.0957 on 2026-11-27)

🎉 You're ready for the workshop!
```

Tus versiones, tu proyecto y el tipo de cambio serán distintos. Lo importante
es que todas las líneas tengan ✅.

### 7. (Opcional) Conoce a Finny

```bash
cd 01-base-agent && adk web
```

Abre http://127.0.0.1:8000, elige `financial_agent` y pregunta
`¿A cuánto está el euro frente al dólar?`. Detenlo con `Ctrl+C`.

## Opción B: Cloud Shell

> 🚧 En pruebas. Estas instrucciones se confirmarán antes del taller.

[Cloud Shell](https://shell.cloud.google.com) es una terminal en tu
navegador, con `gcloud`, Python y `git` ya instalados. No necesitas instalar
nada en tu ordenador.

1. Abre https://shell.cloud.google.com y selecciona tu proyecto.
2. Sigue la **Opción A** desde el [paso 2](#2-descarga-el-código). Sáltate
   el paso 4: ya tienes la sesión iniciada.
3. Para abrir `adk web`, arráncalo en todas las interfaces:

   ```bash
   cd 01-base-agent && adk web --host 0.0.0.0 --port 8080
   ```

   Después pulsa **Web Preview** (arriba a la derecha) → **Preview on port 8080**.

Ten en cuenta: Cloud Shell se desconecta tras unos 40 minutos sin actividad.
Tus archivos se mantienen, pero tienes que hacer `cd hack-your-agent-adk`,
`source .venv/bin/activate` y arrancar `adk web` otra vez.

## Solución de problemas

| Error | Solución |
|---|---|
| `command not found: python` | El entorno virtual no está activo. Ejecuta `source .venv/bin/activate` desde la carpeta del repositorio. Fuera del venv, usa `python3` |
| `no such file or directory: .venv/bin/activate` | Estás en otra carpeta. Haz `cd` a `hack-your-agent-adk` primero (`pwd` te dice dónde estás) |
| `Can't access project '...'` | El ID de proyecto es incorrecto, o te saltaste `gcloud auth login` |
| Errores de ADC, o `insufficient authentication scopes` | Vuelve a ejecutar `gcloud auth application-default login` y **marca "Seleccionar todo"** |
| Aviso sobre el **quota project** | Ejecuta `gcloud auth application-default set-quota-project TU_ID_DE_PROYECTO` |
| `PERMISSION_DENIED` en Gemini o Model Armor | Las APIs no están activadas o la facturación no está activa. Vuelve a ejecutar `bash setup/setup.sh TU_ID_DE_PROYECTO` y revisa la facturación en la consola |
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
