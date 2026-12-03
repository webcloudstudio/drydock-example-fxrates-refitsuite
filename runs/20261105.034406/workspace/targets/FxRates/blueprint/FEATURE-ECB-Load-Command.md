---
drydock_blueprint_id: 77903acf-e43a-4627-a14b-2f312530ced1
drydock_core_id: 77903acf-e43a-4627-a14b-2f312530ced1
---
# FEATURE: ECB Load Command

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Loads a validated ECB CSV file through the command line. |
| Depends On | FEATURE-CLI-Foundation.md, FEATURE-ECB-Loader.md |
| Provides | fxrates load |
| Consumes | cli.main, load_ecb_file |

## Purpose

Expose the ECB file loader through `fxrates load <csv>`. Successful loads print a two-line CSV summary: the header `dates,rates`, then the count of dates with at least one stored rate and the number of rates stored.

## Behavior

- A successful load exits `0` and prints the loader’s date and rate counts in CSV format.
- A wrong argument count exits `2`.
- An unreadable file exits `1`.
- A file rejected by the loader exits `3`.
- A failed command writes no standard output and one diagnostic line to standard error.
- The loader validates the complete file before writing, so a rejected file stores nothing.

## Programmatic Acceptance

=== AC load-command-summary ===
Intent: A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output.
Requires: python-package=pytest; scope=test

import csv
import io
from cli.testing import cli_runner

code, out, err = cli_runner("load", "sources/eurofxref-hist_2025-01.csv")
assert code == 0
rows = list(csv.reader(io.StringIO(out)))
assert rows[0] == ["dates", "rates"]
assert rows[1] == ["22", "176"]
=== END AC load-command-summary ===

=== AC load-command-usage ===
Intent: The load command rejects a missing file argument with the source-defined usage exit code.
Requires: python-package=pytest; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("load")
assert code == 2
=== END AC load-command-usage ===

=== AC load-command-operational-error ===
Intent: The load command reports an unreadable file with the source-defined operational exit code.
Requires: python-package=pytest; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("load", "sources/no-such-file.csv")
assert code == 1
=== END AC load-command-operational-error ===

=== AC load-command-rejected-file ===
Intent: A file with an invalid rate is rejected with the source-defined rejected-file exit code.
Requires: python-package=pytest; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("load", "sources/eurofxref-hist_bad.csv")
assert code == 3
=== END AC load-command-rejected-file ===

## User Acceptance

- None.

## Guardrails

- Preserve the loader’s full-file validation and atomicity guarantees.
- On failure, emit no standard output and one diagnostic line to standard error.
- Do not access the database outside the generated persistence library.

## Integrated ticket FEATURE-ECB-Load-Command_refit_001 (c0c125e8-83d8-4a96-b5a8-11ffd8cc6900, created 2026-11-25T03:33:51.448481+00:00)

> Integrated into this Blueprint by explicit integration at 2026-11-25T03:45:14.361187+00:00. Implement this change as part of this Blueprint. Its acceptance criteria are part of this Blueprint's acceptance.

# REFIT: FEATURE-ECB-Load-Command 001 — Read-only CSV validator

| Field | Value |
|-------|-------|
| Blueprint | FEATURE-ECB-Load-Command.md |
| Parent | FEATURE-ECB-Load-Command.md |

This ticket amends `FEATURE-ECB-Load-Command.md`.

Add `./fxrates validate <csv>` to the existing command line. It reuses the complete
ECB CSV validation rules of load without invoking the writing loader, checks every row before
reporting success, and never opens, initializes, creates or changes the configured database,
including on failure. Existing load/init/serve commands and HTTP endpoints keep their behavior.

Valid input exits 0 with exactly `dates,rates\n<dates>,<rates>\n`, counting dates with at least
one rate and non-N/A rates as load does. Invalid CSV exits 3 with empty stdout and a stderr
diagnostic naming the offending one-based physical CSV row. A missing file exits 1 with empty
stdout. A missing argument exits 2. Bad dates, zero/negative rates and short rows are invalid.

=== AC integrated-1a0cc930-1892-54d4-bed6-e73ab170380b ===
Intent: A valid ECB CSV validates with load's counts and exits 0.
Requires: python-package=pytest; scope=test

import tempfile
from pathlib import Path
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "ok.csv"
    path.write_text("Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,4,160\n2025-01-06,6,180\n")
    code, out, err = cli_runner("validate", str(path))
    assert code == 0
    assert out == "dates,rates\n3,6\n"
=== END AC integrated-1a0cc930-1892-54d4-bed6-e73ab170380b ===

=== AC integrated-61eb73de-4401-5db9-8576-3acc818c5095 ===
Intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
Requires: python-package=pytest; scope=test

import tempfile
from pathlib import Path
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "bad.csv"
    path.write_text("Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,0,160\n")
    code, out, err = cli_runner("validate", str(path))
    assert code == 3
    assert out == ""
    assert "3" in err
=== END AC integrated-61eb73de-4401-5db9-8576-3acc818c5095 ===

=== AC integrated-597e3ca7-72ef-52c1-afc7-6a1b9cd2354b ===
Intent: A missing input file exits 1 with empty stdout.
Requires: python-package=pytest; scope=test

import tempfile
from pathlib import Path
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    code, out, err = cli_runner("validate", str(Path(d) / "missing.csv"))
    assert code == 1
    assert out == ""
=== END AC integrated-597e3ca7-72ef-52c1-afc7-6a1b9cd2354b ===

=== AC integrated-7c6b540f-4535-5308-a8b0-ac86f7aa91db ===
Intent: validate without a file argument exits 2.
Requires: python-package=pytest; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("validate")
assert code == 2
=== END AC integrated-7c6b540f-4535-5308-a8b0-ac86f7aa91db ===
