# Evidence: Block 9 · Service (block-9)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 9879
- execution id: 20261117.134821.858Z-9563541e

## Stories built
- Strict dates for convert (ticket-002-strict-dates-convert) [story]
- Strict dates for rates (ticket-003-strict-dates-rates) [story]

## Acceptance tooling authorization
- changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md#a21a724d-85a1-5d86-818d-4f3e7a322468: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md#a21a724d-85a1-5d86-818d-4f3e7a322468: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#c335e5bd-af83-5099-aaa9-e7a8a3fb51a6: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#c335e5bd-af83-5099-aaa9-e7a8a3fb51a6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#c335e5bd-af83-5099-aaa9-e7a8a3fb51a6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#d697fdd1-ea3c-5778-b915-8e2af0c78837: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#d697fdd1-ea3c-5778-b915-8e2af0c78837: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#d697fdd1-ea3c-5778-b915-8e2af0c78837: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#dedf6d7b-3761-563b-bfd8-82082e699dde: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#dedf6d7b-3761-563b-bfd8-82082e699dde: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#dedf6d7b-3761-563b-bfd8-82082e699dde: python-package=httpx2; scope=test; authorization=existing Target environment
- changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md#5947b801-1af7-5566-9594-bfaa7bbc75aa: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md#5947b801-1af7-5566-9594-bfaa7bbc75aa: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md (SP 700)
- context: FEATURE-API-Convert.md (SP 992)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)
- stack: fastapi_compact.md (SP 732)
- stack: sqlite_compact.md (SP 2502)
- implements: changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md (SP 709)
- context: FEATURE-API-Rates.md (SP 916)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/main.py
- data/app.db-shm
- data/app.db-wal
- tests/test_api_contract.py

## Pre-build acceptance observation
- RED: a21a724d-85a1-5d86-818d-4f3e7a322468 (changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x7acdd4422240>
      url = '/convert?from=USD&to=GBP&amount=1&date=2097-03-04'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a21a724d-85a1-5d86-818d-4f3e7a322468.py", line 10, in <module>
        assert client.get(url + "&strict=true").status_code == 404
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  return code: 0
- GREEN (prepassed): 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  return code: 0
- GREEN (prepassed): c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  return code: 0
- GREEN (prepassed): d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  return code: 0
- GREEN (prepassed): dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  return code: 0
- RED: 5947b801-1af7-5566-9594-bfaa7bbc75aa (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x73ea71026120>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5947b801-1af7-5566-9594-bfaa7bbc75aa.py", line 9, in <module>
        assert client.get("/rates/2097-03-04?strict=true").status_code == 404
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: a21a724d-85a1-5d86-818d-4f3e7a322468 (changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3a32a0fa-a835-4510-ba81-e1adbc36b96c/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3a32a0fa-a835-4510-ba81-e1adbc36b96c/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3a32a0fa-a835-4510-ba81-e1adbc36b96c/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3a32a0fa-a835-4510-ba81-e1adbc36b96c/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3a32a0fa-a835-4510-ba81-e1adbc36b96c/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3a32a0fa-a835-4510-ba81-e1adbc36b96c/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5947b801-1af7-5566-9594-bfaa7bbc75aa (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3a32a0fa-a835-4510-ba81-e1adbc36b96c/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py

SUMMARY:
Added strict date handling for `/rates/{date}` and `/convert`, with regression coverage. Tests passed: 52 project tests and 35/35 conformance checks.

Restart required — run the start script or equivalent.

BLOCKERS:
- None
