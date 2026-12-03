# Scorecard: FxRates

## Specification

> **NOT YET RUN**
> drydock score spec FxRates

## Acceptance

> **PASSED**
> drydock score ac FxRates · 2026-11-17T14:01:11.071+00:00

PASS 45   FAIL 0   UNVERIFIED 0   PREPASSED 1   (46 AC total)

## Build

> **RECORDED**
> drydock score build FxRates

Blocks: 13   Repaired: 1   Failed: 0
Tokens: 1,987,969 (cached 1,761,408, output 23,097)   Cache hit rate: 89.6%

## Release

> **RELEASED**
> drydock score release FxRates · 2026-11-17T14:03:22.085+00:00

- Verdict: PASSED

FxRates: PASSED — 10 of 10

  st-001  MET       ["sh", "sources/run.sh"] exited 0; sources/run.sh exited 0; PASS: 35 passed, 0 failed
  st-002  MET       bin/test.sh invokes pytest and exits via set -e; bin/test.sh passed 59 tests
  st-003  MET       services/ecb_loader.py validates the complete file before persistence; probe: invalid load returned 3 with no partial row
  st-004  MET       probe: GET /health returned 200 with {"status":"ok"}
  st-005  MET       app_server/main.py resolves the latest date on or before the request; probe: later request fell back; pre-publication request returned 404
  st-006  MET       sources/run.sh: PASS H9-H12; sources/run.sh: PASS H17-H21; app_server/main.py uses Decimal and ROUND_HALF_EVEN
  st-007  MET       sources/run.sh: PASS H13-H16 and H21; probe: malformed amount returned 422 and unknown currency returned 404
  st-008  MET       app_server/main.py and services/ecb_loader.py import persistence.open_database; schema.sql: rates.rate is TEXT; No direct database-driver access exists outside persistence
  st-009  MET       ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; unshare -rn sh bin/test.sh exited 0; 59 passed in 0.86s
  st-010  MET       tests/test_fetch_load_commands.py patches download_archive for success; tests/test_fetch_load_commands.py patches download_archive to raise OSError and asserts exit 1
  reported: Build directory has uncommitted changes

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The completed fxrates shall make sh sources/run.sh exit zero; that script's exit status is the sole acceptance verdict. | MET | ["sh", "sources/run.sh"] exited 0; sources/run.sh exited 0; PASS: 35 passed, 0 failed |
| st-002 | technical | The application shall provide a POSIX-compatible bin/test.sh that exits zero when every automated test passes. | MET | bin/test.sh invokes pytest and exits via set -e; bin/test.sh passed 59 tests |
| st-003 | behavioral | When an ECB history file is loaded, the application shall store every non-N/A rate as published text, replace rates already stored for the same date and currency, and, if any row is invalid, exit 3 and store nothing. | MET | services/ecb_loader.py validates the complete file before persistence; probe: invalid load returned 3 with no partial row |
| st-004 | technical | When fxrates serve --port is run, the application shall answer GET /health on 127.0.0.1 at that port with status 200 and {"status": "ok"}. | MET | probe: GET /health returned 200 with {"status":"ok"} |
| st-005 | behavioral | When rates or a conversion are requested for a date, the application shall use the latest publication date on or before it, and respond 404 when there is none. | MET | app_server/main.py resolves the latest date on or before the request; probe: later request fell back; pre-publication request returned 404 |
| st-006 | behavioral | The application shall compute /convert rates and results and /history statistics with exact decimal arithmetic rounded half to even, matching the known answers in sources/run.sh. | MET | sources/run.sh: PASS H9-H12; sources/run.sh: PASS H17-H21; app_server/main.py uses Decimal and ROUND_HALF_EVEN |
| st-007 | behavioral | If a request has a malformed date or amount or lacks a required parameter, then the application shall respond 422; if it names an unknown currency, then it shall respond 404. | MET | sources/run.sh: PASS H13-H16 and H21; probe: malformed amount returned 422 and unknown currency returned 404 |
| st-008 | technical | The application shall reach the database only through the shipped persistence library, selected by DATABASE_URL, with rates stored as text and never as floating point. | MET | app_server/main.py and services/ecb_loader.py import persistence.open_database; schema.sql: rates.rate is TEXT; No direct database-driver access exists outside persistence |
| st-009 | technical | The application's bin/test.sh shall exit zero when run with network access denied. | MET | ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; unshare -rn sh bin/test.sh exited 0; 59 passed in 0.86s |
| st-010 | technical | The application's automated tests shall run fetch against a stubbed download, covering a successful load and a failed download that exits 1. | MET | tests/test_fetch_load_commands.py patches download_archive for success; tests/test_fetch_load_commands.py patches download_archive to raise OSError and asserts exit 1 |

**Advisory warnings:**
- Build directory has uncommitted changes

**Material decisions:**

- Organize the service as separate application, CLI, and persistence packages — 
