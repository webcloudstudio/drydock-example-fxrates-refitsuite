---
drydock_blueprint_id: 3123a0d3-64ab-45ab-8b9e-9769ff59186a
drydock_core_id: 3123a0d3-64ab-45ab-8b9e-9769ff59186a
---
<!-- Compacted from FEATURE-API-Convert.md sha256=741c852c27187300c6404af3a9a0ccdc1bd54320f8d1c8edfe05c34d0989b5f2 on 2026-11-24 by drydock build agent -->

GET /convert?from=&to=&amount=&date=&strict=
- from, to: currency codes, any letter case; echoed upper-case. EUR has implicit rate 1.
- amount: required, matches [0-9]+(\.[0-9]+)?; echoed unchanged. Missing/malformed -> 422.
- date: optional; uses latest publication on or before it (no date = latest). Malformed date -> 422.
- strict=true (TICKET-002): with a date, a date with no own publication -> 404; ignored without date. Only the literal "true" enables it.
- Unknown currency without effective rate -> 404.
- 200 body: {date, from, to, amount, rate, result}; rate = target/source rounded half-even to 6 dp as string; result = amount*target/source from unrounded Decimal rates, half-even to 2 dp as string.
- All arithmetic in Decimal; access data only via db.rates.list through persistence.
