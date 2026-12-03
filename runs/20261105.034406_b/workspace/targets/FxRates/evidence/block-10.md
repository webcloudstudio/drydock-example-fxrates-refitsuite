# Evidence: Block 10 · Service (block-10)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 7373
- execution id: 20261117.135031.197Z-14d093b0

## Stories built
- Verbose health (feature-api-health-stats-refit-001) [story]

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

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: FEATURE-API-Health-Stats_refit_001.md (SP 260)
- context: FEATURE-API-Health-Stats.md (SP 826)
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
- RED: 05c9da62-71f1-5996-aeca-cfd76cd5626f (FEATURE-API-Health-Stats_refit_001.md)
  intent: Verbose health names the service fxrates; plain health is unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x7224d4205550>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "05c9da62-71f1-5996-aeca-cfd76cd5626f.py", line 4, in <module>
        assert client.get("/health?verbose=true").json() == {"status": "ok", "service": "fxrates"}
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  return code: 0
- GREEN (prepassed): 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  return code: 0
- GREEN (prepassed): db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  return code: 0

## Post-build programmatic acceptance
- PASS: 05c9da62-71f1-5996-aeca-cfd76cd5626f (FEATURE-API-Health-Stats_refit_001.md)
  intent: Verbose health names the service fxrates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/a0f7d8b9-27c9-4924-96c8-ca9773d491f5/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/a0f7d8b9-27c9-4924-96c8-ca9773d491f5/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/a0f7d8b9-27c9-4924-96c8-ca9773d491f5/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/a0f7d8b9-27c9-4924-96c8-ca9773d491f5/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py

SUMMARY:
Added optional `verbose=true` health response. Plain `/health` remains unchanged. Tests and terminal conformance pass: 53 pytest tests, 35/35 checks.

Python server change: restart required.

BLOCKERS:
- None
