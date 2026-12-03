# Evidence: Block 8 · Service (block-8)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 7565
- execution id: 20261117.134652.393Z-d6f61f99

## Stories built
- Filter currencies by prefix (ticket-001-filter-currencies-by-prefix) [story]

## Acceptance tooling authorization
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=httpx2; scope=test; authorization=existing Target environment
- changes/TICKET-001-Uat-Currencies-Prefix.md#9039a2ee-16ce-5bcc-8d4b-9184e5940f25: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-001-Uat-Currencies-Prefix.md#9039a2ee-16ce-5bcc-8d4b-9184e5940f25: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: changes/TICKET-001-Uat-Currencies-Prefix.md (SP 584)
- context: FEATURE-API-Currencies.md (SP 610)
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
- GREEN (prepassed): 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  return code: 0
- GREEN (prepassed): a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  return code: 0
- RED: 9039a2ee-16ce-5bcc-8d4b-9184e5940f25 (changes/TICKET-001-Uat-Currencies-Prefix.md)
  intent: The prefix query parameter filters the currency list; without it the list is unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'base': 'EUR', 'currencies': ['QQA', 'QQB', 'QXA']}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9039a2ee-16ce-5bcc-8d4b-9184e5940f25.py", line 10, in <module>
        assert body["currencies"] == ["QQA", "QQB"]
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/97c9e7ed-3610-4a46-8813-3bbe0dac690b/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/97c9e7ed-3610-4a46-8813-3bbe0dac690b/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9039a2ee-16ce-5bcc-8d4b-9184e5940f25 (changes/TICKET-001-Uat-Currencies-Prefix.md)
  intent: The prefix query parameter filters the currency list; without it the list is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/97c9e7ed-3610-4a46-8813-3bbe0dac690b/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Implemented optional `prefix` filtering for `GET /currencies`, preserving sorted unfiltered results and `base: EUR`.

Tests passed:

- `pytest -q tests/test_api_contract.py` — 7 passed
- `sh bin/test.sh` — 48 passed
- `sh sources/run.sh` — 35 passed

Restart required — Python server code changed.

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py

SUMMARY:
Added prefix filtering and regression coverage.

BLOCKERS:
- None
