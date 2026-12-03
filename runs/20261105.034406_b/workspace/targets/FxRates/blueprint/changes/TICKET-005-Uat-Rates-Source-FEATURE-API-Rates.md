---
drydock_id: TICKET-005
drydock_subject: Record each rate's source
drydock_description: # Record each rate's source Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional `include=source` query parameter; with 
drydock_create_dtm: 2026-11-17T13:56:04.293934+00:00
drydock_source_dtm: 2026-11-17T13:56:04.293934+00:00
drydock_source: ticket-file
drydock_source_ref: uat-rates-source.md#3572792f36f3@FEATURE-API-Rates.md
drydock_amends: FEATURE-API-Rates.md
drydock_kind: blueprint
drydock_operation: change
drydock_status: incorporated
drydock_blueprint_id: 9bd0e1f1-9126-43f8-b026-c349bee43bdb
drydock_core_id: 5dd0576c-59e9-439d-94a8-d0994fd8b37f
drydock_request_id: 91098afb-67a5-4e32-bedf-f695a1a8ffe1
---

## Change

# Record each rate's source Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional `include=source` query parameter; with 

## Contract Delta

To be established from the source ticket and the amended Blueprint.

## Source Evidence

# Record each rate's source

Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every
existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional
`include=source` query parameter; with it the response adds `"sources": {<code>: <source>, ...}`
with one entry per returned rate. Without it the response is unchanged.

## Split Scope

Request `uat-rates-source.md#3572792f36f3` names 2 owning Blueprints and is split into one ticket per owner. This ticket implements only the part of the request owned by `FEATURE-API-Rates.md`; the full request prose is kept for context. Sibling tickets: TICKET-004 (DATABASE.md). When a sibling is in the same build, the combined request is implemented across them; do not implement a sibling's part here.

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

## Acceptance Conditions

To be established during refit matching.

## Impact

Owner: FEATURE-API-Rates.md
