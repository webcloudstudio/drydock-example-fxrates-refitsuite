---
drydock_id: TICKET-004
drydock_subject: Record each rate's source
drydock_description: # Record each rate's source Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional `include=source` query parameter; with 
drydock_create_dtm: 2026-11-25T03:41:02.176861+00:00
drydock_source_dtm: 2026-11-25T03:41:02.176861+00:00
drydock_source: ticket-file
drydock_source_ref: uat-rates-source.md#3572792f36f3@DATABASE.md
drydock_amends: DATABASE.md
drydock_kind: database-private
drydock_operation: change
drydock_status: incorporated
drydock_blueprint_id: 30684e7a-c71f-49e1-b46a-3bef35181bda
drydock_core_id: 279bb521-d2f0-4273-841f-0f4bedaeffcf
drydock_request_id: 37e23c85-3be5-418d-a03e-3d40c66a7a8a
---

## Change

# Record each rate's source Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional `include=source` query parameter; with 



## Source Evidence

# Record each rate's source

Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every
existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional
`include=source` query parameter; with it the response adds `"sources": {<code>: <source>, ...}`
with one entry per returned rate. Without it the response is unchanged.

## Split Scope

Request `uat-rates-source.md#3572792f36f3` names 2 owning Blueprints and is split into one ticket per owner. This ticket implements only the part of the request owned by `DATABASE.md`; the full request prose is kept for context. Sibling tickets: TICKET-005 (FEATURE-API-Rates.md). When a sibling is in the same build, the combined request is implemented across them; do not implement a sibling's part here.

## Acceptance Conditions

To be established during refit matching.

## Impact

Owner: DATABASE.md

## Change Set

```sql
ALTER TABLE rates ADD COLUMN source TEXT NOT NULL DEFAULT 'ECB';
```

## Contract Changes

```markdown
### FEATURE-ECB-001 — Retrieve a rate by publication date and currency

| Field | Value |
|-------|-------|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `rates.get` |
| Compatibility | rebuild |

Input: `RatesGetInput`

| Field | Type |
|-------|------|
| date | str |
| currency | str |

Output: `RatesGetOutput`

| Field | Type |
|-------|------|
| date | str |
| currency | str |
| rate | str |
| source | str |

### FEATURE-ECB-002 — List rates with optional date and currency filters

| Field | Value |
|-------|-------|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `rates.list` |
| Kind | list |
| Match | `date`, `currency` |
| Order | `date` asc, `currency` asc |
| Compatibility | rebuild |

Input: `RatesListInput`

| Field | Type |
|-------|------|
| date | str |
| currency | str |

Output: `RatesListOutput`

| Field | Type |
|-------|------|
| date | str |
| currency | str |
| rate | str |
| source | str |

### FEATURE-ECB-003 — Insert or replace a rate

| Field | Value |
|-------|-------|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `rates.upsert` |
| Kind | upsert |
| Match | `date`, `currency` |
| Compatibility | rebuild |

Input: `RatesUpsertInput`

| Field | Type |
|-------|------|
| date | str |
| currency | str |
| rate | str |

Output: `RatesUpsertOutput`

| Field | Type |
|-------|------|
| date | str |
| currency | str |
| rate | str |
| source | str |

## `rates`

| Field | Type | Notes |
|-------|------|-------|
| date | TEXT NOT NULL | ECB publication date in YYYY-MM-DD form. |
| currency | TEXT NOT NULL | Three-letter uppercase currency code. |
| rate | TEXT NOT NULL | Published ECB rate text, preserved exactly. |
| id | INTEGER PK | Generated surrogate primary key. |
| source | TEXT NOT NULL DEFAULT 'ECB' | Added by TICKET-004-Uat-Rates-Source-DATABASE.md. |

- UNIQUE (date, currency)
- INDEX (currency, date)
```

## Programmatic Acceptance

=== AC rates-source-default ===
Intent: A newly stored rate reads back the default ECB source.
Requires: python-package=pytest; scope=test

from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2099-01-02", currency="ZZZ", rate="0.943")
    row = db.rates.get(date="2099-01-02", currency="ZZZ")
    assert row is not None
    assert row.source == "ECB"
=== END AC rates-source-default ===
````
