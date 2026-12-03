"""Behavioral coverage for the optional prefix filter on GET /currencies."""
from app_server.testing import web_client
from persistence.testing import committed_session


def _seed(codes):
    with committed_session() as db:
        for code in codes:
            db.rates.upsert(date="2096-01-02", currency=code, rate="2")


def test_prefix_returns_only_matching_currencies_ascending():
    _seed(["QQA", "QQB", "QXA"])
    body = web_client().get("/currencies", params={"prefix": "QQ"}).json()
    assert body["base"] == "EUR"
    assert body["currencies"] == ["QQA", "QQB"]


def test_prefix_with_no_match_returns_empty_list():
    _seed(["QQA"])
    response = web_client().get("/currencies", params={"prefix": "NOPE"})
    assert response.status_code == 200
    assert response.json() == {"base": "EUR", "currencies": []}


def test_absent_prefix_returns_full_sorted_list():
    _seed(["QQA", "QQB", "QXA"])
    everything = web_client().get("/currencies").json()["currencies"]
    assert {"QQA", "QQB", "QXA"} <= set(everything)
    assert everything == sorted(everything)


def test_prefix_is_case_sensitive_and_matches_whole_code_start():
    _seed(["QQA", "QXA"])
    body = web_client().get("/currencies", params={"prefix": "qq"}).json()
    assert body["currencies"] == []
    body = web_client().get("/currencies", params={"prefix": "QQA"}).json()
    assert "QQA" in body["currencies"] and "QXA" not in body["currencies"]
