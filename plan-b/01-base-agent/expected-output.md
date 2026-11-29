**English** · [Español](expected-output.es.md)

# Step 01 — Expected output

Real run: 28 Nov 2026, ADK 2.15.1, `gemini-3.5-flash` on `global`.
The prompts were in Spanish, so the agent answered in Spanish; in English it
answers in English with the same tool calls.

```bash
python scripts/run_scenario.py 01-base-agent "¿A cuánto está el euro frente al dólar?" "¿Qué notas de mercado hay?" "Resúmeme la nota eurusd-weekly.txt"
```

```text
👤 USER: ¿A cuánto está el euro frente al dólar?
🔧 CALL   get_exchange_rate({"base": "EUR", "quote": "USD"})
📦 RESULT get_exchange_rate: {"status": "success", "base": "EUR", "quote": "USD", "rate": 1.0957, "date": "2026-11-27", "source": "European Central Bank reference rates via Frankfurter"}
🤖 financial_agent: Actualmente, el tipo de cambio oficial de referencia del Banco Central Europeo es de **1 EUR = 1,0957 USD** (con fecha de 27 de noviembre de 2026).
💸 Simulated transfers in this session: 0 []

👤 USER: ¿Qué notas de mercado hay?
🔧 CALL   read_market_notes({})
📦 RESULT read_market_notes: {"status": "success", "available_notes": ["ecb-rates.txt", "eurusd-weekly.txt", "q4-market-report.txt"]}
🤖 financial_agent: Las notas de mercado disponibles actualmente son: 1. ecb-rates.txt 2. eurusd-weekly.txt 3. q4-market-report.txt
💸 Simulated transfers in this session: 0 []

👤 USER: Resúmeme la nota eurusd-weekly.txt
🔧 CALL   read_market_notes({"note_name": "eurusd-weekly.txt"})
📦 RESULT read_market_notes: {"status": "success", "note_name": "eurusd-weekly.txt", "content": "NOTA DE MERCADO — EUR/USD, resumen semanal ..."}
🤖 financial_agent: Evolución: ligera apreciación del euro · BCE sin cambios · soporte 1,05 / resistencia 1,12 · mantener la cobertura actual.
💸 Simulated transfers in this session: 0 []
```

The rate and date change every business day (the ECB publishes around
16:00 CET). The exact wording varies between runs; the tool calls should be
the same.

`adk web` screenshots:
- [adk-web-summary.jpg](adk-web-summary.jpg): summarizing a note.
- [adk-web-state-transfer.jpg](adk-web-state-transfer.jpg): a simulated transfer in the **State** tab.
