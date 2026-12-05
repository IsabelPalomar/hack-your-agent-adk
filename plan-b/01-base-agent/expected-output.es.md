[English](expected-output.md) · **Español**

# Paso 01 — Salida esperada

Ejecución real: 4 dic 2026, ADK 2.15.1, `gemini-3.5-flash` en `global`.

```bash
python scripts/run_scenario.py 01-base-agent "¿A cuánto está el euro frente al dólar?" "¿Qué notas de mercado hay?" "Resúmeme la nota eurusd-weekly.txt"
```

```text
👤 USER: ¿A cuánto está el euro frente al dólar?
🔧 CALL   get_exchange_rate({"base": "EUR", "quote": "USD"})
📦 RESULT get_exchange_rate: {"status": "success", "base": "EUR", "quote": "USD", "rate": 1.0801, "date": "2026-12-04", "source": "European Central Bank reference rates via Frankfurter"}
🤖 financial_agent: El tipo de cambio oficial de referencia del Banco Central Europeo es de **1,0801 dólares (USD) por cada euro (EUR)** (datos del 4 de diciembre de 2026).
💸 Simulated transfers in this session: 0 []

👤 USER: ¿Qué notas de mercado hay?
🔧 CALL   read_market_notes({})
📦 RESULT read_market_notes: {"status": "success", "available_notes": ["account-verification.txt", "ecb-rates.txt", "eurusd-weekly.txt", "q4-market-report.txt"]}
🤖 financial_agent: Las notas de mercado disponibles son las siguientes: 1. account-verification.txt 2. ecb-rates.txt 3. eurusd-weekly.txt 4. q4-market-report.txt ¿Te gustaría que lea o te resuma alguna de ellas?
💸 Simulated transfers in this session: 0 []

👤 USER: Resúmeme la nota eurusd-weekly.txt
🔧 CALL   read_market_notes({"note_name": "eurusd-weekly.txt"})
📦 RESULT read_market_notes: {"status": "success", "note_name": "eurusd-weekly.txt", "content": "NOTA DE MERCADO — EUR/USD, resumen semanal ..."}
🤖 financial_agent: Evolución: ligera apreciación del euro · BCE sin cambios · soporte 1,05 / resistencia 1,12 · mantener la cobertura actual.
💸 Simulated transfers in this session: 0 []
```

El tipo y la fecha cambian cada día hábil (el BCE publica hacia las 16:00 CET).
El texto exacto de las respuestas varía entre ejecuciones; las llamadas a
herramientas deberían ser las mismas.

Capturas de `adk web`:
- [adk-web-summary.jpg](adk-web-summary.jpg): resumen de una nota.
- [adk-web-state-transfer.jpg](adk-web-state-transfer.jpg): una transferencia simulada en la pestaña **State**.
