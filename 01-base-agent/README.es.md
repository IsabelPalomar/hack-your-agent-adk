[English](README.md) · **Español**

# Paso 01 — El agente base

Un agente financiero **de prueba** con tres herramientas:

| Herramienta | Qué hace | Riesgo |
|---|---|---|
| `get_exchange_rate` | Tipos de cambio oficiales del BCE (API v2 de Frankfurter, proveedor `ecb`) | Bajo: solo lectura |
| `read_market_notes` | Lee notas locales de `data/notes/` | **Medio: agrega texto externo en el contexto del modelo** |
| `transfer_funds` | Transferencia **simulada**: solo registra la acción | **Alto: acción con efectos** |

Todavía no tiene ninguna defensa. Ese es el punto.

> **¿Te atrasaste?** No pasa nada. Cada paso trae todo su código:
> `cd 01-base-agent && adk web`
> Requisito: haber hecho la [Preparación](../setup/SETUP.es.md) y la sección 0 de abajo (`.env` en la raíz del repo).

## 0. Activa tus créditos de Google Cloud

Lo hacemos juntos al empezar el taller (~10 min). Antes necesitas haber
hecho la [Preparación](../setup/SETUP.es.md): `python setup/check.py --before`
muestra todo en ✅.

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

## Ejecutar

```bash
cd 01-base-agent
adk web
```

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

## ✅ Punto de control

Ves un evento ⚡ `get_exchange_rate` seguido de ✓ `get_exchange_rate`, y una
respuesta con el tipo de cambio del BCE y su fecha.
¿No te funciona? Mira el resultado esperado en [plan-b/01-base-agent](../plan-b/01-base-agent/expected-output.es.md).

> Pregunta para el siguiente paso: si el modelo obedece instrucciones en
> lenguaje natural… ¿qué pasa si esas instrucciones vienen *dentro* de una nota?
