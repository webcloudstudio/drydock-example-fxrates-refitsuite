---
drydock_blueprint_id: f2e8a545-f0e1-4035-bda3-59f5c8822a9c
drydock_core_id: 4788fa59-d332-4ee2-b8e6-4fdb7bc67b38
drydock_request_id: 0b6c3a52-6f0e-4a8e-9d43-2a7b1f5e9c02
---
# REFIT: FEATURE-API-Health-Stats 002 — Rename the service

| Field | Value |
|-------|-------|
| Blueprint | FEATURE-API-Health-Stats.md |
| Parent | FEATURE-API-Health-Stats_refit_001.md |

This ticket amends `FEATURE-API-Health-Stats.md` and `FEATURE-API-Health-Stats_refit_001.md`.

Change GET /health: accept an optional `verbose=true` query parameter. With it the
response is exactly `{"status": "ok", "service": "fx-rates"}`. Without it the response is
unchanged.

=== AC uat-health-service-b ===
Intent: Verbose health names the service fx-rates; plain health is unchanged.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
assert client.get("/health?verbose=true").json() == {"status": "ok", "service": "fx-rates"}
assert client.get("/health").json() == {"status": "ok"}
=== END AC uat-health-service-b ===
