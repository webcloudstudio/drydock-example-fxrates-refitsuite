"""Behavioral coverage for the verbose health response (FEATURE-API-Health-Stats refit 001)."""
from app_server.testing import web_client


def test_verbose_health_names_the_service():
    response = web_client().get("/health", params={"verbose": "true"})
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "fx-rates"}


def test_plain_health_is_unchanged():
    response = web_client().get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_non_true_verbose_values_return_plain_health():
    client = web_client()
    for value in ("false", "1", "TRUE", ""):
        assert client.get("/health", params={"verbose": value}).json() == {"status": "ok"}
