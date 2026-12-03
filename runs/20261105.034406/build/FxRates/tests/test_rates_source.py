"""Optional include=source on GET /rates/{date} and GET /rates/latest."""

from app_server.testing import web_client
from persistence.testing import committed_session

# A date no other suite seeds; the shared store keeps committed rows across tests.
PUBLICATION = "2151-06-10"
CODES = ("SRC", "SRD")


def _seed():
    with committed_session() as db:
        db.rates.upsert(date=PUBLICATION, currency="SRC", rate="1.25")
        db.rates.upsert(date=PUBLICATION, currency="SRD", rate="9.5")


def _stored_source(date, code):
    with committed_session() as db:
        row = db.rates.get(date=date, currency=code)
        assert row is not None
        return row.source


def test_dated_rates_with_include_source_report_each_stored_source():
    _seed()
    body = web_client().get(f"/rates/{PUBLICATION}", params={"include": "source"}).json()
    assert body["date"] == PUBLICATION
    assert set(body["sources"]) == set(body["rates"]) == set(CODES)
    for code in CODES:
        assert body["sources"][code] == _stored_source(PUBLICATION, code)


def test_dated_rates_with_include_source_report_ecb_for_loaded_rates():
    _seed()
    body = web_client().get(f"/rates/{PUBLICATION}", params={"include": "source"}).json()
    assert body["sources"] == {code: "ECB" for code in body["rates"]}


def test_dated_rates_without_include_omit_sources_key():
    _seed()
    body = web_client().get(f"/rates/{PUBLICATION}").json()
    assert "sources" not in body
    assert body["rates"]["SRC"] == "1.25"
    assert body["rates"]["SRD"] == "9.5"


def test_dated_rates_with_unrecognised_include_value_omit_sources_key():
    _seed()
    body = web_client().get(f"/rates/{PUBLICATION}", params={"include": "rates"}).json()
    assert "sources" not in body


def test_dated_rates_with_include_source_keep_requested_and_effective_dates():
    _seed()
    requested = "2151-06-12"
    body = web_client().get(f"/rates/{requested}", params={"include": "source"}).json()
    assert body["requested"] == requested
    assert body["date"] == PUBLICATION
    assert body["base"] == "EUR"
    assert body["sources"] == {code: "ECB" for code in body["rates"]}


def test_dated_rates_with_include_source_still_return_404_before_first_publication():
    response = web_client().get("/rates/1900-01-01", params={"include": "source"})
    assert response.status_code == 404


def test_dated_rates_with_include_source_still_return_422_for_malformed_date():
    response = web_client().get("/rates/2151-13-01", params={"include": "source"})
    assert response.status_code == 422


def test_latest_rates_with_include_source_report_sources_for_each_rate():
    _seed()
    body = web_client().get("/rates/latest", params={"include": "source"}).json()
    assert body["requested"] == "latest"
    assert body["base"] == "EUR"
    assert set(body["sources"]) == set(body["rates"])
    assert body["sources"] == {code: "ECB" for code in body["rates"]}


def test_latest_rates_without_include_omit_sources_key():
    _seed()
    body = web_client().get("/rates/latest").json()
    assert "sources" not in body
    assert body["requested"] == "latest"
