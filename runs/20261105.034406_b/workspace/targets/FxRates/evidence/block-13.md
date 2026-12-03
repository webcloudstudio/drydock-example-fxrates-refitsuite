# Evidence: Block 13 · Service (block-13)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 10117
- execution id: 20261117.135943.262Z-4c62384b

## Stories built
- Stats per currency (feature-api-health-stats-refit-003) [story]
- History order (ticket-006-history-order) [story]

## Acceptance tooling authorization
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_003.md#a72dc622-22b7-5333-8202-f9d382c3828c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_003.md#a72dc622-22b7-5333-8202-f9d382c3828c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#c874874c-c77f-5efe-81d8-ac351ff500f6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#c874874c-c77f-5efe-81d8-ac351ff500f6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_002.md#e541d4e0-85bf-5e82-9c2d-32b806a59a71: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_002.md#e541d4e0-85bf-5e82-9c2d-32b806a59a71: python-package=httpx2; scope=test; authorization=existing Target environment
- changes/TICKET-006-Uat-History-Order.md#acf990e7-d415-5a5f-ba4a-44ae185fe0f2: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-006-Uat-History-Order.md#acf990e7-d415-5a5f-ba4a-44ae185fe0f2: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: FEATURE-API-Health-Stats_refit_003.md (SP 344)
- context: FEATURE-API-Health-Stats.md (SP 826)
- context: FEATURE-API-Health-Stats_refit_001.md (SP 260)
- context: FEATURE-API-Health-Stats_refit_002.md (SP 276)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)
- stack: fastapi_compact.md (SP 732)
- stack: sqlite_compact.md (SP 2502)
- implements: changes/TICKET-006-Uat-History-Order.md (SP 606)
- context: FEATURE-API-History.md (SP 1397)

## Build directory changes
- app_server/main.py
- data/app.db-shm
- data/app.db-wal
- tests/test_api_contract.py

## Pre-build acceptance observation
- GREEN (prepassed): e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  return code: 0
- GREEN (prepassed): 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  return code: 0
- GREEN (prepassed): db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  return code: 0
- RED: a72dc622-22b7-5333-8202-f9d382c3828c (FEATURE-API-Health-Stats_refit_003.md)
  intent: Stats for one currency count only that currency's rates.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'dates': 3, 'rates': 6, 'first': '2097-07-01', 'last': '2097-07-03'}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a72dc622-22b7-5333-8202-f9d382c3828c.py", line 11, in <module>
        assert body["rates"] <= body["dates"]
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): f8f78590-20e1-5eff-9af5-be7950bc494b (FEATURE-API-History.md)
  intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
  return code: 0
- GREEN (prepassed): 34b66b3a-4b9a-5288-8e7d-50bb446b3b9c (FEATURE-API-History.md)
  intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
  return code: 0
- GREEN (prepassed): 35f32569-dd92-5888-b737-0c4fecf5e524 (FEATURE-API-History.md)
  intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
  return code: 0
- GREEN (prepassed): c874874c-c77f-5efe-81d8-ac351ff500f6 (FEATURE-API-History.md)
  intent: Unbounded currency history returns the newest 100 points when more are available.
  return code: 0
- GREEN (prepassed): e541d4e0-85bf-5e82-9c2d-32b806a59a71 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  return code: 0
- RED: acf990e7-d415-5a5f-ba4a-44ae185fe0f2 (changes/TICKET-006-Uat-History-Order.md)
  intent: History order=desc returns the same points newest first.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      desc = {'currency': 'USD', 'base': 'EUR', 'count': 3, 'min': '2', 'max': '4', 'mean': '3.000000', 'points': [{'date': '2097-07-01', 'rate': '2'}, {'date': '2097-07-02', 'rate': '3'}, {'date': '2097-07-03', 'rate': '4'}]}
      plain = {'currency': 'USD', 'base': 'EUR', 'count': 3, 'min': '2', 'max': '4', 'mean': '3.000000', 'points': [{'date': '2097-07-01', 'rate': '2'}, {'date': '2097-07-02', 'rate': '3'}, {'date': '2097-07-03', 'rate': '4'}]}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "acf990e7-d415-5a5f-ba4a-44ae185fe0f2.py", line 12, in <module>
        assert desc["points"] == list(reversed(plain["points"]))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a72dc622-22b7-5333-8202-f9d382c3828c (FEATURE-API-Health-Stats_refit_003.md)
  intent: Stats for one currency count only that currency's rates.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f8f78590-20e1-5eff-9af5-be7950bc494b (FEATURE-API-History.md)
  intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 34b66b3a-4b9a-5288-8e7d-50bb446b3b9c (FEATURE-API-History.md)
  intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 35f32569-dd92-5888-b737-0c4fecf5e524 (FEATURE-API-History.md)
  intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c874874c-c77f-5efe-81d8-ac351ff500f6 (FEATURE-API-History.md)
  intent: Unbounded currency history returns the newest 100 points when more are available.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e541d4e0-85bf-5e82-9c2d-32b806a59a71 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: acf990e7-d415-5a5f-ba4a-44ae185fe0f2 (changes/TICKET-006-Uat-History-Order.md)
  intent: History order=desc returns the same points newest first.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Implemented both stories.

Tests:
- `pytest -q tests/test_api_contract.py` — 18 passed
- `sh bin/test.sh` — 59 passed
- `git diff --check` — passed

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py

SUMMARY:
Added currency-filtered `/stats` and validated `/history` ordering with `asc`/`desc`, preserving summary statistics.

BLOCKERS:
- None
