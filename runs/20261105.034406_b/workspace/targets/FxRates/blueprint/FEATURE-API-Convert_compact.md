---
drydock_blueprint_id: 9ba171d2-cc63-4b94-b2a8-417241f291bf
drydock_core_id: 9ba171d2-cc63-4b94-b2a8-417241f291bf
---
<!-- Compacted from FEATURE-API-Convert.md sha256=6dffbad9a4ffe4b30be11749c82f460a088d3b1a24bc6db7cc7f041bb2a28133 on 2026-11-17 by drydock build agent -->

Provides GET /convert. Required `from`, `to`, and `amount`; amount must match `[0-9]+(\.[0-9]+)?`. Optional `date` selects the latest publication on or before it; `strict=true` requires an exact publication when `date` is supplied. Without `date`, strict is ignored and latest publication is used. Currency codes are case-insensitive and response codes are uppercase. EUR has implicit rate 1. Missing effective rates return 404; invalid or missing inputs return 422. Use stored text rates with Decimal arithmetic, round cross-rate half-even to six decimals and result half-even to two decimals, and preserve the supplied amount string.
