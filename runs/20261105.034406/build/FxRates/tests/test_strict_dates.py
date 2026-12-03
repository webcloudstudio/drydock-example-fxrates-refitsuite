"""Strict date resolution for GET /rates/{date} and GET /convert."""

from app_server.testing import web_client
from persistence.testing import committed_session

# Dates no other suite seeds; the shared store keeps committed rows across tests.
PUBLISHED = "2150-05-03"
MISSING = "2150-05-04"


def _seed():
    with committed_session() as db:
        db.rates.upsert(date=PUBLISHED, currency="SDU", rate="2.0")
        db.rates.upsert(date=PUBLISHED, currency="SDG", rate="4.50")


def _convert_url_params(date=None, strict=None):
    params = {"from": "SDU", "to": "SDG", "amount": "1"}
    if date is not None:
        params["date"] = date
    if strict is not None:
        params["strict"] = strict
    return params


# --- GET /rates/{date} ---

def test_rates_strict_refuses_date_without_its_own_publication():
    _seed()
    response = web_client().get(f"/rates/{MISSING}", params={"strict": "true"})
    assert response.status_code == 404


def test_rates_strict_returns_exact_publication_with_preserved_text():
    _seed()
    response = web_client().get(f"/rates/{PUBLISHED}", params={"strict": "true"})
    assert response.status_code == 200
    body = response.json()
    assert body["date"] == PUBLISHED
    assert body["requested"] == PUBLISHED
    assert body["base"] == "EUR"
    assert body["rates"]["SDG"] == "4.50"


def test_rates_without_strict_falls_back_to_earlier_publication():
    _seed()
    response = web_client().get(f"/rates/{MISSING}")
    assert response.status_code == 200
    assert response.json()["date"] == PUBLISHED


def test_rates_strict_false_falls_back_like_absent_strict():
    _seed()
    response = web_client().get(f"/rates/{MISSING}", params={"strict": "false"})
    assert response.status_code == 200
    assert response.json()["date"] == PUBLISHED


def test_rates_strict_keeps_not_found_before_first_publication():
    _seed()
    response = web_client().get("/rates/1900-01-01", params={"strict": "true"})
    assert response.status_code == 404


def test_rates_strict_malformed_date_is_unprocessable():
    _seed()
    response = web_client().get("/rates/2150-13-01", params={"strict": "true"})
    assert response.status_code == 422


def test_rates_latest_ignores_strict():
    _seed()
    response = web_client().get("/rates/latest", params={"strict": "true"})
    assert response.status_code == 200
    assert response.json()["requested"] == "latest"


# --- GET /convert ---

def test_convert_strict_refuses_date_without_its_own_publication():
    _seed()
    response = web_client().get(
        "/convert", params=_convert_url_params(date=MISSING, strict="true")
    )
    assert response.status_code == 404


def test_convert_strict_accepts_exact_publication():
    _seed()
    response = web_client().get(
        "/convert", params=_convert_url_params(date=PUBLISHED, strict="true")
    )
    assert response.status_code == 200
    body = response.json()
    assert body["date"] == PUBLISHED
    assert body["rate"] == "2.250000"
    assert body["result"] == "2.25"


def test_convert_without_strict_falls_back_to_earlier_publication():
    _seed()
    response = web_client().get(
        "/convert", params=_convert_url_params(date=MISSING)
    )
    assert response.status_code == 200
    assert response.json()["date"] == PUBLISHED


def test_convert_strict_false_falls_back_like_absent_strict():
    _seed()
    response = web_client().get(
        "/convert", params=_convert_url_params(date=MISSING, strict="false")
    )
    assert response.status_code == 200
    assert response.json()["date"] == PUBLISHED


def test_convert_strict_without_date_ignores_strict():
    _seed()
    # EUR has an implicit rate of 1, so this succeeds whenever any publication exists.
    client = web_client()
    latest = client.get("/rates/latest").json()["date"]
    response = client.get(
        "/convert",
        params={"from": "EUR", "to": "EUR", "amount": "1", "strict": "true"},
    )
    assert response.status_code == 200
    assert response.json()["date"] == latest
    assert response.json()["result"] == "1.00"


def test_convert_strict_malformed_date_is_unprocessable():
    _seed()
    response = web_client().get(
        "/convert", params=_convert_url_params(date="2150-02-30", strict="true")
    )
    assert response.status_code == 422
