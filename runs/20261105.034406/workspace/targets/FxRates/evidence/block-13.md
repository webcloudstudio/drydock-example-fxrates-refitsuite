# Evidence: Block 13 · Service (block-13)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 16053
- execution id: 20261125.034403.347Z-62d3063a

## Stories built
- Stats per currency (feature-api-health-stats-refit-003) [story]
- History order (ticket-006-uat-history-order) [story]

## Acceptance tooling authorization
- changes/TICKET-006-Uat-History-Order.md#65e6dbc3-0abf-519f-ae5f-45cfab6920e9: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-006-Uat-History-Order.md#65e6dbc3-0abf-519f-ae5f-45cfab6920e9: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_003.md#a3e72ad3-964a-57f8-a4aa-dd390525ddd7: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_003.md#a3e72ad3-964a-57f8-a4aa-dd390525ddd7: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#c874874c-c77f-5efe-81d8-ac351ff500f6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#c874874c-c77f-5efe-81d8-ac351ff500f6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_002.md#bb6f5b32-84de-5feb-acc6-d81635cf7849: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats_refit_002.md#bb6f5b32-84de-5feb-acc6-d81635cf7849: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: FEATURE-API-Health-Stats_refit_003.md (SP 527)
- context: FEATURE-API-Health-Stats.md (SP 1266)
- context: FEATURE-API-Health-Stats_refit_001.md (SP 399)
- context: FEATURE-API-Health-Stats_refit_002.md (SP 422)
- context: ARCHITECTURE_compact.md (SP 271)
- context: DATABASE_compact.md (SP 304)
- stack: common_compact.md (SP 1653)
- stack: fastapi_compact.md (SP 1122)
- stack: sqlite_compact.md (SP 3835)
- implements: changes/TICKET-006-Uat-History-Order.md (SP 928)
- context: FEATURE-API-History.md (SP 2141)

## Build directory changes
- app_server/main.py
- data/app.db-shm
- data/app.db-wal
- tests/test_history_order.py
- tests/test_stats_currency.py

## Pre-build acceptance observation
- RED: 65e6dbc3-0abf-519f-ae5f-45cfab6920e9 (changes/TICKET-006-Uat-History-Order.md)
  intent: History order=desc returns the same points newest first.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      desc = {'currency': 'USD', 'base': 'EUR', 'count': 3, 'min': '2', 'max': '4', 'mean': '3.000000', 'points': [{'date': '2097-07-01', 'rate': '2'}, {'date': '2097-07-02', 'rate': '3'}, {'date': '2097-07-03', 'rate': '4'}]}
      plain = {'currency': 'USD', 'base': 'EUR', 'count': 3, 'min': '2', 'max': '4', 'mean': '3.000000', 'points': [{'date': '2097-07-01', 'rate': '2'}, {'date': '2097-07-02', 'rate': '3'}, {'date': '2097-07-03', 'rate': '4'}]}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "65e6dbc3-0abf-519f-ae5f-45cfab6920e9.py", line 12, in <module>
        assert desc["points"] == list(reversed(plain["points"]))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
- RED: a3e72ad3-964a-57f8-a4aa-dd390525ddd7 (FEATURE-API-Health-Stats_refit_003.md)
  intent: Stats for one currency count only that currency's rates.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'dates': 3, 'rates': 6, 'first': '2097-07-01', 'last': '2097-07-03'}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a3e72ad3-964a-57f8-a4aa-dd390525ddd7.py", line 11, in <module>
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
- GREEN (prepassed): bb6f5b32-84de-5feb-acc6-d81635cf7849 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  return code: 0

## Post-build programmatic acceptance
- PASS: 65e6dbc3-0abf-519f-ae5f-45cfab6920e9 (changes/TICKET-006-Uat-History-Order.md)
  intent: History order=desc returns the same points newest first.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a3e72ad3-964a-57f8-a4aa-dd390525ddd7 (FEATURE-API-Health-Stats_refit_003.md)
  intent: Stats for one currency count only that currency's rates.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f8f78590-20e1-5eff-9af5-be7950bc494b (FEATURE-API-History.md)
  intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 34b66b3a-4b9a-5288-8e7d-50bb446b3b9c (FEATURE-API-History.md)
  intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 35f32569-dd92-5888-b737-0c4fecf5e524 (FEATURE-API-History.md)
  intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c874874c-c77f-5efe-81d8-ac351ff500f6 (FEATURE-API-History.md)
  intent: Unbounded currency history returns the newest 100 points when more are available.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bb6f5b32-84de-5feb-acc6-d81635cf7849 (FEATURE-API-Health-Stats_refit_002.md)
  intent: Verbose health names the service fx-rates; plain health is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the current application code.The app already has a `verbose` health change and a `/history` route with the default-100 limit. Next I'll check the persistence `list` signature, the loader's DSN helper, and the baseline test state.Baseline is 100 passing. Now I'll confirm how `list` applies its optional filters before using it for the currency stats.`list(currency=...)` filters on the supplied input, so I can reuse the declared operation. I'll make both changes in `app_server/main.py`: an optional `currency` filter on `/stats`, and an `order` parameter on `/history`. For `order=desc` I'll compute the summary from the ascending point set and only reverse the returned list, so `count`/`min`/`max`/`mean` cannot change with order.Now the tests. Each seeds currency codes it owns and asserts on values read back through the HTTP interface.Running the full suite now, including the two new test files and the existing ones.All 112 pass. Since the declared acceptance assertions are the fixed gate, I'll also run their text from the blueprint directly, in a scratch file outside the app directory.Both stories are implemented, and the full suite passes (112 tests). I did not commit anything.

**Stats per currency (refit 003):** `GET /stats` accepts an optional `currency` query. With it, `dates`, `rates`, `first` and `last` count only that currency's rows. Without it, the response is unchanged.

**History order (ticket 006):** `GET /history/{code}` accepts `order=asc|desc`.
- `desc` returns the same points as the request would otherwise return, newest first. Bounds, the newest-100 default, and the empty-range and 404 rules all apply before ordering.
- `count`, `min`, `max` and `mean` are computed from the ascending point set before the list is reversed, so they cannot change with `order`.
- Any other value returns 422.

**Choices I made where the spec was silent:**
- The `currency` filter is an exact, case-sensitive match, the same as the existing `/history` route. An unknown currency returns zero counts and null bounds, the same as an empty store.
- The `order` check runs before the 404 currency check, so `order=bogus` on an unknown currency gives 422.

**Checks run:**
- `.venv/bin/python -m pytest -q` on the two new test files: 12 passed.
- `sh bin/test.sh` (full suite): 112 passed, exit 0.
- The blueprint's `uat-stats-currency` and `uat-history-order` assertions, run directly against the app: both pass.
- `sh sources/run.sh` was not run, because it is the terminal story and is not part of this block.

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_stats_currency.py
- tests/test_history_order.py

SUMMARY:
Added an optional `currency` filter to `GET /stats`, scoping `dates`, `rates`, `first` and `last` to one currency, and added `order=asc|desc` to `GET /history/{code}`, with `desc` returning the same points newest first and summaries computed before ordering. Added 12 tests covering the filter, default and explicit ordering, the newest-100 limit with `desc`, empty and unknown-currency cases, and 422 for invalid order values. Full suite passes (112 tests).

<blueprint-decisions>
[{"spec":"FEATURE-API-Health-Stats_refit_003.md","severity":"Low","subject":"Currency filter matching and unknown-currency response","decision":"Options were case-insensitive matching (as /convert uppercases its codes) or exact matching (as /history does). I implemented exact matching, so ?currency=usd returns zeros; an unknown currency returns dates=0, rates=0, first=null, last=null, matching the empty-store shape. Is that acceptable, or should it uppercase the code?"}]
</blueprint-decisions>
