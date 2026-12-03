"""Behavioral coverage for GET /history/{code}: bounds, summaries, and the default 100-point limit."""
from datetime import date, timedelta
from decimal import Decimal

from app_server.testing import web_client
from persistence.testing import committed_session


def _seed(currency: str, start: date, count: int, rate: str = "2") -> list[str]:
    dates = [(start + timedelta(days=n)).isoformat() for n in range(count)]
    with committed_session() as db:
        for day in dates:
            db.rates.upsert(date=day, currency=currency, rate=rate)
    return dates


def test_unbounded_history_returns_newest_hundred_points():
    dates = _seed("CAP", date(2097, 1, 1), 201)
    body = web_client().get("/history/CAP").json()
    assert body["count"] == 100
    assert len(body["points"]) == 100
    assert [point["date"] for point in body["points"]] == dates[-100:]


def test_unbounded_history_with_exactly_one_hundred_points_is_not_truncated():
    dates = _seed("EXA", date(2097, 1, 1), 100)
    body = web_client().get("/history/EXA").json()
    assert body["count"] == 100
    assert [point["date"] for point in body["points"]] == dates


def test_unbounded_history_summary_uses_only_returned_points():
    _seed("SUM", date(2096, 1, 1), 150, rate="1")
    with committed_session() as db:
        db.rates.upsert(date="2095-12-31", currency="SUM", rate="9999")
    body = web_client().get("/history/SUM").json()
    assert body["count"] == 100
    assert body["max"] == "1"
    assert body["mean"] == "1.000000"


def test_bounded_history_is_not_capped_at_one_hundred():
    dates = _seed("BND", date(2094, 1, 1), 150)
    body = web_client().get(
        "/history/BND", params={"start": dates[0], "end": dates[-1]}
    ).json()
    assert body["count"] == 150
    assert [point["date"] for point in body["points"]] == dates


def test_start_bound_alone_is_not_capped_at_one_hundred():
    dates = _seed("STA", date(2093, 1, 1), 150)
    body = web_client().get("/history/STA", params={"start": dates[0]}).json()
    assert body["count"] == 150
    assert len(body["points"]) == 150


def test_bounded_summary_mean_is_exact_half_even_to_six_places():
    with committed_session() as db:
        db.rates.upsert(date="2092-01-01", currency="MEA", rate="1")
        db.rates.upsert(date="2092-01-02", currency="MEA", rate="2")
        db.rates.upsert(date="2092-01-03", currency="MEA", rate="2")
    body = web_client().get(
        "/history/MEA", params={"start": "2092-01-01", "end": "2092-01-03"}
    ).json()
    expected = (Decimal("5") / Decimal("3")).quantize(Decimal("0.000001"))
    assert body["mean"] == f"{expected:.6f}"
    assert body["min"] == "1"
    assert body["max"] == "2"
