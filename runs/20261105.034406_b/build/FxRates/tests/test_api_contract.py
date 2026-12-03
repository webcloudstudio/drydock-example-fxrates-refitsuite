"""HTTP status and parsed response contracts for the public API."""

from datetime import date, timedelta

from app_server.testing import web_client
from persistence.testing import committed_session


def _seed(date, currency, rate):
    with committed_session() as db:
        db.rates.upsert(date=date, currency=currency, rate=rate)


def test_health_verbose_includes_service_without_changing_plain_response():
    client = web_client()

    verbose = client.get("/health", params={"verbose": "true"})
    plain = client.get("/health")

    assert verbose.status_code == 200
    assert verbose.json() == {"status": "ok", "service": "fx-rates"}
    assert plain.status_code == 200
    assert plain.json() == {"status": "ok"}


def test_stats_and_latest_response_are_query_derived():
    _seed("2099-03-01", "TST", "1.2500")
    client = web_client()
    stats = client.get("/stats")
    assert stats.status_code == 200
    assert stats.json()["last"] >= "2099-03-01"
    latest = client.get("/rates/2099-03-01")
    assert latest.status_code == 200
    assert latest.json()["date"] == "2099-03-01"
    assert latest.json()["rates"]["TST"] == "1.2500"


def test_stats_currency_filter_counts_only_requested_currency():
    with committed_session() as db:
        for day in ("2097-07-01", "2097-07-02", "2097-07-03"):
            db.rates.upsert(date=day, currency="USD", rate="2")
            db.rates.upsert(date=day, currency="GBP", rate="8")

    client = web_client()
    filtered = client.get("/stats", params={"currency": "USD"})
    unfiltered = client.get("/stats")

    assert filtered.status_code == 200
    assert filtered.json()["dates"] == 3
    assert filtered.json()["rates"] == 3
    assert filtered.json()["first"] == "2097-07-01"
    assert filtered.json()["last"] == "2097-07-03"
    assert unfiltered.status_code == 200
    assert unfiltered.json()["rates"] >= 6


def test_history_desc_reverses_points_without_changing_summary():
    with committed_session() as db:
        for day, rate in (("2097-07-01", "2"), ("2097-07-02", "3"), ("2097-07-03", "4")):
            db.rates.upsert(date=day, currency="ORD", rate=rate)

    client = web_client()
    plain = client.get("/history/ORD", params={"start": "2097-07-01", "end": "2097-07-03"})
    descending = client.get("/history/ORD", params={"start": "2097-07-01", "end": "2097-07-03", "order": "desc"})
    explicit_ascending = client.get("/history/ORD", params={"start": "2097-07-01", "end": "2097-07-03", "order": "asc"})

    assert plain.status_code == 200
    assert descending.status_code == 200
    assert explicit_ascending.status_code == 200
    assert descending.json()["points"] == list(reversed(plain.json()["points"]))
    assert explicit_ascending.json() == plain.json()
    assert {key: descending.json()[key] for key in ("count", "min", "max", "mean")} == {
        key: plain.json()[key] for key in ("count", "min", "max", "mean")
    }


def test_history_rejects_invalid_order():
    _seed("2097-08-01", "ORDERR", "1")

    assert web_client().get("/history/ORDERR", params={"order": "sideways"}).status_code == 422


def test_rate_effective_date_before_first_publication_is_not_found():
    response = web_client().get("/rates/1900-01-01")
    assert response.status_code == 404


def test_rates_strict_date_requires_an_exact_publication():
    _seed("2097-03-03", "STR", "2")
    client = web_client()

    strict_missing = client.get("/rates/2097-03-04", params={"strict": "true"})
    assert strict_missing.status_code == 404

    strict_exact = client.get("/rates/2097-03-03", params={"strict": "true"})
    assert strict_exact.status_code == 200
    assert strict_exact.json()["date"] == "2097-03-03"

    fallback = client.get("/rates/2097-03-04")
    assert fallback.status_code == 200
    assert fallback.json()["date"] == "2097-03-03"


def test_convert_strict_date_requires_an_exact_publication():
    _seed("2097-03-05", "SFR", "2")
    _seed("2097-03-05", "SGB", "4")
    client = web_client()

    strict_missing = client.get(
        "/convert",
        params={"from": "SFR", "to": "SGB", "amount": "1", "date": "2097-03-06", "strict": "true"},
    )
    assert strict_missing.status_code == 404

    fallback = client.get(
        "/convert",
        params={"from": "SFR", "to": "SGB", "amount": "1", "date": "2097-03-06"},
    )
    assert fallback.status_code == 200
    assert fallback.json()["date"] == "2097-03-05"


def test_convert_normalizes_currency_codes_and_preserves_amount_text():
    _seed("2097-07-02", "USD", "3")
    _seed("2097-07-02", "GBP", "8")
    client = web_client()

    upper = client.get(
        "/convert",
        params={"from": "USD", "to": "GBP", "amount": "2.00", "date": "2097-07-02"},
    )
    lower = client.get(
        "/convert",
        params={"from": "usd", "to": "gbp", "amount": "2.00", "date": "2097-07-02"},
    )

    assert upper.status_code == 200
    assert lower.status_code == 200
    assert lower.json() == upper.json()
    assert lower.json()["from"] == "USD"
    assert lower.json()["to"] == "GBP"
    assert lower.json()["amount"] == "2.00"
    assert lower.json()["rate"] == "2.666667"
    assert lower.json()["result"] == "5.33"


def test_latest_rates_ignores_strict_query_parameter():
    _seed("9999-12-30", "SLT", "3")
    client = web_client()
    strict = client.get("/rates/latest", params={"strict": "true"})
    plain = client.get("/rates/latest")
    assert strict.status_code == 200
    assert plain.status_code == 200
    assert strict.json() == plain.json()


def test_convert_without_date_ignores_strict_query_parameter():
    _seed("9999-12-31", "SNT", "5")
    client = web_client()
    strict = client.get(
        "/convert",
        params={"from": "SNT", "to": "EUR", "amount": "1", "strict": "true"},
    )
    plain = client.get("/convert", params={"from": "SNT", "to": "EUR", "amount": "1"})
    assert strict.status_code == 200
    assert plain.status_code == 200
    assert strict.json() == plain.json()


def test_convert_requires_parameters_and_rejects_unknown_codes():
    client = web_client()
    assert client.get("/convert").status_code == 422
    assert client.get(
        "/convert", params={"from": "EUR", "to": "NOPE", "amount": "1"}
    ).status_code == 404
    assert client.get(
        "/convert", params={"from": "EUR", "to": "EUR", "amount": "-1"}
    ).status_code == 422


def test_history_empty_range_and_invalid_end_date():
    _seed("2099-04-01", "RNG", "2.00")
    client = web_client()
    empty = client.get("/history/RNG", params={"start": "2099-04-02"})
    assert empty.status_code == 200
    assert empty.json() == {
        "currency": "RNG", "base": "EUR", "count": 0,
        "min": None, "max": None, "mean": None, "points": [],
    }
    assert client.get("/history/RNG", params={"end": "bad"}).status_code == 422


def test_history_unknown_currency_is_not_found():
    assert web_client().get("/history/ZZQ").status_code == 404


def test_unbounded_history_returns_newest_100_points_in_ascending_order():
    first = date(2098, 1, 1)
    with committed_session() as db:
        for offset in range(101):
            db.rates.upsert(
                date=(first + timedelta(days=offset)).isoformat(),
                currency="CAP",
                rate="2",
            )

    response = web_client().get("/history/CAP")

    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 100
    assert len(body["points"]) == 100
    assert body["points"][0]["date"] == (first + timedelta(days=1)).isoformat()
    assert body["points"][-1]["date"] == (first + timedelta(days=100)).isoformat()


def test_currencies_prefix_filters_codes_and_unfiltered_response_remains_complete():
    with committed_session() as db:
        for currency in ("QQA", "QQB", "QXA"):
            db.rates.upsert(date="2096-01-02", currency=currency, rate="2")

    client = web_client()

    filtered = client.get("/currencies", params={"prefix": "QQ"})
    assert filtered.status_code == 200
    assert filtered.json() == {"base": "EUR", "currencies": ["QQA", "QQB"]}

    unfiltered = client.get("/currencies")
    assert unfiltered.status_code == 200
    currencies = unfiltered.json()
    assert currencies["base"] == "EUR"
    assert {"QQA", "QQB", "QXA"} <= set(currencies["currencies"])
    assert currencies["currencies"] == sorted(currencies["currencies"])


def test_rate_source_is_included_only_when_requested():
    _seed("2097-05-05", "SRC", "2")
    client = web_client()

    included = client.get("/rates/2097-05-05", params={"include": "source"})
    plain = client.get("/rates/2097-05-05")

    assert included.status_code == 200
    assert included.json()["sources"] == {"SRC": "ECB"}
    assert plain.status_code == 200
    assert "sources" not in plain.json()


def test_latest_rate_source_is_included_when_requested():
    _seed("2097-05-06", "LTS", "3")
    response = web_client().get("/rates/latest", params={"include": "source"})

    assert response.status_code == 200
    body = response.json()
    assert body["sources"] == {code: "ECB" for code in body["rates"]}
