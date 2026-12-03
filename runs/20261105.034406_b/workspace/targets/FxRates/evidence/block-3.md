# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 8347
- execution id: 20261117.135823.285Z-3cf301fb

## Stories built
- Convert amounts between currencies with exact decimal arithmetic. (api-convert) [story]

## Acceptance tooling authorization
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#7afe4016-47cd-5f01-8cb9-62f45e8fe3f3: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#7afe4016-47cd-5f01-8cb9-62f45e8fe3f3: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#a21a724d-85a1-5d86-818d-4f3e7a322468: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#a21a724d-85a1-5d86-818d-4f3e7a322468: python-package=httpx2; scope=test; authorization=existing Target environment

## Reusable compacts
- FEATURE-API-Convert_compact.md

## Stories already verified
- Validate complete ECB CSV files and atomically replace stored rates. (ecb-loader)
- List currencies represented by stored rates. (api-currencies)
- Serve health and database statistics routes. (api-foundation)
- Return rates for an effective publication date or the latest publication. (api-rates)
- Return bounded currency history and exact summary statistics. (api-history)
- Initialize the selected database through the persistence initializer. (init-command)

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: FEATURE-API-Convert.md (SP 1995)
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
- GREEN (prepassed): bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  return code: 0
- GREEN (prepassed): 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  return code: 0
- RED: 7afe4016-47cd-5f01-8cb9-62f45e8fe3f3 (FEATURE-API-Convert.md)
  intent: Convert accepts lower-case codes and echoes them in upper case.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      lower = {'detail': 'currency rate not found'}
      upper = {'date': '2097-07-02', 'from': 'USD', 'to': 'GBP', 'amount': '1', 'rate': '2.666667', 'result': '2.67'}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7afe4016-47cd-5f01-8cb9-62f45e8fe3f3.py", line 12, in <module>
        assert lower == upper
               ^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): a21a724d-85a1-5d86-818d-4f3e7a322468 (FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  return code: 0

## Post-build programmatic acceptance
- PASS: bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7afe4016-47cd-5f01-8cb9-62f45e8fe3f3 (FEATURE-API-Convert.md)
  intent: Convert accepts lower-case codes and echoes them in upper case.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a21a724d-85a1-5d86-818d-4f3e7a322468 (FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/bdb79a9e-6c09-42cb-9d66-bb8a159bec57/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
<reusable-compact filename="FEATURE-API-Convert.md">
Provides GET /convert. Required `from`, `to`, and `amount`; amount must match `[0-9]+(\.[0-9]+)?`. Optional `date` selects the latest publication on or before it; `strict=true` requires an exact publication when `date` is supplied. Without `date`, strict is ignored and latest publication is used. Currency codes are case-insensitive and response codes are uppercase. EUR has implicit rate 1. Missing effective rates return 404; invalid or missing inputs return 422. Use stored text rates with Decimal arithmetic, round cross-rate half-even to six decimals and result half-even to two decimals, and preserve the supplied amount string.
</reusable-compact>

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py

SUMMARY:
Implemented case-insensitive currency conversion with uppercase response codes and exact Decimal rounding. Added regression coverage. `sh bin/test.sh`: 56 passed. `sh sources/run.sh`: 35 passed.

BLOCKERS:
- None.
