---
drydock_id: TICKET-003
drydock_subject: Strict dates for rates and convert
drydock_description: # Strict dates for rates and convert Both GET /rates/{date} and GET /convert accept an optional `strict=true` query parameter. With it, a requested date that has no publication of its own returns 404 instead of falling back to the latest ea
drydock_create_dtm: 2026-11-25T03:35:44.388255+00:00
drydock_source_dtm: 2026-11-25T03:35:44.388255+00:00
drydock_source: ticket-file
drydock_source_ref: uat-strict-dates.md#cd5f5dafc9af@FEATURE-API-Rates.md
drydock_amends: FEATURE-API-Rates.md
drydock_kind: blueprint
drydock_operation: change
drydock_status: incorporated
drydock_blueprint_id: a1d038bb-be0e-49aa-af72-43ce789c6754
drydock_core_id: 5dd0576c-59e9-439d-94a8-d0994fd8b37f
drydock_request_id: 847fbea2-6d42-46fa-9e65-4bb5bac63b28
---

## Change

# Strict dates for rates and convert Both GET /rates/{date} and GET /convert accept an optional `strict=true` query parameter. With it, a requested date that has no publication of its own returns 404 instead of falling back to the latest ea

## Contract Delta

To be established from the source ticket and the amended Blueprint.

## Source Evidence

# Strict dates for rates and convert

Both GET /rates/{date} and GET /convert accept an optional `strict=true` query
parameter. With it, a requested date that has no publication of its own returns 404 instead of
falling back to the latest earlier publication. Without it, both responses are unchanged.
`/rates/latest` and `/convert` without `date` ignore `strict`.

## Split Scope

Request `uat-strict-dates.md#cd5f5dafc9af` names 2 owning Blueprints and is split into one ticket per owner. This ticket implements only the part of the request owned by `FEATURE-API-Rates.md`; the full request prose is kept for context. Sibling tickets: TICKET-002 (FEATURE-API-Convert.md). When a sibling is in the same build, the combined request is implemented across them; do not implement a sibling's part here.

=== AC uat-rates-strict ===
Intent: Strict rates refuse a date without its own publication; plain rates fall back.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2097-03-03", currency="USD", rate="2")
    db.rates.upsert(date="2097-03-03", currency="GBP", rate="4")
client = web_client()

assert client.get("/rates/2097-03-04?strict=true").status_code == 404
assert client.get("/rates/2097-03-03?strict=true").json()["date"] == "2097-03-03"
assert client.get("/rates/2097-03-04").json()["date"] == "2097-03-03"
=== END AC uat-rates-strict ===

## Acceptance Conditions

To be established during refit matching.

## Impact

Owner: FEATURE-API-Rates.md
