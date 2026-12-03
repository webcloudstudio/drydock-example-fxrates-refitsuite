# Strict dates for rates and convert

Both GET /rates/{date} and GET /convert accept an optional `strict=true` query
parameter. With it, a requested date that has no publication of its own returns 404 instead of
falling back to the latest earlier publication. Without it, both responses are unchanged.
`/rates/latest` and `/convert` without `date` ignore `strict`.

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
