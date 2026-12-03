# Evidence: Block 7 · Service (block-7)

- block type: block
- date: 2026-11-17
- resulting state: closed/verified
- story points (combined assembled cost): 8743
- execution id: 20261117.134523.392Z-d769ff22

## Stories built
- Read-only CSV validator (feature-ecb-load-command-refit-001) [story]

## Acceptance tooling authorization
- FEATURE-ECB-Load-Command.md#7f32d4e4-52c3-5f60-8fc7-398c4e55b246: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#848378e1-5f81-5dcc-9c2b-a268d8152c28: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#bba898f7-2f95-54e6-bd73-859303c99400: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#9f4efd98-3d85-56a5-b333-4a410145f105: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#1150f2f2-df7e-5230-aa43-dd4c30fdfe5e: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#683131e1-0f44-580b-834d-dafef2e91913: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#d528777c-059c-5e9c-87ff-aa401c2376cc: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#0f2c648e-3246-5694-8a09-59b5bc5a4195: python-package=pytest; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 759)
- implements: FEATURE-ECB-Load-Command_refit_001.md (SP 719)
- context: FEATURE-ECB-Load-Command.md (SP 714)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)
- stack: sqlite_compact.md (SP 2502)
- stack: cli.md (SP 1755)

## Build directory changes
- .drydock-tests/.gitignore
- cli/commands.py
- data/app.db-shm
- data/app.db-wal
- services/ecb_loader.py
- tests/test_validate_command.py

## Pre-build acceptance observation
- GREEN (prepassed): 7f32d4e4-52c3-5f60-8fc7-398c4e55b246 (FEATURE-ECB-Load-Command.md)
  intent: A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output.
  return code: 0
- GREEN (prepassed): 848378e1-5f81-5dcc-9c2b-a268d8152c28 (FEATURE-ECB-Load-Command.md)
  intent: The load command rejects a missing file argument with the source-defined usage exit code.
  return code: 0
- GREEN (prepassed): bba898f7-2f95-54e6-bd73-859303c99400 (FEATURE-ECB-Load-Command.md)
  intent: The load command reports an unreadable file with the source-defined operational exit code.
  return code: 0
- GREEN (prepassed): 9f4efd98-3d85-56a5-b333-4a410145f105 (FEATURE-ECB-Load-Command.md)
  intent: A file with an invalid rate is rejected with the source-defined rejected-file exit code.
  return code: 0
- RED: 1150f2f2-df7e-5230-aa43-dd4c30fdfe5e (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A valid ECB CSV validates with load's counts and exits 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1150f2f2-df7e-5230-aa43-dd4c30fdfe5e.py", line 9, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: 683131e1-0f44-580b-834d-dafef2e91913 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "683131e1-0f44-580b-834d-dafef2e91913.py", line 9, in <module>
        assert code == 3
               ^^^^^^^^^
    AssertionError
- RED: d528777c-059c-5e9c-87ff-aa401c2376cc (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A missing input file exits 1 with empty stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d528777c-059c-5e9c-87ff-aa401c2376cc.py", line 7, in <module>
        assert code == 1
               ^^^^^^^^^
    AssertionError
- GREEN (prepassed): 0f2c648e-3246-5694-8a09-59b5bc5a4195 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: validate without a file argument exits 2.
  return code: 0

## Post-build programmatic acceptance
- PASS: 7f32d4e4-52c3-5f60-8fc7-398c4e55b246 (FEATURE-ECB-Load-Command.md)
  intent: A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 848378e1-5f81-5dcc-9c2b-a268d8152c28 (FEATURE-ECB-Load-Command.md)
  intent: The load command rejects a missing file argument with the source-defined usage exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bba898f7-2f95-54e6-bd73-859303c99400 (FEATURE-ECB-Load-Command.md)
  intent: The load command reports an unreadable file with the source-defined operational exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9f4efd98-3d85-56a5-b333-4a410145f105 (FEATURE-ECB-Load-Command.md)
  intent: A file with an invalid rate is rejected with the source-defined rejected-file exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1150f2f2-df7e-5230-aa43-dd4c30fdfe5e (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A valid ECB CSV validates with load's counts and exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 683131e1-0f44-580b-834d-dafef2e91913 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d528777c-059c-5e9c-87ff-aa401c2376cc (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A missing input file exits 1 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 0f2c648e-3246-5694-8a09-59b5bc5a4195 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: validate without a file argument exits 2.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/b422f565-c908-4072-ac36-e6df6c447139/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Implemented read-only `fxrates validate <csv>` with shared full-file validation and no database access.

Tests:

- `pytest -q` — 47 passed
- `sh sources/run.sh` — 35 passed
- `sources/` unchanged

Restart required — run the start script or equivalent.

RESULT: SUCCESS

FILES CHANGED:
- cli/commands.py
- services/ecb_loader.py
- tests/test_validate_command.py

SUMMARY:
Added validation command, pure ECB CSV parsing, error handling, counts, and regression tests.

BLOCKERS:
- None
