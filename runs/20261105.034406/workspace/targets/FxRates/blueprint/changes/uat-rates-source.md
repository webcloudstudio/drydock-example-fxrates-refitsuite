# Record each rate's source

Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every
existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional
`include=source` query parameter; with it the response adds `"sources": {<code>: <source>, ...}`
with one entry per returned rate. Without it the response is unchanged.

=== AC uat-rates-source ===
Intent: Rates with include=source report each rate's source; plain rates are unchanged.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2097-05-05", currency="USD", rate="2")
    db.rates.upsert(date="2097-05-05", currency="GBP", rate="4")
client = web_client()
body = client.get("/rates/2097-05-05?include=source").json()
assert body["sources"] == {code: "ECB" for code in body["rates"]}
assert "sources" not in client.get("/rates/2097-05-05").json()
=== END AC uat-rates-source ===
