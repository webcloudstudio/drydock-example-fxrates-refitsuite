# Evidence: Block 11 · Service (block-11)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 7649
- execution id: 20261117.135131.320Z-8d237a0b

## Stories built
- Rename the service (feature-api-health-stats-refit-002) [story]

## Acceptance tooling authorization
- FEATURE-API-Health-Stats_refit_001.md#05c9da62-71f1-5996-aeca-cfd76cd5626f: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_001.md#05c9da62-71f1-5996-aeca-cfd76cd5626f: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_002.md#e541d4e0-85bf-5e82-9c2d-32b806a59a71: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_002.md#e541d4e0-85bf-5e82-9c2d-32b806a59a71: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: FEATURE-API-Health-Stats_refit_002.md (SP 276)
- context: FEATURE-API-Health-Stats.md (SP 826)
- context: FEATURE-API-Health-Stats_refit_001.md (SP 260)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)
- stack: fastapi_compact.md (SP 732)
- stack: sqlite_compact.md (SP 2502)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/main.py
- data/app.db-shm
- data/app.db-wal
- tests/test_api_contract.py

## Pre-build acceptance observation
- GREEN (prepassed): 05c9da62-71f1-5996-aeca-cfd76cd5626f (FEATURE-API-Health-Stats_refit_001.md)
  intent: Verbose health names the service fxrates; plain health is unchanged.
  return code: 0
- GREEN (prepassed): e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  return code: 0
- GREEN (prepassed): 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  return code: 0
- GREEN (prepassed): db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  return code: 0
- RED: e541d4e0-85bf-5e82-9c2d-32b806a59a71 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x7d56c78494f0>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e541d4e0-85bf-5e82-9c2d-32b806a59a71.py", line 4, in <module>
        assert client.get("/health?verbose=true").json() == {"status": "ok", "service": "fx-rates"}
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- FAIL: 05c9da62-71f1-5996-aeca-cfd76cd5626f (FEATURE-API-Health-Stats_refit_001.md)
  intent: Verbose health names the service fxrates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/017f8612-e13c-4fe5-9dec-439d5901ba78/application/.venv/bin/python
  provisioning: not required
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x75b195445970>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "05c9da62-71f1-5996-aeca-cfd76cd5626f.py", line 4, in <module>
        assert client.get("/health?verbose=true").json() == {"status": "ok", "service": "fxrates"}
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- PASS: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/017f8612-e13c-4fe5-9dec-439d5901ba78/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/017f8612-e13c-4fe5-9dec-439d5901ba78/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/017f8612-e13c-4fe5-9dec-439d5901ba78/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e541d4e0-85bf-5e82-9c2d-32b806a59a71 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/017f8612-e13c-4fe5-9dec-439d5901ba78/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Implemented the service rename: verbose `/health` now returns `"service": "fx-rates"` while plain health is unchanged.

Checks passed:

- Focused tests: 6 passed
- `sh bin/test.sh`: 53 passed
- `sh sources/run.sh`: 35 passed

Restart required — Python server code changed.

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py

SUMMARY:
Updated verbose health service name and regression test.

BLOCKERS:
- None
