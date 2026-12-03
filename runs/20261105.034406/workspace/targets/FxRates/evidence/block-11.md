# Evidence: Block 11 · Service (block-11)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 11968
- execution id: 20261125.033841.362Z-0ddd351b

## Stories built
- Rename the service (feature-api-health-stats-refit-002) [story]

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
- FEATURE-API-Health-Stats_refit_002.md#bb6f5b32-84de-5feb-acc6-d81635cf7849: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_002.md#bb6f5b32-84de-5feb-acc6-d81635cf7849: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: FEATURE-API-Health-Stats_refit_002.md (SP 422)
- context: FEATURE-API-Health-Stats.md (SP 1266)
- context: FEATURE-API-Health-Stats_refit_001.md (SP 399)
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
- GREEN (prepassed): 2eb42b16-e561-5e52-9f32-2db9f59d3f1d (FEATURE-API-Health-Stats_refit_001.md)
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
- RED: bb6f5b32-84de-5feb-acc6-d81635cf7849 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x740d12449a30>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "bb6f5b32-84de-5feb-acc6-d81635cf7849.py", line 4, in <module>
        assert client.get("/health?verbose=true").json() == {"status": "ok", "service": "fx-rates"}
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- FAIL: 2eb42b16-e561-5e52-9f32-2db9f59d3f1d (FEATURE-API-Health-Stats_refit_001.md)
  intent: Verbose health names the service fxrates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/27b2af09-864b-439c-8daa-0a9545a6e260/application/.venv/bin/python
  provisioning: not required
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x7b6fdc6440e0>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2eb42b16-e561-5e52-9f32-2db9f59d3f1d.py", line 4, in <module>
        assert client.get("/health?verbose=true").json() == {"status": "ok", "service": "fxrates"}
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- PASS: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/27b2af09-864b-439c-8daa-0a9545a6e260/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/27b2af09-864b-439c-8daa-0a9545a6e260/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/27b2af09-864b-439c-8daa-0a9545a6e260/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bb6f5b32-84de-5feb-acc6-d81635cf7849 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/27b2af09-864b-439c-8daa-0a9545a6e260/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The rename is a one-string change in `app_server/main.py`. The existing `tests/test_health_verbose.py` asserts the old name, so I'll update it to match. The refit_001 criterion `uat-health-service-a` also asserts `"fxrates"`, which this ticket supersedes. I'll leave that criterion alone and flag it.All 83 tests pass. Before reporting, I'll run the superseded refit_001 criterion body directly to confirm exactly what it does now.RESULT: SUCCESS

Renamed the health service from `fxrates` to `fx-rates` for the verbose response. The `sh bin/test.sh` suite passes (83 passed, exit 0), and the live `/health` output is now `{"status": "ok", "service": "fx-rates"}` with `verbose=true` and `{"status": "ok"}` without it.

FILES CHANGED:
- app_server/main.py
- tests/test_health_verbose.py

SUMMARY:
- `app_server/main.py`: the verbose health branch returns `"service": "fx-rates"`. The plain branch is unchanged.
- `tests/test_health_verbose.py`: the verbose test now expects `"fx-rates"`. It previously asserted the old name.
- Checks run: `sh bin/test.sh` → 83 passed, exit 0. I also called the health route directly through `web_client()`, which confirmed the output above. I did not run `sh sources/run.sh`, since the story is not the terminal story.
- The refit_002 criterion `uat-health-service-b` asserts the same two responses. Its behaviour is covered by the updated verbose test and the direct check above, not by running the criterion text itself.
- No Git operations were performed; the two edited files are uncommitted in the working tree.

BLOCKERS:
- Conflict with a superseded criterion: refit_001's `uat-health-service-a` asserts `"service": "fxrates"`. Refit_002 changes that value to `"fx-rates"`, so the two cannot both pass. I confirmed the 001 assertion now fails with `AssertionError`. I did not edit the criterion, since it is staged and protected. Please retire or amend `uat-health-service-a` for refit_002.

<blueprint-decisions>
[{"spec":"FEATURE-API-Health-Stats_refit_002.md","severity":"Material","subject":"Verbose health service name","decision":"Set the verbose /health service value to \"fx-rates\" as specified, and updated the existing verbose test to match. This makes the superseded refit_001 criterion uat-health-service-a (expecting \"fxrates\") fail. Is it acceptable to treat refit_002 as replacing that 001 expectation, or should the 001 criterion be amended or retired on replan?"}]
</blueprint-decisions>

AC_BROKEN: uat-health-service-a

FAILURE_DETAIL is not applicable because the step succeeded. The AC_BROKEN token is for the superseded refit_001 criterion `uat-health-service-a`. I ran its assertion after the change: the underlying command succeeded and the assertion failed because the service name is now `fx-rates`. The criterion's hand-typed expectation `"fxrates"` directly contradicts refit_002, so it cannot pass alongside this step.

RESULT: SUCCESS
