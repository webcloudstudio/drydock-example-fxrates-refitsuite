"""FastAPI application and currency rate routes."""
from __future__ import annotations

import re
from datetime import date
from decimal import Decimal, ROUND_HALF_EVEN

from fastapi import FastAPI, HTTPException, Query

from persistence import open_database
from services.ecb_loader import database_dsn

#: Unbounded history returns at most this many newest points, in ascending date order.
DEFAULT_HISTORY_LIMIT = 100


def _rows(currency: str | None = None):
    """Stored rates, optionally restricted to one currency code (exact match)."""
    db = open_database(database_dsn())
    try:
        if currency is None:
            return db.rates.list()
        return db.rates.list(currency=currency)
    finally:
        db.close()


def _valid_date(value: str) -> str:
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="invalid date") from exc
    if parsed.isoformat() != value:
        raise HTTPException(status_code=422, detail="invalid date")
    return value


def _is_strict(value: str | None) -> bool:
    """Only the literal ``strict=true`` enables strict date resolution."""
    return value == "true"


def _includes_source(value: str | None) -> bool:
    """Only the literal ``include=source`` adds the per-rate ``sources`` map."""
    return value == "source"


def _effective(rows, requested: str | None, strict: bool = False):
    dates = sorted({row.date for row in rows})
    if requested is None:
        requested = "latest"
        chosen = dates[-1] if dates else None
    else:
        _valid_date(requested)
        if strict and requested not in dates:
            raise HTTPException(status_code=404, detail="publication not found")
        chosen = max((item for item in dates if item <= requested), default=None)
    if chosen is None:
        raise HTTPException(status_code=404, detail="publication not found")
    return requested, chosen


def create_app() -> FastAPI:
    """Create the FxRates ASGI application."""
    app = FastAPI()

    @app.get("/health")
    def health(verbose: str | None = Query(None)):
        if _is_strict(verbose):
            return {"status": "ok", "service": "fx-rates"}
        return {"status": "ok"}

    @app.get("/stats")
    def stats(currency: str | None = Query(None)):
        rows = _rows(currency)
        dates = sorted({row.date for row in rows})
        return {"dates": len(dates), "rates": len(rows), "first": dates[0] if dates else None, "last": dates[-1] if dates else None}

    @app.get("/currencies")
    def currencies(prefix: str | None = Query(None)):
        codes = sorted({row.currency for row in _rows()})
        if prefix is not None:
            codes = [code for code in codes if code.startswith(prefix)]
        return {"base": "EUR", "currencies": codes}

    @app.get("/rates/latest")
    def latest_rates(include: str | None = Query(None)):
        return rate_response(None, include=include)

    def rate_response(requested, strict: bool = False, include: str | None = None):
        rows = _rows()
        asked, effective = _effective(rows, requested, strict)
        selected = [row for row in rows if row.date == effective]
        values = {row.currency: row.rate for row in selected}
        body = {"date": effective, "requested": asked, "base": "EUR", "rates": values}
        if _includes_source(include):
            body["sources"] = {row.currency: row.source for row in selected}
        return body

    @app.get("/rates/{requested}")
    def rates_by_date(requested: str, strict: str | None = Query(None), include: str | None = Query(None)):
        return rate_response(requested, _is_strict(strict), include=include)

    @app.get("/convert")
    def convert(from_code: str = Query(alias="from"), to_code: str = Query(alias="to"), amount: str = Query(...), requested: str | None = Query(None, alias="date"), strict: str | None = Query(None)):
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", amount):
            raise HTTPException(status_code=422, detail="invalid amount")
        from_code = from_code.upper()
        to_code = to_code.upper()
        rows = _rows()
        asked, effective = _effective(rows, requested, _is_strict(strict))
        selected = {row.currency: Decimal(row.rate) for row in rows if row.date == effective}
        source = Decimal(1) if from_code == "EUR" else selected.get(from_code)
        target = Decimal(1) if to_code == "EUR" else selected.get(to_code)
        if source is None or target is None:
            raise HTTPException(status_code=404, detail="currency rate not found")
        cross = target / source
        result = Decimal(amount) * target / source
        return {"date": effective, "from": from_code, "to": to_code, "amount": amount,
                "rate": f"{cross.quantize(Decimal('0.000001'), rounding=ROUND_HALF_EVEN):.6f}",
                "result": f"{result.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN):.2f}"}

    @app.get("/history/{code}")
    def history(code: str, start: str | None = None, end: str | None = None, order: str | None = Query(None)):
        if start is not None: _valid_date(start)
        if end is not None: _valid_date(end)
        if order is not None and order not in ("asc", "desc"):
            # Only the literal asc/desc are declared; anything else is a malformed query.
            raise HTTPException(status_code=422, detail="invalid order")
        all_rows = _rows()
        currency_rows = [row for row in all_rows if row.currency == code]
        if not currency_rows:
            raise HTTPException(status_code=404, detail="currency history not found")
        points = [row for row in currency_rows if (start is None or row.date >= start) and (end is None or row.date <= end)]
        points.sort(key=lambda row: row.date)
        if start is None and end is None:
            points = points[-DEFAULT_HISTORY_LIMIT:]
        if not points:
            return {"currency": code, "base": "EUR", "count": 0, "min": None, "max": None, "mean": None, "points": []}
        # Summaries are computed over the ascending point set, so they cannot depend on order.
        numeric = [(Decimal(row.rate), row.rate) for row in points]
        mean = (sum((value for value, _ in numeric), Decimal(0)) / len(numeric)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
        listed = list(reversed(points)) if order == "desc" else points
        return {"currency": code, "base": "EUR", "count": len(points), "min": min(numeric, key=lambda pair: pair[0])[1],
                "max": max(numeric, key=lambda pair: pair[0])[1], "mean": f"{mean:.6f}",
                "points": [{"date": row.date, "rate": row.rate} for row in listed]}

    return app


app = create_app()
