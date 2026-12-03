"""Read-only ``fxrates validate`` behavior: same rules as load, no database access."""

import csv
import io

import pytest

from cli.testing import cli_runner
from persistence.testing import committed_session


def _rows(text: str) -> list[list[str]]:
    return list(csv.reader(io.StringIO(text)))


def test_validate_reports_load_counts_for_valid_file(tmp_path):
    path = tmp_path / "ok.csv"
    path.write_text("Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,4,160\n2025-01-06,6,180\n", encoding="utf-8")
    code, out, err = cli_runner("validate", str(path))
    assert code == 0
    assert _rows(out) == [["dates", "rates"], ["3", "6"]]
    assert err == ""


def test_validate_counts_match_load_for_source_fixture():
    code, out, _ = cli_runner("validate", "sources/eurofxref-hist_2025-01.csv")
    assert code == 0
    assert _rows(out) == [["dates", "rates"], ["22", "176"]]


def test_validate_skips_na_cells_and_does_not_count_their_dates(tmp_path):
    path = tmp_path / "na.csv"
    path.write_text("Date,ZZZ,YYY,\n2099-01-05,N/A,1.2500,\n2099-01-06,N/A,N/A,\n", encoding="utf-8")
    code, out, _ = cli_runner("validate", str(path))
    assert code == 0
    assert _rows(out) == [["dates", "rates"], ["1", "1"]]


def test_validate_rejects_invalid_later_row_with_physical_row_number(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,0,160\n", encoding="utf-8")
    code, out, err = cli_runner("validate", str(path))
    assert code == 3
    assert out == ""
    assert "3" in err
    assert err.count("\n") == 1


@pytest.mark.parametrize("content", [
    "Date,ZZZ\n2099-02-30,1\n",
    "Date,ZZZ\n2099-01-01,-1\n",
    "Date,ZZZ\n2099-01-01,0\n",
    "Date,ZZZ\n2099-01-01\n",
    "Date,ZZZ\n2099-01-01,1x\n",
])
def test_validate_rejects_invalid_rows_with_exit_3(tmp_path, content):
    path = tmp_path / "invalid.csv"
    path.write_text(content, encoding="utf-8")
    code, out, err = cli_runner("validate", str(path))
    assert code == 3
    assert out == ""
    assert err.count("\n") == 1


def test_validate_rejects_source_fixture_with_bad_rate():
    code, out, _ = cli_runner("validate", "sources/eurofxref-hist_bad.csv")
    assert code == 3
    assert out == ""


def test_validate_missing_file_exits_1_with_empty_stdout(tmp_path):
    code, out, err = cli_runner("validate", str(tmp_path / "missing.csv"))
    assert code == 1
    assert out == ""
    assert err.count("\n") == 1


def test_validate_without_argument_exits_2():
    code, out, _ = cli_runner("validate")
    assert code == 2
    assert out == ""


def test_validate_with_extra_argument_exits_2(tmp_path):
    path = tmp_path / "ok.csv"
    path.write_text("Date,ZZZ\n2099-01-01,1\n", encoding="utf-8")
    code, out, _ = cli_runner("validate", str(path), str(path))
    assert code == 2
    assert out == ""


def test_validate_never_creates_configured_database(tmp_path, monkeypatch):
    store = tmp_path / "never-created.db"
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("DATABASE_PATH", str(store))
    ok = tmp_path / "ok.csv"
    ok.write_text("Date,ZZZ\n2099-01-01,1\n", encoding="utf-8")
    bad = tmp_path / "bad.csv"
    bad.write_text("Date,ZZZ\n2099-01-01,0\n", encoding="utf-8")
    assert cli_runner("validate", str(ok))[0] == 0
    assert cli_runner("validate", str(bad))[0] == 3
    assert cli_runner("validate", str(tmp_path / "missing.csv"))[0] == 1
    assert not store.exists()


def test_validate_stores_no_rows_even_when_valid(tmp_path):
    path = tmp_path / "ok.csv"
    path.write_text("Date,ZZZ\n2099-03-01,1.5\n", encoding="utf-8")
    assert cli_runner("validate", str(path))[0] == 0
    with committed_session() as db:
        assert db.rates.get(date="2099-03-01", currency="ZZZ") is None
