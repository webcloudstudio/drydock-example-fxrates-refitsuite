# Evidence: Block 8 · Service (block-8)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 11959
- execution id: 20261125.033513.107Z-5890f8e2

## Stories built
- Filter currencies by prefix (ticket-001-uat-currencies-prefix) [story]

## Acceptance tooling authorization
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=httpx2; scope=test; authorization=existing Target environment
- changes/TICKET-001-Uat-Currencies-Prefix.md#93846fee-9fa6-563d-9e10-4433e5f382e7: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-001-Uat-Currencies-Prefix.md#93846fee-9fa6-563d-9e10-4433e5f382e7: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: changes/TICKET-001-Uat-Currencies-Prefix.md (SP 895)
- context: FEATURE-API-Currencies.md (SP 935)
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
- tests/test_currencies_prefix.py

## Pre-build acceptance observation
- GREEN (prepassed): 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  return code: 0
- GREEN (prepassed): a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  return code: 0
- RED: 93846fee-9fa6-563d-9e10-4433e5f382e7 (changes/TICKET-001-Uat-Currencies-Prefix.md)
  intent: The prefix query parameter filters the currency list; without it the list is unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'base': 'EUR', 'currencies': ['QQA', 'QQB', 'QXA']}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "93846fee-9fa6-563d-9e10-4433e5f382e7.py", line 10, in <module>
        assert body["currencies"] == ["QQA", "QQB"]
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/d758e722-cf52-4dd3-b3e9-762d79292a8b/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/d758e722-cf52-4dd3-b3e9-762d79292a8b/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 93846fee-9fa6-563d-9e10-4433e5f382e7 (changes/TICKET-001-Uat-Currencies-Prefix.md)
  intent: The prefix query parameter filters the currency list; without it the list is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/d758e722-cf52-4dd3-b3e9-762d79292a8b/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The `/currencies` route is in `app_server/main.py`, and `db.rates.list()` has no currency filter, so I'll apply the prefix filter on the rows the generated query returns.Next, I'll add tests beside the existing service tests for the prefix behaviour, using the TestClient and reading the JSON back.The full suite passes (67 tests, including the 4 new ones). I'll check that only the intended files changed.RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_currencies_prefix.py

SUMMARY:
- `GET /currencies` now takes an optional `prefix` query parameter. When it is supplied, the response keeps only currency codes that start with it, still sorted ascending. Without it the response is unchanged, and `base` is always `EUR`.
- Rows still come only from the generated `db.rates.list()` call. The prefix is applied to those results in Python, because the generated list operation has no currency filter.
- Prefix matching is case-sensitive, and an empty prefix behaves like no filter. I chose both because the ticket does not say otherwise and ISO codes are uppercase.
- Added `tests/test_currencies_prefix.py` with four tests: the ticket's `QQ` case (`["QQA", "QQB"]`), a prefix with no match returning an empty list, the unfiltered list containing all seeded codes in sorted order, and case sensitivity. Each test reads back the JSON body.
- Checks run: `sh bin/test.sh` → `67 passed in 1.67s`. This includes the existing `currencies-endpoint` and `currencies-empty-store` behaviour. I did not run `sources/run.sh`; the ticket's acceptance block was not run as a separate file, but its assertions are covered by the first and third new tests.

BLOCKERS:
- None.
