[English](CLOUD_SHELL.md) · **Español**

# Preparación con Cloud Shell (sin instalar nada)

> ✅ Probado en Cloud Shell el 4 dic 2026 (Python 3.12, ADK 2.15.1): clonar,
> instalar, `check.py --before` y una conversación con Finny desde Web Preview.

Usa esta guía **solo si no puedes instalar las herramientas en tu
computadora**: Windows, una laptop del trabajo sin permisos de administrador
o problemas al instalar. Si no es tu caso, sigue la
[Preparación](SETUP.es.md) normal.

[Cloud Shell](https://shell.cloud.google.com) es una terminal en tu
navegador, con `gcloud`, Python y `git` ya instalados. Es gratis y puedes
usarla antes de tener créditos.

## Antes del taller (sin créditos)

### 1. Abre Cloud Shell

Abre https://shell.cloud.google.com con la **misma cuenta de Google** que
usarás en el taller. La primera vez puede tardar un minuto en iniciar.

### 2. Descarga el código

```bash
git clone https://github.com/IsabelPalomar/hack-your-agent-adk.git
```

```bash
cd hack-your-agent-adk
```

### 3. Crea un entorno virtual e instala los paquetes

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

✅ Tu prompt empieza por `(.venv)`.

No necesitas iniciar sesión: Cloud Shell ya sabe quién eres. Si aparece una
ventana de **Authorize Cloud Shell**, da clic en **Authorize**.

### 4. Verifica que todo está listo

```bash
python setup/check.py --before
```

✅ Todas las líneas tienen ✅. Si falla `Application Default Credentials`,
ejecuta esto y **marca "Seleccionar todo"**:

```bash
gcloud auth application-default login
```

**Eso es todo por ahora.** ¡Nos vemos en el taller!

## El día del taller

### 1. Vuelve al repositorio

Puede que Cloud Shell se haya reiniciado desde la última vez. Tus archivos
siguen ahí:

```bash
cd ~/hack-your-agent-adk
```

```bash
source .venv/bin/activate
```

### 2. Activa tus créditos

Sigue el [Paso 01, sección 0](../01-base-agent/README.es.md#0-activa-tus-créditos-de-google-cloud)
igual que el resto: canjea los créditos, crea el proyecto, ejecuta
`setup.sh` y la verificación completa.

### 3. Abre `adk web`

En Cloud Shell no hay `localhost` en tu navegador, así que `adk web`
necesita tres opciones extra:

```bash
cd 01-base-agent && adk web --host 0.0.0.0 --port 8080 --allow_origins "https://8080-$WEB_HOST"
```

- `--host 0.0.0.0 --port 8080`: escucha donde **Web Preview** lo puede ver.
- `--allow_origins "https://8080-$WEB_HOST"`: por seguridad, `adk web` solo
  acepta el navegador desde `localhost`. Web Preview lo abre desde una
  dirección `https://8080-cs-….cloudshell.dev`, así que le decimos a ADK que
  confíe en ella. Cloud Shell guarda tu dirección en la variable `$WEB_HOST`.

Después da clic en **Web Preview** (el icono arriba a la derecha de Cloud Shell)
→ **Preview on port 8080**. La interfaz del agente se abre en una pestaña
nueva.

| Qué ves | Qué hacer |
|---|---|
| Una **página negra**, y líneas `403 Forbidden` en la terminal | Te faltó `--allow_origins`. `Ctrl+C` y vuelve a iniciarlo con el comando completo |
| `No API key was provided` en el chat | Falta `.env` o todavía dice `your-project-id`: repite [Activa tus créditos](#2-activa-tus-créditos) y reinicia `adk web` |

## Ten en cuenta

- Cloud Shell se desconecta tras unos **40 minutos sin actividad**. Tus
  archivos se mantienen. Para seguir, repite
  [Vuelve al repositorio](#1-vuelve-al-repositorio) y vuelve a iniciar `adk web`.
- Tienes **50 horas de Cloud Shell por semana**, más que suficiente para el
  taller.
- Para detener `adk web`, presiona `Ctrl+C` en la terminal.
