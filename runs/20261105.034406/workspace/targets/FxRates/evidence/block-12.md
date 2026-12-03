# Evidence: Block 12 · Service (block-12)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 14873
- execution id: 20261125.034128.124Z-c77be916

## Stories built
- Record each rate's source in API responses (ticket-005-uat-rates-source-feature-api-rates) [story]

## Acceptance tooling authorization
- changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md#7e81c1b4-f0b0-5423-b28d-db506635878b: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md#7e81c1b4-f0b0-5423-b28d-db506635878b: python-package=httpx2; scope=test; authorization=existing Target environment
- DATABASE.md#1069cd83-46a9-57ee-bf2c-cabd95f6224b: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#f3c2280c-7f06-59ec-a20d-f4cd8239d9e8: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#a100fd53-fbda-5ce9-a542-fd2e84d7d5d9: python-package=pytest; scope=test; authorization=existing Target environment
- changes/TICKET-004-Uat-Rates-Source-DATABASE.md#1c30e5aa-f3ff-55ca-84b1-fa142892e74e: python-package=pytest; scope=test; authorization=existing Target environment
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

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: changes/TICKET-004-Uat-Rates-Source-DATABASE.md (SP 1730)
- implements: changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md (SP 1068)
- context: DATABASE_compact.md (SP 304)
- context: ARCHITECTURE_compact.md (SP 271)
- context: FEATURE-API-Rates.md (SP 1404)
- stack: common_compact.md (SP 1653)
- stack: fastapi_compact.md (SP 1122)
- stack: sqlite_compact.md (SP 3835)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/main.py
- tests/test_rates_source.py

## Pre-build acceptance observation
- RED: 7e81c1b4-f0b0-5423-b28d-db506635878b (changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md)
  intent: Rates with include=source report each rate's source; plain rates are unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'date': '2097-05-05', 'requested': '2097-05-05', 'base': 'EUR', 'rates': {'GBP': '4', 'USD': '2'}}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7e81c1b4-f0b0-5423-b28d-db506635878b.py", line 9, in <module>
        assert body["sources"] == {code: "ECB" for code in body["rates"]}
               ~~~~^^^^^^^^^^^
    KeyError: 'sources'
- GREEN (prepassed): 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  return code: 0
- GREEN (prepassed): f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  return code: 0
- GREEN (prepassed): a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
  return code: 0
- RED: 1c30e5aa-f3ff-55ca-84b1-fa142892e74e (changes/TICKET-004-Uat-Rates-Source-DATABASE.md)
  intent: A newly stored rate reads back the default ECB source.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      row = RatesGetOutput(date='2099-01-02', currency='ZZZ', rate='0.943')
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1c30e5aa-f3ff-55ca-84b1-fa142892e74e.py", line 7, in <module>
        assert row.source == "ECB"
               ^^^^^^^^^^
    AttributeError: 'RatesGetOutput' object has no attribute 'source'
- GREEN (prepassed): c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  return code: 0
- GREEN (prepassed): d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  return code: 0
- GREEN (prepassed): dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  return code: 0
- GREEN (prepassed): a2c4908b-073a-5eb7-91ed-e76b5bb01bb6 (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  return code: 0

## Post-build programmatic acceptance
- PASS: 7e81c1b4-f0b0-5423-b28d-db506635878b (changes/TICKET-005-Uat-Rates-Source-FEATURE-API-Rates.md)
  intent: Rates with include=source report each rate's source; plain rates are unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1c30e5aa-f3ff-55ca-84b1-fa142892e74e (changes/TICKET-004-Uat-Rates-Source-DATABASE.md)
  intent: A newly stored rate reads back the default ECB source.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a2c4908b-073a-5eb7-91ed-e76b5bb01bb6 (changes/TICKET-003-Uat-Strict-Dates-FEATURE-API-Rates.md)
  intent: Strict rates refuse a date without its own publication; plain rates fall back.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/fd089140-9d5b-42ba-9ea8-851c6f880bbd/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by looking at the build directory and the current application state.The `source` column and its declared row shape already exist in the persistence layer from the earlier TICKET-004 build, so this block only needs the API change. Next I'll check the venv and get a test baseline before editing.Baseline is 83 passing. The change is confined to `app_server/main.py`: add an `include` query parameter to both rate routes and attach a `sources` map only when `include=source` is given.Now the helper that reads the `include` value, placed beside `_is_strict`:Next I'll add tests in the style of the existing suite. I'll look at one existing file first to match its conventions.I'll write a focused test file. It reads expected sources back through the public `db.rates.get` rather than hardcoding `ECB`, and uses a unique date so it doesn't collide with other suites that share the store.Running the full suite now, which includes the new file:All 92 pass (83 existing plus 9 new). Next I'll run the ticket's declared acceptance check `uat-rates-source` verbatim against the shipped `db_session` fixture, since the harness will grade that exact text.`-I` drops `PYTHONPATH`, so I'll put the path in the script instead. I'm also pointing at a throwaway database so the check doesn't write into the shared test store.The check passed, but the output shows `CAP` rather than `USD`/`GBP`, which means the script didn't write what I expected. I need to understand that before trusting the result.The store holds the correct `USD`/`GBP` rows with source `ECB`, so the `CAP` in the response points at a bug in how rows are read back. I'll check the `list` and `get` output directly.The web app's view is inconsistent with the direct read. Its `/currencies` output includes ECB codes that my fresh store doesn't have, so it's reading a different database. I'll check which file the app actually opens.Found it: `database_dsn()` gives `DATABASE_URL` precedence over `DATABASE_PATH`, and the shell already has `DATABASE_URL` set to the harness test store. My `DATABASE_PATH` override was ignored, so the app read the shared store. The shared store is what `committed_session` tests write to by design, so the earlier 83/92-passing runs were valid. The check result I just printed was not isolated, though. I'll rerun it with `DATABASE_URL` cleared so it runs against my throwaway store.With the isolated store, the check passes: `rates` has `GBP` and `USD`, and `sources` maps each to `ECB`. I'll clean up the scratch files and review the final diff.The `include=source` change is in place for both rate routes, and the test suite passes (92 of 92).

Two things to know:
- **Scope:** The `source` column was already present from the earlier TICKET-004 build (`schema.sql`, `persistence/schema.py`). This block only changed the API, as the build instructions asked.
- **Acceptance check:** I ran the ticket's `uat-rates-source` check against a throwaway store with `DATABASE_URL` cleared, and it passes. The first attempt was misleading: the shell has `DATABASE_URL` set, which overrides `DATABASE_PATH`, so my override was ignored. That run hit the shared store, and I've discarded that result.

<blueprint-decisions>
[{"spec":"FEATURE-API-Rates.md","severity":"Low","subject":"Unrecognised include values","decision":"Only the literal include=source adds the sources map. Other include values are ignored and the response is unchanged, mirroring how strict=true is handled. I did not return 422 for unknown values because the spec does not define one. Is that acceptable, or should unknown include values return 422?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_rates_source.py

SUMMARY:
- `GET /rates/{date}` and `GET /rates/latest` accept an optional `include` query parameter. With `include=source`, the response adds `"sources": {<code>: <source>}` with one entry per returned rate, read from the stored `source` column. Without it, the response is unchanged and has no `sources` key.
- Date resolution, the 404/422 handling, `requested`/`date`/`base`, and the stored rate text are unchanged.
- New tests in `tests/test_rates_source.py` (9 tests) cover:
  - sources matching the stored values read back through `db.rates.get`
  - ECB for loaded rates
  - the `sources` key being absent without `include`, and for an unrecognised value
  - the requested/effective dates being kept
  - 404 and 422 still applying with `include=source`
  - the `/rates/latest` route
- Checks run:
  - `sh bin/test.sh` → 92 passed, exit 0 (83 existing + 9 new).
  - Ticket AC `uat-rates-source` run verbatim against an isolated store → PASS, with `sources` `{GBP: ECB, USD: ECB}`.
  - `rates-source-default` and the DATABASE acceptance checks were not run here; they belong to the DATABASE block and are unchanged by this block.
- Not committed, per the build rules.

BLOCKERS:
- None.
