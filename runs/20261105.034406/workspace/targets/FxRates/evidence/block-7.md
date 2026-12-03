# Evidence: Block 7 · Service (block-7)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 13644
- execution id: 20261125.033353.980Z-98cd8b43

## Stories built
- Read-only CSV validator (feature-ecb-load-command-refit-001) [story]

## Acceptance tooling authorization
- FEATURE-ECB-Load-Command.md#7f32d4e4-52c3-5f60-8fc7-398c4e55b246: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#848378e1-5f81-5dcc-9c2b-a268d8152c28: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#bba898f7-2f95-54e6-bd73-859303c99400: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#9f4efd98-3d85-56a5-b333-4a410145f105: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#1a0cc930-1892-54d4-bed6-e73ab170380b: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#61eb73de-4401-5db9-8576-3acc818c5095: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#597e3ca7-72ef-52c1-afc7-6a1b9cd2354b: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#7c6b540f-4535-5308-a8b0-ac86f7aa91db: python-package=pytest; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: FEATURE-ECB-Load-Command_refit_001.md (SP 1102)
- context: FEATURE-ECB-Load-Command.md (SP 1094)
- context: ARCHITECTURE_compact.md (SP 271)
- context: DATABASE_compact.md (SP 304)
- stack: common_compact.md (SP 1653)
- stack: sqlite_compact.md (SP 3835)
- stack: cli.md (SP 2689)

## Build directory changes
- .drydock-tests/.gitignore
- cli/commands.py
- data/app.db-shm
- data/app.db-wal
- services/ecb_loader.py
- services/ecb_validation.py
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
- RED: 1a0cc930-1892-54d4-bed6-e73ab170380b (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A valid ECB CSV validates with load's counts and exits 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1a0cc930-1892-54d4-bed6-e73ab170380b.py", line 9, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: 61eb73de-4401-5db9-8576-3acc818c5095 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "61eb73de-4401-5db9-8576-3acc818c5095.py", line 9, in <module>
        assert code == 3
               ^^^^^^^^^
    AssertionError
- RED: 597e3ca7-72ef-52c1-afc7-6a1b9cd2354b (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A missing input file exits 1 with empty stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "597e3ca7-72ef-52c1-afc7-6a1b9cd2354b.py", line 7, in <module>
        assert code == 1
               ^^^^^^^^^
    AssertionError
- GREEN (prepassed): 7c6b540f-4535-5308-a8b0-ac86f7aa91db (FEATURE-ECB-Load-Command_refit_001.md)
  intent: validate without a file argument exits 2.
  return code: 0

## Post-build programmatic acceptance
- PASS: 7f32d4e4-52c3-5f60-8fc7-398c4e55b246 (FEATURE-ECB-Load-Command.md)
  intent: A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 848378e1-5f81-5dcc-9c2b-a268d8152c28 (FEATURE-ECB-Load-Command.md)
  intent: The load command rejects a missing file argument with the source-defined usage exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bba898f7-2f95-54e6-bd73-859303c99400 (FEATURE-ECB-Load-Command.md)
  intent: The load command reports an unreadable file with the source-defined operational exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9f4efd98-3d85-56a5-b333-4a410145f105 (FEATURE-ECB-Load-Command.md)
  intent: A file with an invalid rate is rejected with the source-defined rejected-file exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1a0cc930-1892-54d4-bed6-e73ab170380b (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A valid ECB CSV validates with load's counts and exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 61eb73de-4401-5db9-8576-3acc818c5095 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 597e3ca7-72ef-52c1-afc7-6a1b9cd2354b (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A missing input file exits 1 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7c6b540f-4535-5308-a8b0-ac86f7aa91db (FEATURE-ECB-Load-Command_refit_001.md)
  intent: validate without a file argument exits 2.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/ee8d9093-e21e-4ee8-a444-bac800382853/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Current state: `load` is implemented in `services/ecb_loader.py` with the full validation rules inline, and `dispatch` has no `validate` branch. Let me get a baseline test run before changing anything.Baseline is green (48 passed). My plan: move the existing row-validation logic into a shared `services/ecb_validation.py` that never touches the database, have `load_ecb_file` delegate to it (behavior unchanged), and add a `validate` branch to the dispatcher.Now the loader delegates to the shared parser, keeping its public `load_ecb_file` and `database_dsn` names.Next, the dispatcher branch. I'll read `commands.py` first so the edit is anchored on its current text.Now the tests. They follow the project's style: act through `cli_runner`, read back the result, and check the DB is untouched via the fixture rather than trusting the exit code alone.Running the full suite, including the new validate tests and the existing load/fetch tests that now go through the refactored loader.63 passed (48 existing + 15 new), no regressions. Now I'll run the four declared `validate` acceptance checks verbatim, plus a real process invocation of `./fxrates validate` to confirm exit codes and stream separation outside the in-process runner.The `validate` command is in place and the full suite passes (63 tests, up from 48). I did not run `sources/run.sh`, since it is a terminal story and is not part of this block.

- **Checks run:** `sh bin/test.sh` → 63 passed, exit 0. The four declared `validate` acceptance checks pass when run verbatim. Real `./fxrates validate` processes give the expected results: valid file exits 0 with `dates,rates` / `22,176`; `eurofxref-hist_bad.csv` exits 3 with empty stdout and `error: invalid rate on line 3`; a missing file exits 1; no argument exits 2.
- **Design:** The row-validation rules moved out of `services/ecb_loader.py` into a new `services/ecb_validation.py`, which never opens a database. `load_ecb_file` now calls that parser and then does its upserts, so `load` behaves as before, and the existing load/fetch tests still pass. `validate` is a new branch in `cli/commands.py` that calls only the validator.
- **Tests:** `tests/test_validate_command.py` has 15 tests. They cover valid and invalid files, N/A handling, the exit codes, and that a configured database file is never created. They also check that a valid file stores no rows.
- **Open choice:** The "physical row" number comes from the CSV record index, as `load` already numbers rows. The two match for ECB files because they contain no embedded newlines. I did not switch to a true physical line count.

Changes are uncommitted in the build directory. `sources/` is untouched.

<blueprint-decisions>
[{"spec":"FEATURE-ECB-Load-Command_refit_001.md","severity":"Low","subject":"Row numbering in validate diagnostics","decision":"Options were a true physical line count or the CSV record index already used by load. I reused load's record-index numbering through the shared parser, so validate and load report the same row numbers. These coincide for ECB files, which contain no quoted embedded newlines. Acceptable, or should a physical line counter be introduced on replan?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- services/ecb_validation.py
- services/ecb_loader.py
- cli/commands.py
- tests/test_validate_command.py

SUMMARY:
Added `./fxrates validate <csv>`. It reuses the complete ECB validation rules, extracted from the loader into `services/ecb_validation.py`, which opens no database. `load_ecb_file` now delegates to that parser and keeps its behavior. The validate branch prints `dates,rates` and the counts on success (exit 0), exits 3 with empty stdout and a one-line stderr diagnostic naming the row on invalid input, exits 1 for a missing or unreadable file, and exits 2 for a missing or extra argument. Verification: `sh bin/test.sh` gave 63 passed, exit 0. The four declared validate acceptance checks pass verbatim, and the CLI processes behave as specified. Nothing was committed.

BLOCKERS:
- None.
