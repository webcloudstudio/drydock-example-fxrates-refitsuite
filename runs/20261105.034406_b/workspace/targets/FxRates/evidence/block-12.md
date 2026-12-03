# Evidence: Block 12 · Service (block-12)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 9242
- execution id: 20261117.135637.980Z-adbc64d0

## Stories built
- Include Rate Sources in API Responses (ticket-005-record-rate-source-api) [story]

## Acceptance tooling authorization
- changes/TICKET-004-Uat-Rates-Source-DATABASE.md#5578720c-a28f-58fd-bcfc-a974b2e36a8c: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#1069cd83-46a9-57ee-bf2c-cabd95f6224b: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#f3c2280c-7f06-59ec-a20d-f4cd8239d9e8: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#a100fd53-fbda-5ce9-a542-fd2e84d7d5d9: python-package=pytest; scope=test; authorization=existing Target environment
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
- changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md#9604ddb6-a1b9-57c6-bb74-8c2d494ea21a: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md#9604ddb6-a1b9-57c6-bb74-8c2d494ea21a: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: changes/TICKET-004-Uat-Rates-Source-DATABASE.md (SP 1128)
- implements: changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md (SP 697)
- context: DATABASE_compact.md (SP 198)
- context: ARCHITECTURE_compact.md (SP 177)
- context: FEATURE-API-Rates.md (SP 916)
- stack: common_compact.md (SP 1079)
- stack: fastapi_compact.md (SP 732)
- stack: sqlite_compact.md (SP 2502)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/main.py
- data/app.db-shm
- data/app.db-wal
- tests/test_api_contract.py
- tests/test_rates_persistence_foundation.py

## Pre-build acceptance observation
- RED: 5578720c-a28f-58fd-bcfc-a974b2e36a8c (changes/TICKET-004-Uat-Rates-Source-DATABASE.md)
  intent: A newly stored rate reads back the default ECB source.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      row = RatesGetOutput(date='2099-01-02', currency='ZZZ', rate='0.943')
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5578720c-a28f-58fd-bcfc-a974b2e36a8c.py", line 7, in <module>
        assert row.source == "ECB"
               ^^^^^^^^^^
    AttributeError: 'RatesGetOutput' object has no attribute 'source'
- GREEN (prepassed): 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  return code: 0
- GREEN (prepassed): f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  return code: 0
- GREEN (prepassed): a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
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
- GREEN (prepassed): 5947b801-1af7-5566-9594-bfaa7bbc75aa (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  return code: 0
- RED: 9604ddb6-a1b9-57c6-bb74-8c2d494ea21a (changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md)
  intent: Rates with include=source report each rate's source; plain rates are unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'date': '2097-05-05', 'requested': '2097-05-05', 'base': 'EUR', 'rates': {'GBP': '4', 'USD': '2'}}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9604ddb6-a1b9-57c6-bb74-8c2d494ea21a.py", line 9, in <module>
        assert body["sources"] == {code: "ECB" for code in body["rates"]}
               ~~~~^^^^^^^^^^^
    KeyError: 'sources'

## Post-build programmatic acceptance
- PASS: 5578720c-a28f-58fd-bcfc-a974b2e36a8c (changes/TICKET-004-Uat-Rates-Source-DATABASE.md)
  intent: A newly stored rate reads back the default ECB source.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5947b801-1af7-5566-9594-bfaa7bbc75aa (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9604ddb6-a1b9-57c6-bb74-8c2d494ea21a (changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md)
  intent: Rates with include=source report each rate's source; plain rates are unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/005a8c88-adda-4fb3-ba21-58daabb362da/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py
- tests/test_rates_persistence_foundation.py

SUMMARY:
Added `include=source` support to both rate endpoints. Plain responses remain unchanged; source mappings use persisted values. Tests pass: 55 pytest tests and all 35 harness checks.

Restart required — run the start script or equivalent.

BLOCKERS:
- None
