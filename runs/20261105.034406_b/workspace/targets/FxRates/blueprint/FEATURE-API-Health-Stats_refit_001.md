---
drydock_blueprint_id: 45402631-acbf-4d88-a7bb-a88d9a9566c6
drydock_core_id: 4788fa59-d332-4ee2-b8e6-4fdb7bc67b38
drydock_request_id: 0b6c3a52-6f0e-4a8e-9d43-2a7b1f5e9c01
---
# REFIT: FEATURE-API-Health-Stats 001 — Verbose health

| Field | Value |
|-------|-------|
| Blueprint | FEATURE-API-Health-Stats.md |
| Parent | FEATURE-API-Health-Stats.md |

This ticket amends `FEATURE-API-Health-Stats.md`.

Change GET /health: accept an optional `verbose=true` query parameter. With it the
response is exactly `{"status": "ok", "service": "fxrates"}`. Without it the response is
unchanged.

=== AC uat-health-service-a ===
Intent: Verbose health names the service fxrates; plain health is unchanged.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
assert client.get("/health?verbose=true").json() == {"status": "ok", "service": "fxrates"}
assert client.get("/health").json() == {"status": "ok"}
=== END AC uat-health-service-a ===
