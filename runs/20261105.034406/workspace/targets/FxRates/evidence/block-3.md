# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 13038
- execution id: 20261125.034311.133Z-56068eb9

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
- FEATURE-API-Convert.md#b82e4d6f-e7ca-5fc2-944b-c2370245bcfb: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#b82e4d6f-e7ca-5fc2-944b-c2370245bcfb: python-package=httpx2; scope=test; authorization=existing Target environment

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
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: FEATURE-API-Convert.md (SP 3057)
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
- tests/test_api_convert.py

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
- GREEN (prepassed): b82e4d6f-e7ca-5fc2-944b-c2370245bcfb (FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  return code: 0

## Post-build programmatic acceptance
- PASS: bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7afe4016-47cd-5f01-8cb9-62f45e8fe3f3 (FEATURE-API-Convert.md)
  intent: Convert accepts lower-case codes and echoes them in upper case.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b82e4d6f-e7ca-5fc2-944b-c2370245bcfb (FEATURE-API-Convert.md)
  intent: Strict convert refuses a date without its own publication; plain convert falls back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/dc9238b2-1cc7-47f9-b7ed-30f767427941/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and its current state.The convert route already exists with strict handling. The uat lowercase rule in the spec looks unimplemented, since codes aren't uppercased. Before changing anything, I'll run the suite to see the current state.All 92 existing tests pass. Next I'll check whether the lowercase-code behavior from the spec is covered, and whether the current code handles it.Nothing covers lowercase codes, and the code doesn't uppercase them, so `from=usd&to=gbp` would 404. I'll add tests for the spec's case rule and conversion boundaries first, confirm the lowercase one fails, then fix it.Both case tests fail as expected, and the other six already pass. I'll fix the route by normalizing both codes to upper case before lookup and echo.<reusable-compact filename="FEATURE-API-Convert.md">
GET /convert?from=&to=&amount=&date=&strict=
- from, to: currency codes, any letter case; echoed upper-case. EUR has implicit rate 1.
- amount: required, matches [0-9]+(\.[0-9]+)?; echoed unchanged. Missing/malformed -> 422.
- date: optional; uses latest publication on or before it (no date = latest). Malformed date -> 422.
- strict=true (TICKET-002): with a date, a date with no own publication -> 404; ignored without date. Only the literal "true" enables it.
- Unknown currency without effective rate -> 404.
- 200 body: {date, from, to, amount, rate, result}; rate = target/source rounded half-even to 6 dp as string; result = amount*target/source from unrounded Decimal rates, half-even to 2 dp as string.
- All arithmetic in Decimal; access data only via db.rates.list through persistence.
</reusable-compact>

Build block 3 (`api-convert`) is done. The convert route already had the date fallback and strict handling, but it didn't handle the lowercase-code rule.

**What I changed**
- `app_server/main.py`: `/convert` now upper-cases `from` and `to` before lookup, so `from=usd&to=gbp` is treated the same as `USD`/`GBP` and echoes upper-case codes.
- `tests/test_api_convert.py` (new): 8 tests covering lowercase/mixed-case codes, the implicit EUR base, unrounded-source half-even rounding, amount echo (`007.50`), missing and malformed amounts (422), an unavailable currency (404), and a malformed date (422).

**Verification**
- Before the fix, the two case tests failed (`404 == 200`, and a missing `from` key). The other six already passed.
- After the fix, `.venv/bin/python -m pytest -q` reports 100 passed (92 existing + 8 new).
- `sh bin/test.sh` ran 100 passed. I did not check its exit status separately; the pipe I used hid it.
- The TICKET-002 strict-date tests in `tests/test_strict_dates.py` pass, and the `api-convert` acceptance criteria in the spec are covered by existing tests that pass.
- I did not run `sources/run.sh`; it is the terminal story and wasn't part of this block.

**Choices I made**
- I normalized codes with `.upper()` only. Invalid code shapes such as `US1` still get a 404, since the spec does not define a separate 422 for them.

Changes are uncommitted in the working tree, per the build rules.

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_convert.py

SUMMARY:
Added upper-casing of currency codes in GET /convert so lowercase and mixed-case codes resolve and echo in upper case, per the FEATURE-API-Convert currency-case rule. Added tests/test_api_convert.py covering case handling, exact decimal rounding, amount echo, and 422/404 error paths. The full pytest suite passes (100 tests). Existing strict-date (TICKET-002) behavior is unchanged and its tests pass.

BLOCKERS:
- None.
