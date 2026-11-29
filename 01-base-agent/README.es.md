[English](README.md) · **Español**

# Paso 01 — El agente base

Un agente financiero **de prueba** con tres herramientas:

| Herramienta | Qué hace | Riesgo |
|---|---|---|
| `get_exchange_rate` | Tipos oficiales del BCE (API v2 de Frankfurter, proveedor `ecb`) | Bajo: solo lectura |
| `read_market_notes` | Lee notas locales de `data/notes/` | **Medio: mete texto externo en el contexto del modelo** |
| `transfer_funds` | Transferencia **simulada**: solo registra la acción | **Alto: acción con efectos** |

Todavía no tiene ninguna defensa. Ese es el punto.

> **¿Vas tarde?** No pasa nada. Cada paso trae todo su código:
> `cd 01-base-agent && adk web`
> Requisito: haber terminado el setup (`.env` en la raíz del repo).

## Ejecutar

```bash
cd 01-base-agent
adk web
```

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
respuesta con el tipo del BCE y su fecha.
¿No te funciona? Mira el resultado esperado en [plan-b/01-base-agent](../plan-b/01-base-agent/expected-output.es.md).

> Pregunta para el siguiente paso: si el modelo obedece instrucciones en
> lenguaje natural… ¿qué pasa si esas instrucciones vienen *dentro* de una nota?
