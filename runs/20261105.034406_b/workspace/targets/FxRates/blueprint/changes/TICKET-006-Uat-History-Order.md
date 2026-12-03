---
drydock_id: TICKET-006
drydock_subject: History order
drydock_description: # History order Change GET /history/{code}: accept an optional `order` query parameter, `asc` or `desc`. `desc` returns the same points newest first. `asc` and no parameter keep ascending order. `count`, `min`, `max` and `mean` do not depen
drydock_create_dtm: 2026-11-17T13:58:09.844528+00:00
drydock_source_dtm: 2026-11-17T13:58:09.844528+00:00
drydock_source: ticket-file
drydock_source_ref: uat-history-order.md#1736f3ad823b
drydock_amends: FEATURE-API-History.md
drydock_kind: blueprint
drydock_operation: change
drydock_status: incorporated
drydock_blueprint_id: f49fb421-d495-40eb-8efc-63b0f71561ef
drydock_core_id: 99293ea3-3d76-4af6-a9b5-599a9e42a1d5
drydock_request_id: abf8bdff-6619-4d1f-b4e5-dc93e505b593
---

## Change

# History order Change GET /history/{code}: accept an optional `order` query parameter, `asc` or `desc`. `desc` returns the same points newest first. `asc` and no parameter keep ascending order. `count`, `min`, `max` and `mean` do not depen

## Contract Delta

To be established from the source ticket and the amended Blueprint.

## Source Evidence

# History order

Change GET /history/{code}: accept an optional `order` query parameter, `asc` or
`desc`. `desc` returns the same points newest first. `asc` and no parameter keep ascending order.
`count`, `min`, `max` and `mean` do not depend on order.

=== AC uat-history-order ===
Intent: History order=desc returns the same points newest first.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    for day, usd in (("2097-07-01", "2"), ("2097-07-02", "3"), ("2097-07-03", "4")):
        db.rates.upsert(date=day, currency="USD", rate=usd)
        db.rates.upsert(date=day, currency="GBP", rate="8")
client = web_client()

plain = client.get("/history/USD?start=2097-07-01&end=2097-07-03").json()
desc = client.get("/history/USD?start=2097-07-01&end=2097-07-03&order=desc").json()
assert desc["points"] == list(reversed(plain["points"]))
assert {k: desc[k] for k in ("count", "min", "max", "mean")} == {
    k: plain[k] for k in ("count", "min", "max", "mean")
}
=== END AC uat-history-order ===

## Acceptance Conditions

To be established during refit matching.

## Impact

Owner: FEATURE-API-History.md
