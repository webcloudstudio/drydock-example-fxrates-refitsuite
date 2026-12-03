# Evidence: Block 10 · Service (block-10)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 11546
- execution id: 20261125.033804.568Z-4aa0400a

## Stories built
- Verbose health (feature-api-health-stats-refit-001) [story]

## Acceptance tooling authorization
- FEATURE-API-Health-Stats_refit_001.md#2eb42b16-e561-5e52-9f32-2db9f59d3f1d: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_001.md#2eb42b16-e561-5e52-9f32-2db9f59d3f1d: python-package=httpx2; scope=test; authorization=existing Target environment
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
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: FEATURE-API-Health-Stats_refit_001.md (SP 399)
- context: FEATURE-API-Health-Stats.md (SP 1266)
- context: ARCHITECTURE_compact.md (SP 271)
- context: DATABASE_compact.md (SP 304)
- stack: common_compact.md (SP 1653)
- stack: fastapi_compact.md (SP 1122)
- stack: sqlite_compact.md (SP 3835)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/main.py
- data/app.db-shm
- data/app.db-wal
- tests/test_health_verbose.py

## Pre-build acceptance observation
- RED: 2eb42b16-e561-5e52-9f32-2db9f59d3f1d (FEATURE-API-Health-Stats_refit_001.md)
  intent: Verbose health names the service fxrates; plain health is unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x775dc1505b50>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2eb42b16-e561-5e52-9f32-2db9f59d3f1d.py", line 4, in <module>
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
- PASS: 2eb42b16-e561-5e52-9f32-2db9f59d3f1d (FEATURE-API-Health-Stats_refit_001.md)
  intent: Verbose health names the service fxrates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/81d89240-c2c7-47b5-a6ae-033d6cfefe05/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/81d89240-c2c7-47b5-a6ae-033d6cfefe05/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/81d89240-c2c7-47b5-a6ae-033d6cfefe05/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/81d89240-c2c7-47b5-a6ae-033d6cfefe05/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the current application code.The health route is a one-liner, and `tests/test_service_block.py` already asserts the plain response. I'll check that test and the existing `strict` handling so the new parameter matches the codebase's conventions.The existing `strict` parameter treats only the literal `"true"` as enabled, so I'll follow that for `verbose`. I'll make the route change and add a dedicated test file.Now I'll run the project's declared test command, which is the full offline suite, along with the new AC's exact assertions.The suite passes (83 tests, including the three new ones). Next I'll run the declared acceptance criterion verbatim to confirm it passes.RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_health_verbose.py

SUMMARY:
- `GET /health` now accepts an optional `verbose` query parameter. Only the literal `verbose=true` returns `{"status": "ok", "service": "fxrates"}`. Any other value, or no parameter, returns the unchanged `{"status": "ok"}`. This matches how the existing `strict` parameter is parsed.
- Added `tests/test_health_verbose.py` with three tests: verbose response, plain response unchanged, and non-`true` values returning the plain response.

Checks run:
- `sh bin/test.sh` → 83 passed, exit 0 (includes the 3 new tests).
- Declared acceptance criterion `uat-health-service-a`, run verbatim against `web_client()` → PASS.

Not run: `sh sources/run.sh`. The Verification Protocol reserves it for the terminal story, so it is not part of this block.

Nothing was committed, and no files under `sources/` or the protected Drydock paths were touched.

<blueprint-decisions>
[{"spec":"FEATURE-API-Health-Stats_refit_001.md","severity":"Low","subject":"Accepted values for verbose","decision":"The spec names only verbose=true. I enabled the verbose response only for the exact string \"true\", matching the existing strict parameter. Values such as \"1\" or \"TRUE\" return the plain response. Is that acceptable?"}]
</blueprint-decisions>
