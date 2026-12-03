---
drydock_id: TICKET-002
drydock_subject: Strict dates for rates and convert
drydock_description: # Strict dates for rates and convert Both GET /rates/{date} and GET /convert accept an optional `strict=true` query parameter. With it, a requested date that has no publication of its own returns 404 instead of falling back to the latest ea
drydock_create_dtm: 2026-11-17T13:47:55.836526+00:00
drydock_source_dtm: 2026-11-17T13:47:55.836526+00:00
drydock_source: ticket-file
drydock_source_ref: uat-strict-dates.md#cd5f5dafc9af@FEATURE-API-Convert.md
drydock_amends: FEATURE-API-Convert.md
drydock_kind: blueprint
drydock_operation: change
drydock_status: incorporated
drydock_blueprint_id: 4d1481ac-711d-4581-9c39-a8843034bd72
drydock_core_id: 5b25bcbe-3a8b-4e47-857c-82a0732eb644
drydock_request_id: d1b18d04-8ade-4be9-a9eb-6c5f970c3a7f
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

Request `uat-strict-dates.md#cd5f5dafc9af` names 2 owning Blueprints and is split into one ticket per owner. This ticket implements only the part of the request owned by `FEATURE-API-Convert.md`; the full request prose is kept for context. Sibling tickets: TICKET-003 (FEATURE-API-Rates.md). When a sibling is in the same build, the combined request is implemented across them; do not implement a sibling's part here.

=== AC uat-convert-strict ===
Intent: Strict convert refuses a date without its own publication; plain convert falls back.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2097-03-03", currency="USD", rate="2")
    db.rates.upsert(date="2097-03-03", currency="GBP", rate="4")
client = web_client()

url = "/convert?from=USD&to=GBP&amount=1&date=2097-03-04"
assert client.get(url + "&strict=true").status_code == 404
assert client.get(url).json()["date"] == "2097-03-03"
=== END AC uat-convert-strict ===

## Acceptance Conditions

To be established during refit matching.

## Impact

Owner: FEATURE-API-Convert.md
