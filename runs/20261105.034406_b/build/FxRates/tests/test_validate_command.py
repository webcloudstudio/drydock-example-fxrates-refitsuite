"""Read-only CSV validation command behavior."""

from unittest.mock import patch

from cli.testing import cli_runner


def test_validate_command_reports_counts_without_opening_database(tmp_path):
    path = tmp_path / "ok.csv"
    path.write_text(
        "Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,4,160\n2025-01-06,6,180\n",
        encoding="utf-8",
    )
    with patch("services.ecb_loader.open_database", side_effect=AssertionError):
        code, out, err = cli_runner("validate", str(path))
    assert code == 0
    assert out == "dates,rates\n3,6\n"
    assert err == ""


def test_validate_command_rejects_a_later_invalid_row(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text(
        "Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,0,160\n",
        encoding="utf-8",
    )
    code, out, err = cli_runner("validate", str(path))
    assert code == 3
    assert out == ""
    assert "3" in err


def test_validate_command_reports_missing_file_without_output(tmp_path):
    code, out, err = cli_runner("validate", str(tmp_path / "missing.csv"))
    assert code == 1
    assert out == ""
    assert err.count("\n") == 1


def test_validate_command_requires_one_path():
    assert cli_runner("validate")[0] == 2
    assert cli_runner("validate", "one.csv", "two.csv")[0] == 2
