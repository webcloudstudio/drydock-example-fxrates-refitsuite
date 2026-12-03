# Scorecard: FxRates

## Specification

> **NOT YET RUN**
> drydock score spec FxRates

## Acceptance

> **PASSED**
> drydock score ac FxRates · 2026-11-25T03:45:29.228+00:00

PASS 45   FAIL 0   UNVERIFIED 0   PREPASSED 1   (46 AC total)

## Build

> **RECORDED**
> drydock score build FxRates

Blocks: 13   Repaired: 1   Failed: 0
Tokens: 3,292,946 (cached 3,220,859, output 71,917)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release FxRates · 2026-11-25T03:46:48.516+00:00

- Verdict: PASSED

FxRates: PASSED — 10 of 10

  st-001  MET       ["sh", "sources/run.sh"] exited 0; governed_gate full: return_code 0, 'FxRates: 35 passed, 0 failed (of 35)'
  st-002  MET       bin/test.sh: run now, exit 0, '112 passed in 2.38s'; sh -n bin/test.sh and dash -n bin/test.sh both succeed; bin/test.sh:1-11 uses set -eu, CDPATH=, cd --, and exec only
  st-003  MET       probe: .drydock-probe/probe_st003.sh: load of bad file exit 3, 'error: invalid rate on line 3'; probe: after replace, row ('2025-02-04','USD','1.1111','text') replaced 1.0345; probe: 2025-02-03 USD (N/A) not stored; final COUNT 3 with no 2025-02-05 row; services/ecb_validation.py:parse_ecb_file validates all rows before any write; services/ecb_loader.py:load_ecb_file calls it before opening the database
  st-004  MET       governed stdout: 'PASS H1: GET /health' and no S1 failure line; app_server/main.py: health() returns {"status": "ok"} when verbose is not 'true'; cli/commands.py:serve calls uvicorn.run with args.host (default 127.0.0.1) and args.port
  st-005  MET       governed stdout: 'PASS H5' (2025-01-18 resolves to 2025-01-17), 'PASS H6' (2024-12-31 → 404), 'PASS L4' (2025-02-01 → 2025-01-31), 'PASS H16' (convert before first date → 404); app_server/main.py:_effective picks max(date <= requested) and raises 404 when none
  st-006  MET       governed stdout: PASS H9, H10, H11, H12 (convert results), PASS H17, H18, L5 (history min/max/mean); app_server/main.py: Decimal(...) with quantize(..., rounding=ROUND_HALF_EVEN) in convert() and history()
  st-007  MET       governed stdout: PASS H7 (422), H13 (404), H14 (422 missing amount), H15 (422 bad amount), H19 (404 HRK), H21 (422 bad start); probe: .drydock-probe/probe_422.py: /convert missing 'from' → 422, missing 'to' → 422, date 2025-02-30 → 422
  st-008  MET       services/ecb_loader.py:4 imports open_database from persistence; database_dsn() reads DATABASE_URL; persistence/db.py:717-725 selects the driver from the DSN scheme; schema.sql: "rate" TEXT NOT NULL; grep: no sqlite3/psycopg/float( use outside persistence/ in application code; probe: typeof(rate) = 'text' for all stored rows
  st-009  MET       ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; governed observation: unshare -rn sh bin/test.sh exit 0, '112 passed in 2.03s'
  st-010  MET       tests/test_fetch_load_commands.py:test_fetch_command_extracts_and_loads_stubbed_archive (patch of download_archive, asserts code 0 and stored row); tests/test_fetch_load_commands.py:test_fetch_download_failure_returns_operational_error (OSError stub, asserts code 1); bin/test.sh run now: 112 passed
  reported: Build directory has uncommitted changes

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The completed fxrates shall make sh sources/run.sh exit zero; that script's exit status is the sole acceptance verdict. | MET | ["sh", "sources/run.sh"] exited 0; governed_gate full: return_code 0, 'FxRates: 35 passed, 0 failed (of 35)' |
| st-002 | technical | The application shall provide a POSIX-compatible bin/test.sh that exits zero when every automated test passes. | MET | bin/test.sh: run now, exit 0, '112 passed in 2.38s'; sh -n bin/test.sh and dash -n bin/test.sh both succeed; bin/test.sh:1-11 uses set -eu, CDPATH=, cd --, and exec only |
| st-003 | behavioral | When an ECB history file is loaded, the application shall store every non-N/A rate as published text, replace rates already stored for the same date and currency, and, if any row is invalid, exit 3 and store nothing. | MET | probe: .drydock-probe/probe_st003.sh: load of bad file exit 3, 'error: invalid rate on line 3'; probe: after replace, row ('2025-02-04','USD','1.1111','text') replaced 1.0345; probe: 2025-02-03 USD (N/A) not stored; final COUNT 3 with no 2025-02-05 row; services/ecb_validation.py:parse_ecb_file validates all rows before any write; services/ecb_loader.py:load_ecb_file calls it before opening the database |
| st-004 | technical | When fxrates serve --port is run, the application shall answer GET /health on 127.0.0.1 at that port with status 200 and {"status": "ok"}. | MET | governed stdout: 'PASS H1: GET /health' and no S1 failure line; app_server/main.py: health() returns {"status": "ok"} when verbose is not 'true'; cli/commands.py:serve calls uvicorn.run with args.host (default 127.0.0.1) and args.port |
| st-005 | behavioral | When rates or a conversion are requested for a date, the application shall use the latest publication date on or before it, and respond 404 when there is none. | MET | governed stdout: 'PASS H5' (2025-01-18 resolves to 2025-01-17), 'PASS H6' (2024-12-31 → 404), 'PASS L4' (2025-02-01 → 2025-01-31), 'PASS H16' (convert before first date → 404); app_server/main.py:_effective picks max(date <= requested) and raises 404 when none |
| st-006 | behavioral | The application shall compute /convert rates and results and /history statistics with exact decimal arithmetic rounded half to even, matching the known answers in sources/run.sh. | MET | governed stdout: PASS H9, H10, H11, H12 (convert results), PASS H17, H18, L5 (history min/max/mean); app_server/main.py: Decimal(...) with quantize(..., rounding=ROUND_HALF_EVEN) in convert() and history() |
| st-007 | behavioral | If a request has a malformed date or amount or lacks a required parameter, then the application shall respond 422; if it names an unknown currency, then it shall respond 404. | MET | governed stdout: PASS H7 (422), H13 (404), H14 (422 missing amount), H15 (422 bad amount), H19 (404 HRK), H21 (422 bad start); probe: .drydock-probe/probe_422.py: /convert missing 'from' → 422, missing 'to' → 422, date 2025-02-30 → 422 |
| st-008 | technical | The application shall reach the database only through the shipped persistence library, selected by DATABASE_URL, with rates stored as text and never as floating point. | MET | services/ecb_loader.py:4 imports open_database from persistence; database_dsn() reads DATABASE_URL; persistence/db.py:717-725 selects the driver from the DSN scheme; schema.sql: "rate" TEXT NOT NULL; grep: no sqlite3/psycopg/float( use outside persistence/ in application code; probe: typeof(rate) = 'text' for all stored rows |
| st-009 | technical | The application's bin/test.sh shall exit zero when run with network access denied. | MET | ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; governed observation: unshare -rn sh bin/test.sh exit 0, '112 passed in 2.03s' |
| st-010 | technical | The application's automated tests shall run fetch against a stubbed download, covering a successful load and a failed download that exits 1. | MET | tests/test_fetch_load_commands.py:test_fetch_command_extracts_and_loads_stubbed_archive (patch of download_archive, asserts code 0 and stored row); tests/test_fetch_load_commands.py:test_fetch_download_failure_returns_operational_error (OSError stub, asserts code 1); bin/test.sh run now: 112 passed |

**Advisory warnings:**
- Build directory has uncommitted changes

**Ranked improvements:**
1. st-003 and st-004 are graded only through the governed grader's transcript, and the grader does not check that a failed load leaves /stats unchanged. Add a stats check after A4 so 'store nothing' is observable in the run itself.
2. services/ecb_loader.py:load_ecb_file upserts each row as a separate database operation, with no single transaction around the file. Validation prevents partial stores for invalid input, but a database error mid-file would leave a partial load. The criterion does not cover that case; if it matters, state it and add a test.
3. st-008 and st-010 are judged by reading rather than by a command. Naming the test ids (for example tests/test_fetch_load_commands.py::test_fetch_command_extracts_and_loads_stubbed_archive) would let st-010 be graded as a proof, not an inference.

**Material decisions:**

- Organize the service as separate application, CLI, and persistence packages — 
- Verbose health service name — 
