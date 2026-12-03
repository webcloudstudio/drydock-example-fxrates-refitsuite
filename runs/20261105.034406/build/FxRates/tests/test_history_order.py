"""Behavioral coverage for GET /history/{code}?order=asc|desc (TICKET-006 history order)."""
from datetime import date, timedelta

from app_server.testing import web_client
from persistence.testing import committed_session

SUMMARY_KEYS = ("count", "min", "max", "mean")


def _seed(currency, rows):
    with committed_session() as db:
        for day, rate in rows:
            db.rates.upsert(date=day, currency=currency, rate=rate)


def test_desc_returns_same_points_newest_first():
    _seed("HOA", [("2087-01-01", "2"), ("2087-01-02", "3"), ("2087-01-03", "4")])
    client = web_client()
    plain = client.get("/history/HOA", params={"start": "2087-01-01", "end": "2087-01-03"}).json()
    desc = client.get(
        "/history/HOA", params={"start": "2087-01-01", "end": "2087-01-03", "order": "desc"}
    ).json()
    assert [p["date"] for p in desc["points"]] == ["2087-01-03", "2087-01-02", "2087-01-01"]
    assert desc["points"] == list(reversed(plain["points"]))


def test_asc_and_omitted_order_are_identical_and_ascending():
    _seed("HOB", [("2087-02-01", "1"), ("2087-02-02", "2")])
    client = web_client()
    plain = client.get("/history/HOB").json()
    asc = client.get("/history/HOB", params={"order": "asc"}).json()
    assert asc == plain
    assert [p["date"] for p in asc["points"]] == ["2087-02-01", "2087-02-02"]


def test_summaries_are_identical_regardless_of_order():
    _seed("HOC", [("2087-03-01", "1.10"), ("2087-03-02", "2.0"), ("2087-03-03", "1.10"), ("2087-03-04", "2.7")])
    client = web_client()
    params = {"start": "2087-03-01", "end": "2087-03-04"}
    plain = client.get("/history/HOC", params=params).json()
    desc = client.get("/history/HOC", params={**params, "order": "desc"}).json()
    assert {k: desc[k] for k in SUMMARY_KEYS} == {k: plain[k] for k in SUMMARY_KEYS}
    assert plain["min"] == "1.10"
    assert plain["max"] == "2.7"


def test_desc_with_default_limit_returns_newest_hundred_newest_first():
    start = date(2086, 1, 1)
    dates = [(start + timedelta(days=n)).isoformat() for n in range(120)]
    _seed("HOD", [(day, "5") for day in dates])
    body = web_client().get("/history/HOD", params={"order": "desc"}).json()
    assert body["count"] == 100
    assert [p["date"] for p in body["points"]] == list(reversed(dates[-100:]))


def test_desc_empty_range_returns_empty_shape_not_not_found():
    _seed("HOE", [("2087-04-01", "1.2")])
    body = web_client().get(
        "/history/HOE", params={"start": "2087-05-01", "order": "desc"}
    )
    assert body.status_code == 200
    assert body.json() == {
        "currency": "HOE", "base": "EUR", "count": 0,
        "min": None, "max": None, "mean": None, "points": [],
    }


def test_unknown_currency_with_desc_is_not_found():
    assert web_client().get("/history/NOHX", params={"order": "desc"}).status_code == 404


def test_unsupported_order_values_are_unprocessable():
    _seed("HOF", [("2087-06-01", "1")])
    client = web_client()
    for value in ("DESC", "ascending", "", "up"):
        assert client.get("/history/HOF", params={"order": value}).status_code == 422
