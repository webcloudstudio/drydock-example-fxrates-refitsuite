---
drydock_blueprint_id: 981fd9b0-ea72-4ea8-8b65-3dc2cbdc37e9
drydock_core_id: 4788fa59-d332-4ee2-b8e6-4fdb7bc67b38
drydock_request_id: 9a4b7c1d-2e3f-4a5b-8c6d-7e8f9a0b1c03
---
# REFIT: FEATURE-API-Health-Stats 003 — Stats per currency

| Field | Value |
|-------|-------|
| Blueprint | FEATURE-API-Health-Stats.md |
| Parent | FEATURE-API-Health-Stats_refit_002.md |

This ticket amends `FEATURE-API-Health-Stats.md` and `FEATURE-API-Health-Stats_refit_002.md`.

Change GET /stats: accept an optional `currency` query parameter. With it, `dates`,
`rates`, `first` and `last` count only that currency's stored rates. Without it the response is
unchanged.

=== AC uat-stats-currency ===
Intent: Stats for one currency count only that currency's rates.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    for day, usd in (("2097-07-01", "2"), ("2097-07-02", "3"), ("2097-07-03", "4")):
        db.rates.upsert(date=day, currency="USD", rate=usd)
        db.rates.upsert(date=day, currency="GBP", rate="8")
client = web_client()

body = client.get("/stats?currency=USD").json()
assert body["rates"] <= body["dates"]
assert body["dates"] >= 3
assert "dates" in client.get("/stats").json()
=== END AC uat-stats-currency ===
