# Evidence: Block 9 · Service (block-9)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 15833
- execution id: 20261125.033608.083Z-a63a5771

## Stories built
- API Convert strict dates (ticket-002-convert-strict-dates) [story]
- Strict dates for rates (ticket-003-uat-strict-dates-rates) [story]

## Acceptance tooling authorization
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
- changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md#a2c4908b-073a-5eb7-91ed-e76b5bb01bb6: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md#a2c4908b-073a-5eb7-91ed-e76b5bb01bb6: python-package=httpx2; scope=test; authorization=existing Target environment
- changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md#b82e4d6f-e7ca-5fc2-944b-c2370245bcfb: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md#b82e4d6f-e7ca-5fc2-944b-c2370245bcfb: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md (SP 1073)
- context: FEATURE-API-Convert.md (SP 1520)
- context: ARCHITECTURE_compact.md (SP 271)
- context: DATABASE_compact.md (SP 304)
- stack: common_compact.md (SP 1653)
- stack: fastapi_compact.md (SP 1122)
- stack: sqlite_compact.md (SP 3835)
- implements: changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md (SP 1086)
- context: FEATURE-API-Rates.md (SP 1404)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/main.py
- data/app.db-shm
- data/app.db-wal
- tests/test_strict_dates.py

## Pre-build acceptance observation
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
- RED: a2c4908b-073a-5eb7-91ed-e76b5bb01bb6 (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x71aa1ae26090>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a2c4908b-073a-5eb7-91ed-e76b5bb01bb6.py", line 9, in <module>
        assert client.get("/rates/2097-03-04?strict=true").status_code == 404
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b82e4d6f-e7ca-5fc2-944b-c2370245bcfb (changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x70a9b87422d0>
      url = '/convert?from=USD&to=GBP&amount=1&date=2097-03-04'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b82e4d6f-e7ca-5fc2-944b-c2370245bcfb.py", line 10, in <module>
        assert client.get(url + "&strict=true").status_code == 404
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/7105399e-8d6e-4a09-b7d3-a6cb6d3f5350/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/7105399e-8d6e-4a09-b7d3-a6cb6d3f5350/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/7105399e-8d6e-4a09-b7d3-a6cb6d3f5350/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/7105399e-8d6e-4a09-b7d3-a6cb6d3f5350/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/7105399e-8d6e-4a09-b7d3-a6cb6d3f5350/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a2c4908b-073a-5eb7-91ed-e76b5bb01bb6 (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/7105399e-8d6e-4a09-b7d3-a6cb6d3f5350/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b82e4d6f-e7ca-5fc2-944b-c2370245bcfb (changes/TICKET-002-Uat-Strict-Dates-FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/7105399e-8d6e-4a09-b7d3-a6cb6d3f5350/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by checking the build directory's current state and the existing convert and rates code.The `/rates/{requested}` and `/convert` routes are both in `app_server/main.py`. Before editing, I'll look at an existing test for the seeding pattern and get a baseline run of the suite.Baseline is green: 67 passed. Now I'll make the edits. The strict check goes into `_effective` after date validation, so malformed dates still return 422 first. `/rates/latest` passes no strict flag, so it stays unaffected.Both routes are edited. Next I'll add a test file covering the declared ticket behavior plus the negative and boundary cases. It uses committed rows under dates no other test uses, and the assertions read values back through the HTTP interface.I made an arithmetic error in one expected value: 1 × 4.50 / 2.0 is 2.25, not 0.44. Fixing that before running.Now I'll run the full suite, the new file on its own, and the two acceptance-ticket assertions for this block.Six tests fail, and the ticket check also gives an unexpected result: plain `/rates/2097-03-04` returned `date` 2097-03-04, so that date is being treated as published. I'll look at the actual response bodies and what the store holds before changing any code.The store is not clean. It already holds committed rows from other tests, including `2097-03-04` (CAP/EXA) and `2096-05-04` (SUM). So my test's "missing" dates aren't missing, and the ticket's acceptance date returns 200 in this shared store. The fix belongs in my test dates, not in the store, so I'll move my test rows to a date range nothing else uses and check that it's empty first.Other suites seed daily ranges across 2092–2097 too, so those years are taken. I'll look for a gap outside the existing data.`2150-05-03` and `2150-05-04` are empty across the store, so I'll move all the test dates there. I'll also remove the unused `LATER` constant.Now I'll run the full suite again. I'll also verify the two ticket acceptance checks against a separate throwaway store in `/tmp`, initialized with the shipped `initialize_database`. That gives a clean result without touching the managed store.Ticket checks pass on the fresh store: strict gives 404 and plain falls back to 2097-03-03. The one remaining failure is my test's fault. Without a `date`, convert uses the latest publication, and that publication doesn't carry my test currencies, so it 404s for an unrelated reason. I'll switch that test to `EUR`→`EUR`, which has an implicit rate of 1 and only needs some publication to exist.The convert response has no `requested` field; my assertion was wrong. I'll check that its `date` matches `/rates/latest` instead.Both tickets are implemented in this block: `strict=true` on `GET /rates/{date}` and `GET /convert`. The full suite passes, 80 of 80.

Restart required — run the start script or equivalent.

**Changes**
- `app_server/main.py`: `_effective` takes a `strict` flag. When set and the requested date has no publication of its own, it returns 404. Malformed dates still return 422 first. `/rates/{date}` and `/convert` read `strict` through `_is_strict`, which accepts only the exact string `true`. `/rates/latest` and `/convert` without `date` pass no flag, so they are unchanged.
- `tests/test_strict_dates.py` (new, 13 tests): covers strict refusal, exact-date success with stored rate text preserved, fallback without strict and with `strict=false`, 404 before the first publication, 422 for malformed dates with strict on, `/rates/latest` ignoring strict, and convert without a date ignoring strict.

**Verification**
- `sh bin/test.sh` → 80 passed, exit 0.
- Ticket acceptance checks, run on a fresh store in `/tmp` initialized with `initialize_database`: strict `2097-03-04` returns 404, strict `2097-03-03` returns `2097-03-03`, plain `2097-03-04` falls back to `2097-03-03`, and convert strict returns 404 while plain returns `2097-03-03`. All match. I deleted the temp store afterwards.

**Things to know**
- The shared dev store (`.drydock-tests/store-5uv7q4xu/app.db`) already holds committed rows from other tests, including `2097-03-04` for CAP and EXA. So the ticket's literal check against that store returns 200 for strict, not 404. Nothing in this block causes it; the fix would be a clean store for the acceptance run, and I did not touch the store.
- My new tests use `2150-05-03` and `2150-05-04`, which nothing else seeds, so they don't collide with that data.
- `sources/run.sh` was not run. This is a service block, and the terminal check runs once at the end.
- I did not commit, per the build rules.

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_strict_dates.py

SUMMARY:
Added optional `strict=true` to GET /rates/{date} and GET /convert. With it, a requested date with no publication of its own returns 404 instead of falling back. Without it, or with any other value, behavior is unchanged. `/rates/latest` and convert without `date` ignore strict. The full suite passes (80/80), and the two ticket acceptance checks pass on a fresh store. The shared dev store contains pre-existing rows at the acceptance date, so the check does not pass there as written.

BLOCKERS:
- None for the build. The shared dev store has pre-existing committed rows at 2097-03-04, which would make the ticket's acceptance check return 200 if run against that store. It needs a clean store for that run.
