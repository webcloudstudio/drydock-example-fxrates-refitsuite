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
