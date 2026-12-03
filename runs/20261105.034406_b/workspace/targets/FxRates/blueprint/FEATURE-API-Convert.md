---
drydock_blueprint_id: 5b25bcbe-3a8b-4e47-857c-82a0732eb644
drydock_core_id: 5b25bcbe-3a8b-4e47-857c-82a0732eb644
---
# FEATURE: API Convert

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Converts amounts between currencies using effective ECB rates. |
| Depends On | ARCHITECTURE.md, DATABASE.md |
| Provides | GET /convert |
| Consumes | app_server.create_app, rates.list |

## Purpose

Convert an amount between two currencies using ECB rates for the effective publication date. EUR has an implicit rate of one. Compute with `Decimal`, preserving the original amount string in the response.

## Behavior

- The amount must match `[0-9]+(\.[0-9]+)?`; required inputs and malformed values return 422.
- The optional date uses the latest publication on or before it; without a date, use the latest publication.
- A currency without an effective rate returns 404.
- The returned cross-rate is rounded half-even to six decimal places. The result is computed from unrounded source rates and rounded half-even to two decimal places.

## Programmatic Acceptance

=== AC convert-derived-values ===
Intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from app_server.testing import web_client
from persistence.testing import db_session

publication = "2099-01-02"
from_currency = "ZZZ"
to_currency = "YYY"
from_rate = "2"
to_rate = "5"
amount = "2.00"
expected_rate = (Decimal(to_rate) / Decimal(from_rate)).quantize(
    Decimal("0.000001"), rounding=ROUND_HALF_EVEN
)
expected_result = (Decimal(amount) * Decimal(to_rate) / Decimal(from_rate)).quantize(
    Decimal("0.01"), rounding=ROUND_HALF_EVEN
)
with db_session() as db:
    db.rates.upsert(date=publication, currency=from_currency, rate=from_rate)
    db.rates.upsert(date=publication, currency=to_currency, rate=to_rate)

client = web_client()
response = client.get(
    "/convert",
    params={"from": from_currency, "to": to_currency, "amount": amount, "date": publication},
)
assert response.status_code == 200
body = response.json()
assert body["date"] == publication
assert body["from"] == from_currency
assert body["to"] == to_currency
assert body["amount"] == amount
assert body["rate"] == f"{expected_rate:.6f}"
assert body["result"] == f"{expected_result:.2f}"
=== END AC convert-derived-values ===

=== AC convert-validation-and-missing-rate ===
Intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

publication = "2099-01-02"
currency = "ZZZ"
rate = "2"
with db_session() as db:
    db.rates.upsert(date=publication, currency=currency, rate=rate)

client = web_client()
missing = client.get("/convert", params={"from": currency, "to": currency})
assert missing.status_code == 422
malformed = client.get(
    "/convert", params={"from": currency, "to": currency, "amount": "1x"}
)
assert malformed.status_code == 422
unknown = client.get(
    "/convert", params={"from": currency, "to": "XXX", "amount": "1"}
)
assert unknown.status_code == 404
=== END AC convert-validation-and-missing-rate ===

## User Acceptance

- None.

## Guardrails

- Use `Decimal` for all arithmetic; never convert rates or amounts to floating point.
- Compute the result from the unrounded source rates, not the rounded response rate.
- Preserve the supplied amount string and use half-even rounding at the specified output boundaries.
- Do not access the database outside the generated persistence library.

## Currency code case

GET /convert accepts currency codes in any letter case. `from=usd&to=gbp` is
treated exactly as `from=USD&to=GBP`, and the response echoes the codes in upper case.

=== AC uat-convert-lowercase ===
Intent: Convert accepts lower-case codes and echoes them in upper case.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    for day, usd in (("2097-07-01", "2"), ("2097-07-02", "3"), ("2097-07-03", "4")):
        db.rates.upsert(date=day, currency="USD", rate=usd)
        db.rates.upsert(date=day, currency="GBP", rate="8")
client = web_client()

upper = client.get("/convert?from=USD&to=GBP&amount=1&date=2097-07-02").json()
lower = client.get("/convert?from=usd&to=gbp&amount=1&date=2097-07-02").json()
assert lower == upper
assert lower["from"] == "USD" and lower["to"] == "GBP"
=== END AC uat-convert-lowercase ===

## Integrated ticket TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert (4d1481ac-711d-4581-9c39-a8843034bd72, created 2026-11-17T13:47:55.839918+00:00)

> Integrated into this Blueprint by a direct edit at 2026-11-17T13:58:09.700129+00:00. Implement this change as part of this Blueprint. Its acceptance criteria are part of this Blueprint's acceptance.

```yaml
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
```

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

=== AC integrated-a21a724d-85a1-5d86-818d-4f3e7a322468 ===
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
=== END AC integrated-a21a724d-85a1-5d86-818d-4f3e7a322468 ===

## Acceptance Conditions

To be established during refit matching.

## Impact

Owner: FEATURE-API-Convert.md
