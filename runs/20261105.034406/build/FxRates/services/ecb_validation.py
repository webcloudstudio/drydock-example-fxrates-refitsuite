"""Complete-file ECB CSV validation shared by ``load`` and ``validate``.

This module never opens a database. Callers that store rows do so only after
``validate_ecb_file`` has accepted the whole file.
"""
from __future__ import annotations

import csv
import re
from datetime import date
from pathlib import Path

RATE = re.compile(r"[0-9]+(?:\.[0-9]+)?\Z")
CURRENCY = re.compile(r"[A-Z]{3}\Z")


def parse_ecb_file(path: str | Path) -> list[tuple[str, str, str]]:
    """Validate every row of an ECB CSV and return the stored ``(date, currency, rate)`` triples.

    Rates are returned exactly as spelled in the file. ``N/A`` cells are skipped.
    Raises ``OSError`` when the file cannot be read and ``ValueError`` when any
    row or the header is invalid. Line numbers are one-based CSV rows, header included.
    """
    try:
        with Path(path).open("r", newline="", encoding="utf-8-sig") as stream:
            rows = list(csv.reader(stream))
    except (OSError, UnicodeError, csv.Error) as exc:
        raise OSError(f"cannot read ECB file: {exc}") from exc
    if not rows:
        raise ValueError("CSV is empty")
    header = rows[0]
    if header and header[-1] == "":
        header = header[:-1]
    if len(header) < 2 or header[0] != "Date" or any(not CURRENCY.fullmatch(c) for c in header[1:]) or len(set(header[1:])) != len(header[1:]):
        raise ValueError("invalid ECB header")
    parsed: list[tuple[str, str, str]] = []
    seen_dates: set[str] = set()
    for line_number, raw in enumerate(rows[1:], start=2):
        values = list(raw)
        if values and values[-1] == "":
            values.pop()
        if len(values) != len(header):
            raise ValueError(f"invalid row width on line {line_number}")
        date_text = values[0]
        try:
            parsed_date = date.fromisoformat(date_text)
        except ValueError as exc:
            raise ValueError(f"invalid date on line {line_number}") from exc
        if parsed_date.isoformat() != date_text or date_text in seen_dates:
            raise ValueError(f"invalid or duplicate date on line {line_number}")
        seen_dates.add(date_text)
        for currency, rate in zip(header[1:], values[1:], strict=True):
            if rate == "N/A":
                continue
            if not RATE.fullmatch(rate) or not any(ch != "0" and ch != "." for ch in rate):
                raise ValueError(f"invalid rate on line {line_number}")
            parsed.append((date_text, currency, rate))
    return parsed


def count_parsed(parsed: list[tuple[str, str, str]]) -> tuple[int, int]:
    """Return ``(dates with at least one rate, rates)`` for parsed triples."""
    return len({d for d, _, _ in parsed}), len(parsed)


def validate_ecb_file(path: str | Path) -> tuple[int, int]:
    """Validate a whole ECB CSV without writing anywhere; return ``(dates, rates)``."""
    return count_parsed(parse_ecb_file(path))
