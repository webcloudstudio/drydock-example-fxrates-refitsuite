"""Complete-file validation and loading for ECB history CSV files."""
from __future__ import annotations

import os
from pathlib import Path

from persistence import open_database
from services.ecb_validation import count_parsed, parse_ecb_file


def database_dsn() -> str:
    return os.environ.get("DATABASE_URL") or os.environ.get("DATABASE_PATH") or "data/app.db"


def load_ecb_file(path: str | Path) -> tuple[int, int]:
    """Validate a whole ECB CSV, then upsert accepted rates; return date and rate counts."""
    parsed = parse_ecb_file(path)
    db = open_database(database_dsn())
    try:
        for date_text, currency, rate in parsed:
            db.rates.upsert(date=date_text, currency=currency, rate=rate)
    finally:
        db.close()
    return count_parsed(parsed)
