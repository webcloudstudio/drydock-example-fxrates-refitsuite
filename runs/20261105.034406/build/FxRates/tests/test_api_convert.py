"""Behavioral coverage for GET /convert: case handling, exact decimal results, and error paths."""

from decimal import Decimal, ROUND_HALF_EVEN

from app_server.testing import web_client
from persistence.testing import committed_session

DAY = "2097-07-02"


def _seed_pair():
    with committed_session() as db:
        db.rates.upsert(date=DAY, currency="USD", rate="2")
        db.rates.upsert(date=DAY, currency="GBP", rate="8")


def test_lowercase_codes_match_uppercase_and_echo_upper():
    _seed_pair()
    client = web_client()
    upper = client.get("/convert?from=USD&to=GBP&amount=1&date=" + DAY)
    lower = client.get("/convert?from=usd&to=gbp&amount=1&date=" + DAY)
    assert upper.status_code == 200
    assert lower.status_code == 200
    assert lower.json() == upper.json()
    assert lower.json()["from"] == "USD"
    assert lower.json()["to"] == "GBP"


def test_mixed_case_eur_is_the_implicit_base():
    _seed_pair()
    body = web_client().get(
        "/convert", params={"from": "eur", "to": "usd", "amount": "3", "date": DAY}
    ).json()
    assert body["from"] == "EUR"
    assert body["to"] == "USD"
    assert body["rate"] == "2.000000"
    assert body["result"] == "6.00"


def test_result_uses_unrounded_source_rates_and_half_even():
    with committed_session() as db:
        db.rates.upsert(date=DAY, currency="AAQ", rate="3")
        db.rates.upsert(date=DAY, currency="BBQ", rate="2")
    body = web_client().get(
        "/convert", params={"from": "AAQ", "to": "BBQ", "amount": "1", "date": DAY}
    ).json()
    expected_rate = (Decimal("2") / Decimal("3")).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
    expected_result = (Decimal("1") * Decimal("2") / Decimal("3")).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    assert body["rate"] == f"{expected_rate:.6f}"
    assert body["result"] == f"{expected_result:.2f}"


def test_amount_text_is_echoed_unchanged():
    _seed_pair()
    body = web_client().get(
        "/convert", params={"from": "USD", "to": "GBP", "amount": "007.50", "date": DAY}
    ).json()
    assert body["amount"] == "007.50"
    assert body["result"] == "30.00"


def test_missing_amount_is_unprocessable():
    _seed_pair()
    assert web_client().get("/convert", params={"from": "USD", "to": "GBP"}).status_code == 422


def test_malformed_amounts_are_unprocessable():
    _seed_pair()
    client = web_client()
    for amount in ("1x", "-1", ".5", "1.", "1e3", ""):
        response = client.get(
            "/convert", params={"from": "USD", "to": "GBP", "amount": amount, "date": DAY}
        )
        assert response.status_code == 422, amount


def test_unavailable_currency_is_not_found():
    _seed_pair()
    response = web_client().get(
        "/convert", params={"from": "USD", "to": "NOPE", "amount": "1", "date": DAY}
    )
    assert response.status_code == 404


def test_malformed_date_is_unprocessable():
    _seed_pair()
    response = web_client().get(
        "/convert", params={"from": "USD", "to": "GBP", "amount": "1", "date": "2097-02-30"}
    )
    assert response.status_code == 422
