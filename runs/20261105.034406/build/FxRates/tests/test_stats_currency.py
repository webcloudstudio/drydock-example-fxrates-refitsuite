"""Behavioral coverage for GET /stats?currency=... (FEATURE-API-Health-Stats refit 003)."""
from app_server.testing import web_client
from persistence.testing import committed_session

STATS_KEYS = {"dates", "rates", "first", "last"}


def _seed(rows):
    with committed_session() as db:
        for day, currency, rate in rows:
            db.rates.upsert(date=day, currency=currency, rate=rate)


def test_currency_stats_count_only_that_currency():
    _seed([
        ("2089-05-10", "SCA", "2"),
        ("2089-05-11", "SCA", "3"),
        ("2089-05-12", "SCA", "4"),
        ("2089-05-01", "SCB", "8"),
        ("2089-05-10", "SCB", "8"),
    ])
    body = web_client().get("/stats", params={"currency": "SCA"}).json()
    assert body["dates"] == 3
    assert body["rates"] == 3
    assert body["first"] == "2089-05-10"
    assert body["last"] == "2089-05-12"


def test_currency_stats_ignore_other_currencies_publication_dates():
    _seed([
        ("2089-06-01", "SCC", "1"),
        ("2089-06-09", "SCD", "1"),
    ])
    body = web_client().get("/stats", params={"currency": "SCC"}).json()
    assert body["dates"] == 1
    assert body["rates"] == 1
    assert body["first"] == "2089-06-01"
    assert body["last"] == "2089-06-01"


def test_currency_stats_for_unknown_currency_are_zero_with_null_bounds():
    body = web_client().get("/stats", params={"currency": "NOSUCH"}).json()
    assert body == {"dates": 0, "rates": 0, "first": None, "last": None}


def test_unfiltered_stats_keep_the_same_shape():
    _seed([("2089-07-01", "SCE", "1")])
    body = web_client().get("/stats").json()
    assert set(body) == STATS_KEYS
    assert body["rates"] >= body["dates"] >= 1


def test_unfiltered_stats_count_every_currency():
    _seed([
        ("2089-08-01", "SCF", "1"),
        ("2089-08-02", "SCG", "2"),
    ])
    everything = web_client().get("/stats").json()
    only_f = web_client().get("/stats", params={"currency": "SCF"}).json()
    only_g = web_client().get("/stats", params={"currency": "SCG"}).json()
    assert everything["rates"] >= only_f["rates"] + only_g["rates"]
    assert everything["last"] >= "2089-08-02"
