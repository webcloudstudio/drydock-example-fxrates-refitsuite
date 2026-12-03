"""Refit suite: one phase per Refit path, each changes, refits, builds and checks Refit state."""

from __future__ import annotations

import contextlib
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path

import check

KIT = Path(__file__).resolve().parents[1]
ECB = KIT / "sources/eurofxref-hist_2025-01.csv"

HISTORY = "GET /history/{code}"
CURRENCIES = "GET /currencies"
RATES = "GET /rates/{date}"
CONVERT = "GET /convert"
HEALTH = "GET /health"
LOAD = "fxrates load"

OLD = "uat-history-default-100"
PREFIX = "uat-currencies-prefix"
VALIDATOR_REQUEST = "6f1d2c1e-3b0a-4c55-9a51-0c6f3d8e7a02"
VALIDATOR_ACS = ("validate-valid", "validate-later-row", "validate-missing", "validate-usage")
SERVICE_A = ("uat-health-service-a", "fxrates", "0b6c3a52-6f0e-4a8e-9d43-2a7b1f5e9c01")
SERVICE_B = ("uat-health-service-b", "fx-rates", "0b6c3a52-6f0e-4a8e-9d43-2a7b1f5e9c02")
COLOR_A = ("uat-stats-color-blue", "blue", "5d2e8f14-7a3b-4c6d-8e9f-0a1b2c3d4e01")
COLOR_B = ("uat-stats-color-orange", "orange", "5d2e8f14-7a3b-4c6d-8e9f-0a1b2c3d4e02")
STATS_REQUEST = "9a4b7c1d-2e3f-4a5b-8c6d-7e8f9a0b1c03"
AS_HTTP = (
    "Requires: python-package=fastapi; scope=test\nRequires: python-package=httpx2; scope=test"
)


def require(value, message):
    if not value:
        raise RuntimeError(message)


# Manifest and records -----------------------------------------------------------------------


def context():
    target = Path(os.environ["UAT_TARGET_DIR"])
    run = Path(os.environ["UAT_RUN"])
    return target, run, run / "evidence" / "refit-scenario.json"


def manifest():
    target, _, _ = context()
    return (target / "MANIFEST.md").read_text()


def owner(text, route=HISTORY):
    # Only providers own the route; references in consumes are not ownership.
    owners = set()
    for block in re.split(r"(?m)^## story\b", text):
        provides = re.search(r"(?m)^provides:\s*(.+)$", block)
        implements = re.search(r"(?m)^implements:\s*(.+)$", block)
        if provides and implements and route in [v.strip() for v in provides[1].split(",")]:
            owners.update(v.strip() for v in implements[1].split(",") if v.strip())
    require(len(owners) == 1, f"expected one Manifest owner for {route}, found {sorted(owners)}")
    name = owners.pop()
    require(Path(name).name == name and name.endswith(".md"), "invalid owner path")
    return name


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def stories(text=None):
    """Manifest story blocks as {implements, state}; scheduler fields only."""
    out = []
    for block in re.split(r"(?m)^## story\b", text if text is not None else manifest())[1:]:
        implements = re.search(r"(?m)^implements:\s*(.+)$", block)
        state = re.search(r"(?m)^state:\s*(.+)$", block)
        out.append({
            "implements": [v.strip() for v in implements[1].split(",")] if implements else [],
            "state": state[1].strip() if state else "",
        })
    return out


def pending(text=None):
    return [s for s in stories(text) if s["state"].startswith("pending")]


def amended(name, blueprint):
    """The Core Blueprint a scheduled file changes: tickets resolve to the Blueprint they amend."""
    refit = re.fullmatch(r"(.+)_refit_\d+\.md", name)
    if refit:
        return f"{refit[1]}.md"
    path = blueprint / name
    if name.startswith("changes/") and path.exists():
        found = re.search(r"(?m)^drydock_amends:\s*(\S+)\s*$", path.read_text())
        require(found, f"change ticket {name} names no amended Blueprint")
        return found[1]
    return name


def scheduled_cores(text=None):
    target, _, _ = context()
    return {
        amended(name, target / "blueprint")
        for story in pending(text)
        for name in story["implements"]
    }


def registry():
    target, _, _ = context()
    latest = {}
    for r in rows(target / "refit/specifications.jsonl"):
        if r.get("event") == "revision":
            latest[r["blueprint_id"]] = r
    return latest


def ticket_criterion(local_id):
    """The one ticket revision carrying a criterion label; owners come from records only."""
    matches = [
        (r, c)
        for r in registry().values()
        if r.get("role") == "ticket"
        for c in r.get("criteria", [])
        if c.get("local_id") == local_id
    ]
    require(len(matches) == 1, f"expected one ticket carrying {local_id}, found {len(matches)}")
    return matches[0]


def published_supersessions():
    target, _, _ = context()
    shown = subprocess.run(
        ["git", "-C", str(target), "show", "HEAD:refit/criteria.jsonl"],
        capture_output=True,
        text=True,
        check=False,
    )
    if shown.returncode != 0:
        return []
    return [
        r
        for r in (json.loads(line) for line in shown.stdout.splitlines() if line.strip())
        if r.get("kind") == "supersession"
    ]


def drydock(*args, stdin=None):
    """Deterministic, model-free Refit verbs whose arguments are only known at run time."""
    result = subprocess.run(
        [sys.executable, "-m", "drydock", *map(str, args)],
        input=stdin,
        capture_output=True,
        text=True,
        timeout=600,
        check=False,
    )
    print(f"$ drydock {' '.join(map(str, args))} -> {result.returncode}")
    print(result.stdout, end="")
    print(result.stderr, end="", file=sys.stderr)
    return result


def add_ticket(route, request_id, title, prose, *criteria):
    out = drydock(
        "refit",
        "add",
        os.environ["UAT_TARGET"],
        owner(manifest(), route),
        "-",
        "--request-id",
        request_id,
        stdin=f"# {title}\n\n{prose}\n\n" + "\n".join(criteria),
    )
    require(out.returncode == 0, f"refit add failed: {title}")


def inbox(name, title, prose, *criteria):
    """Plain text: a request dropped in the change inbox. Refit finds its owner."""
    target, _, _ = context()
    from drydock.ticket_paths import managed_ticket_directory

    directory = managed_ticket_directory(target)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{name}.md"
    require(not path.exists(), f"plain-text request already exists: {name}")
    path.write_text(f"# {title}\n\n{prose}\n\n" + "\n".join(criteria))
    print(f"Prepared plain-text change request {name}")


def edit_core(route, heading, prose, *criteria):
    """Blueprint edit: append a section and its criteria to the route's Core Blueprint."""
    target, _, _ = context()
    path = target / "blueprint" / owner(manifest(), route)
    text = path.read_text()
    require(f"## {heading}" not in text, f"already applied: {heading}")
    path.write_text(f"{text.rstrip()}\n\n## {heading}\n\n{prose}\n\n" + "\n".join(criteria))
    print(f"Prepared direct edit of {path.name}")


def edit_database(anchor, addition):
    target, _, _ = context()
    path = target / "blueprint" / "DATABASE.md"
    text = path.read_text()
    require(anchor in text, f"DATABASE anchor not found: {anchor}")
    require(addition not in text, f"DATABASE already has: {addition}")
    path.write_text(text.replace(anchor, anchor + "\n" + addition, 1))
    print(f"Prepared DATABASE edit: {addition}")


def ac(name, intent, body, requires=AS_HTTP):
    return f"=== AC {name} ===\nIntent: {intent}\n{requires}\n\n{body.strip()}\n=== END AC {name} ===\n"


# Criteria -----------------------------------------------------------------------------------


def history_criterion(name=OLD, limit=100):
    return ac(
        name,
        f"Unbounded currency history returns the newest {limit} points when more are available.",
        f"""
from datetime import date, timedelta
from app_server.testing import web_client
from persistence.testing import db_session

start = date(2098, 1, 1)
with db_session() as db:
    for n in range(201):
        db.rates.upsert(date=(start + timedelta(days=n)).isoformat(), currency="QZX", rate="2")
response = web_client().get("/history/QZX")
assert response.status_code == 200
body = response.json()
assert body["count"] == {limit}
assert len(body["points"]) == {limit}
assert body["points"][0]["date"] == (start + timedelta(days=201 - {limit})).isoformat()
assert body["points"][-1]["date"] == (start + timedelta(days=200)).isoformat()
""",
    )


def validator_criteria():
    rows_ok = "Date,USD,JPY\\n2025-01-02,2,150\\n2025-01-03,4,160\\n2025-01-06,6,180\\n"
    rows_bad = "Date,USD,JPY\\n2025-01-02,2,150\\n2025-01-03,0,160\\n"
    common = "import tempfile\nfrom pathlib import Path\nfrom cli.testing import cli_runner\n"
    cli = "Requires: python-package=pytest; scope=test"
    return [
        ac(
            "validate-valid",
            "A valid ECB CSV validates with load's counts and exits 0.",
            f"""{common}
with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "ok.csv"
    path.write_text("{rows_ok}")
    code, out, err = cli_runner("validate", str(path))
    assert code == 0
    assert out == "dates,rates\\n3,6\\n"
""",
            cli,
        ),
        ac(
            "validate-later-row",
            "An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.",
            f"""{common}
with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "bad.csv"
    path.write_text("{rows_bad}")
    code, out, err = cli_runner("validate", str(path))
    assert code == 3
    assert out == ""
    assert "3" in err
""",
            cli,
        ),
        ac(
            "validate-missing",
            "A missing input file exits 1 with empty stdout.",
            f"""{common}
with tempfile.TemporaryDirectory() as d:
    code, out, err = cli_runner("validate", str(Path(d) / "missing.csv"))
    assert code == 1
    assert out == ""
""",
            cli,
        ),
        ac(
            "validate-usage",
            "validate without a file argument exits 2.",
            """
from cli.testing import cli_runner

code, out, err = cli_runner("validate")
assert code == 2
""",
            cli,
        ),
    ]


VALIDATOR_PROSE = """Add `./fxrates validate <csv>` to the existing command line. It reuses the complete
ECB CSV validation rules of load without invoking the writing loader, checks every row before
reporting success, and never opens, initializes, creates or changes the configured database,
including on failure. Existing load/init/serve commands and HTTP endpoints keep their behavior.

Valid input exits 0 with exactly `dates,rates\\n<dates>,<rates>\\n`, counting dates with at least
one rate and non-N/A rates as load does. Invalid CSV exits 3 with empty stdout and a stderr
diagnostic naming the offending one-based physical CSV row. A missing file exits 1 with empty
stdout. A missing argument exits 2. Bad dates, zero/negative rates and short rows are invalid."""

PREFIX_PROSE = """Change GET /currencies: accept an optional `prefix` query parameter. When it is
supplied, return only the currencies whose code starts with that prefix, still ascending. Without
it the response is unchanged. `base` is always `EUR`."""

STRICT_PROSE = """Both GET /rates/{date} and GET /convert accept an optional `strict=true` query
parameter. With it, a requested date that has no publication of its own returns 404 instead of
falling back to the latest earlier publication. Without it, both responses are unchanged.
`/rates/latest` and `/convert` without `date` ignore `strict`."""

SLACK_PROSE = """Add a separate Slack bot service. It runs as its own process, authenticates to
Slack with a bot token, answers the `/fx <from> <to>` slash command in any channel with the
converted rate, and posts a daily summary message to a configured channel."""

SOURCE_PROSE = """Add a `source` column to the rates table: TEXT NOT NULL DEFAULT 'ECB'. Every
existing and loaded rate gets `ECB`. GET /rates/{date} and GET /rates/latest accept an optional
`include=source` query parameter; with it the response adds `"sources": {<code>: <source>, ...}`
with one entry per returned rate. Without it the response is unchanged."""

LOWERCASE_PROSE = """GET /convert accepts currency codes in any letter case. `from=usd&to=gbp` is
treated exactly as `from=USD&to=GBP`, and the response echoes the codes in upper case."""

ORDER_PROSE = """Change GET /history/{code}: accept an optional `order` query parameter, `asc` or
`desc`. `desc` returns the same points newest first. `asc` and no parameter keep ascending order.
`count`, `min`, `max` and `mean` do not depend on order."""

STATS_PROSE = """Change GET /stats: accept an optional `currency` query parameter. With it, `dates`,
`rates`, `first` and `last` count only that currency's stored rates. Without it the response is
unchanged."""


def health_prose(service):
    return f"""Change GET /health: accept an optional `verbose=true` query parameter. With it the
response is exactly `{{"status": "ok", "service": "{service}"}}`. Without it the response is
unchanged."""


def color_prose(color):
    return f"""Change GET /stats: accept an optional `verbose=true` query parameter. With it the
response adds `"color": "{color}"` to the unchanged statistics. Without it the response is
unchanged."""


def health_criterion(name, service):
    return ac(
        name,
        f"Verbose health names the service {service}; plain health is unchanged.",
        f"""
from app_server.testing import web_client

client = web_client()
assert client.get("/health?verbose=true").json() == {{"status": "ok", "service": "{service}"}}
assert client.get("/health").json() == {{"status": "ok"}}
""",
    )


def color_criterion(name, color):
    return ac(
        name,
        f"Verbose stats report the color {color}; plain stats are unchanged.",
        f"""
from app_server.testing import web_client

client = web_client()
plain = client.get("/stats").json()
verbose = client.get("/stats?verbose=true").json()
assert "color" not in plain
assert verbose == {{**plain, "color": "{color}"}}
""",
    )


def prefix_criterion():
    return ac(
        PREFIX,
        "The prefix query parameter filters the currency list; without it the list is unchanged.",
        """
from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    for currency in ("QQA", "QQB", "QXA"):
        db.rates.upsert(date="2096-01-02", currency=currency, rate="2")
client = web_client()
body = client.get("/currencies?prefix=QQ").json()
assert body["base"] == "EUR"
assert body["currencies"] == ["QQA", "QQB"]
everything = client.get("/currencies").json()["currencies"]
assert {"QQA", "QQB", "QXA"} <= set(everything)
assert everything == sorted(everything)
""",
    )


def strict_criteria():
    seed = """
from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2097-03-03", currency="USD", rate="2")
    db.rates.upsert(date="2097-03-03", currency="GBP", rate="4")
client = web_client()
"""
    return [
        ac(
            "uat-rates-strict",
            "Strict rates refuse a date without its own publication; plain rates fall back.",
            seed
            + """
assert client.get("/rates/2097-03-04?strict=true").status_code == 404
assert client.get("/rates/2097-03-03?strict=true").json()["date"] == "2097-03-03"
assert client.get("/rates/2097-03-04").json()["date"] == "2097-03-03"
""",
        ),
        ac(
            "uat-convert-strict",
            "Strict convert refuses a date without its own publication; plain convert falls back.",
            seed
            + """
url = "/convert?from=USD&to=GBP&amount=1&date=2097-03-04"
assert client.get(url + "&strict=true").status_code == 404
assert client.get(url).json()["date"] == "2097-03-03"
""",
        ),
    ]


def source_criterion():
    return ac(
        "uat-rates-source",
        "Rates with include=source report each rate's source; plain rates are unchanged.",
        """
from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2097-05-05", currency="USD", rate="2")
    db.rates.upsert(date="2097-05-05", currency="GBP", rate="4")
client = web_client()
body = client.get("/rates/2097-05-05?include=source").json()
assert body["sources"] == {code: "ECB" for code in body["rates"]}
assert "sources" not in client.get("/rates/2097-05-05").json()
""",
    )


def batch_criteria():
    seed = """
from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    for day, usd in (("2097-07-01", "2"), ("2097-07-02", "3"), ("2097-07-03", "4")):
        db.rates.upsert(date=day, currency="USD", rate=usd)
        db.rates.upsert(date=day, currency="GBP", rate="8")
client = web_client()
"""
    return {
        "lowercase": ac(
            "uat-convert-lowercase",
            "Convert accepts lower-case codes and echoes them in upper case.",
            seed
            + """
upper = client.get("/convert?from=USD&to=GBP&amount=1&date=2097-07-02").json()
lower = client.get("/convert?from=usd&to=gbp&amount=1&date=2097-07-02").json()
assert lower == upper
assert lower["from"] == "USD" and lower["to"] == "GBP"
""",
        ),
        "order": ac(
            "uat-history-order",
            "History order=desc returns the same points newest first.",
            seed
            + """
plain = client.get("/history/USD?start=2097-07-01&end=2097-07-03").json()
desc = client.get("/history/USD?start=2097-07-01&end=2097-07-03&order=desc").json()
assert desc["points"] == list(reversed(plain["points"]))
assert {k: desc[k] for k in ("count", "min", "max", "mean")} == {
    k: plain[k] for k in ("count", "min", "max", "mean")
}
""",
        ),
        "stats": ac(
            "uat-stats-currency",
            "Stats for one currency count only that currency's rates.",
            seed
            + """
body = client.get("/stats?currency=USD").json()
assert body["rates"] <= body["dates"]
assert body["dates"] >= 3
assert "dates" in client.get("/stats").json()
""",
        ),
    }


# Phase changes ------------------------------------------------------------------------------


def r01_change():
    edit_core(
        HISTORY,
        "Default history limit",
        "When no bounds are supplied, return at most the newest 100 points in ascending date "
        "order. Calculate count and statistics over the returned points. All other history "
        "behavior remains unchanged.",
        history_criterion(),
    )


def r02_change():
    add_ticket(
        LOAD, VALIDATOR_REQUEST, "Read-only CSV validator", VALIDATOR_PROSE, *validator_criteria()
    )


def r03_change():
    inbox(PREFIX, "Filter currencies by prefix", PREFIX_PROSE, prefix_criterion())


def r04_change():
    inbox(
        "uat-strict-dates", "Strict dates for rates and convert", STRICT_PROSE, *strict_criteria()
    )


def r05_change():
    inbox("uat-slack-bot", "Slack bot service", SLACK_PROSE)


def r06a_change():
    name, service, request = SERVICE_A
    add_ticket(
        HEALTH, request, "Verbose health", health_prose(service), health_criterion(name, service)
    )


def r06b_change():
    name, service, request = SERVICE_B
    add_ticket(
        HEALTH,
        request,
        "Rename the service",
        health_prose(service),
        health_criterion(name, service),
    )


def r07_change():
    for name, color, request in (COLOR_A, COLOR_B):
        add_ticket(
            HEALTH,
            request,
            f"Stats color {color}",
            color_prose(color),
            color_criterion(name, color),
        )


def r08_change():
    edit_database("- UNIQUE (date, currency)", "- INDEX (currency, date)")


def r09_change():
    inbox("uat-rates-source", "Record each rate's source", SOURCE_PROSE, source_criterion())


def r10_change():
    criteria = batch_criteria()
    edit_core(CONVERT, "Currency code case", LOWERCASE_PROSE, criteria["lowercase"])
    inbox("uat-history-order", "History order", ORDER_PROSE, criteria["order"])
    add_ticket(HEALTH, STATS_REQUEST, "Stats per currency", STATS_PROSE, criteria["stats"])


def r11_integrate():
    """Fold the built validator and service tickets into their Core Blueprints."""
    for local_id, route in ((VALIDATOR_ACS[0], LOAD), (SERVICE_B[0], HEALTH)):
        row, _ = ticket_criterion(local_id)
        args = ["refit", "integrate", os.environ["UAT_TARGET"], owner(manifest(), route)]
        result = drydock(*args, "--ticket", row["blueprint_id"])
        require(result.returncode == 0, f"refit integrate failed for {local_id}")


# Refit-state checks -------------------------------------------------------------------------


def scheduled(*expected):
    """The Core Blueprints the refit reset are exactly the expected ones.

    Each argument is a Manifest route or a Blueprint file name; a trailing `?` marks it optional.
    """
    text = manifest()
    required, optional = set(), set()
    for item in expected:
        name = item.rstrip("?")
        resolved = name if name.endswith(".md") else owner(text, name)
        (optional if item.endswith("?") else required).add(resolved)
    found = scheduled_cores(text)
    require(required <= found, f"refit did not schedule {sorted(required - found)}")
    extra = found - required - optional
    require(not extra, f"refit scheduled unrelated Blueprints {sorted(extra)}")
    print(f"PASS scheduled exactly {sorted(found)}")


def nothing_owed():
    owed = sorted(scheduled_cores())
    require(not owed, f"work is scheduled: {owed}")
    print("PASS nothing to build")


def superseded():
    """Ticket A's criterion is retired by ticket B's in published evidence."""
    _, a = ticket_criterion(SERVICE_A[0])
    _, b = ticket_criterion(SERVICE_B[0])
    events = published_supersessions()
    require(
        any(
            e["criterion_id"] == a["criterion_id"]
            and e["replacement_criterion_id"] == b["criterion_id"]
            and e.get("state") == "SUPERSEDED"
            for e in events
        ),
        f"no published supersession of {SERVICE_A[0]} by {SERVICE_B[0]}",
    )
    print(f"PASS {SERVICE_A[0]} SUPERSEDED by {SERVICE_B[0]}")


def unresolved():
    """A conflict inside one build is never published as a supersession."""
    ids = {ticket_criterion(name)[1]["criterion_id"] for name, _, _ in (COLOR_A, COLOR_B)}
    leaked = [
        e
        for e in published_supersessions()
        if {e["criterion_id"], e["replacement_criterion_id"]} & ids
    ]
    require(not leaked, "an unresolved conflict was published as a supersession")
    print("PASS conflicting criteria failed the build and nothing was published")


def integrated(core):
    """A direct edit rolled every ticket on the Core into it: LOGICAL_DELETE, story closed."""
    target, _, _ = context()
    latest = registry()
    cores = [r for r in latest.values() if r.get("role") == "core" and Path(r["source_path"]).name == core]
    require(len(cores) == 1, f"expected one Core {core}, found {len(cores)}")
    core_id = cores[0]["blueprint_id"]
    tickets = [r for r in latest.values() if r.get("role") == "ticket" and r["core_id"] == core_id]
    require(tickets, f"{core} has no tickets to integrate")
    events = {
        r["blueprint_id"]: r
        for r in rows(target / "refit/specifications.jsonl")
        if r.get("event") == "integrated"
    }
    text = (target / "blueprint" / core).read_text()
    states = {
        Path(name).name: story["state"] for story in stories() for name in story["implements"]
    }
    for ticket in tickets:
        name = Path(ticket["source_path"]).name
        event = events.get(ticket["blueprint_id"])
        require(event and event.get("reason") == "direct Core edit", f"{name} is not LOGICAL_DELETE")
        require(
            f"## Integrated ticket {Path(name).stem} ({ticket['blueprint_id']}, created " in text,
            f"{core} does not carry {name}",
        )
        state = states.get(name, "closed/implemented")
        require(state == "closed/implemented", f"{name} story is {state}")
    print(f"PASS {core} integrated {sorted(Path(t['source_path']).name for t in tickets)}")


# Live checks --------------------------------------------------------------------------------


@contextlib.contextmanager
def serve(app, env, dataset):
    """Load one dataset into a fresh store and serve it; yields the base URL."""
    with tempfile.TemporaryDirectory(prefix="fxrates-suite-") as scratch:
        root = Path(scratch)
        env = {**env, "DATABASE_URL": str(root / "rates.db")}
        check.expect(check.command(app, env, "init"), 0, "")
        if dataset == "synthetic":
            source = root / "history.csv"
            start = date(2020, 1, 1)
            source.write_text(
                "Date,USD,UAH\n" + "".join(f"{start + timedelta(days=n)},2,3\n" for n in range(201))
            )
            check.expect(check.command(app, env, "load", source), 0, "dates,rates\n201,402\n")
        else:
            check.expect(check.command(app, env, "load", ECB), 0, "dates,rates\n22,176\n")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        with tempfile.TemporaryFile(mode="w+") as log:
            server = subprocess.Popen(
                [str(app / "fxrates"), "serve", "--port", str(port)],
                cwd=app,
                env=env,
                stdout=log,
                stderr=log,
                start_new_session=True,
            )
            try:
                base = f"http://127.0.0.1:{port}"
                deadline = time.monotonic() + 30
                while True:
                    try:
                        if check.request(base, "/health")[0] == 200:
                            break
                    except OSError:
                        pass
                    require(
                        server.poll() is None and time.monotonic() < deadline,
                        "server failed to start",
                    )
                    time.sleep(0.1)
                yield base
            finally:
                if server.poll() is None:
                    os.killpg(server.pid, signal.SIGTERM)
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(server.pid, signal.SIGKILL)
                    server.wait(timeout=5)


def get(base, path, status=200):
    code, body = check.request(base, path)
    require(code == status, f"GET {path}: status {code}, expected {status}")
    return body


def live_r01(synthetic, ecb, app, env):
    body = get(synthetic, "/history/USD")
    start = date(2020, 1, 1)
    require(body["count"] == 100 and len(body["points"]) == 100, "R01: wrong default limit")
    require(
        body["points"][0]["date"] == (start + timedelta(days=101)).isoformat()
        and body["points"][-1]["date"] == (start + timedelta(days=200)).isoformat(),
        "R01: wrong history window",
    )
    print("PASS R01 Blueprint edit: history default limit 100")


def live_r02(synthetic, ecb, app, env):
    check.validator(app, env)
    print("PASS R02 ticket: read-only CSV validator")


def live_r03(synthetic, ecb, app, env):
    require(
        get(synthetic, "/currencies?prefix=US") == {"base": "EUR", "currencies": ["USD"]},
        "R03: prefix filter wrong",
    )
    require(
        get(synthetic, "/currencies") == {"base": "EUR", "currencies": ["UAH", "USD"]},
        "R03: unfiltered list changed",
    )
    print("PASS R03 plain text, one owner: currencies prefix filter")


def live_r04(synthetic, ecb, app, env):
    get(ecb, "/rates/2025-01-18?strict=true", 404)
    require(get(ecb, "/rates/2025-01-17?strict=true")["date"] == "2025-01-17", "R04: strict rates")
    require(get(ecb, "/rates/2025-01-18")["date"] == "2025-01-17", "R04: plain rates changed")
    url = "/convert?from=USD&to=GBP&amount=100&date=2025-01-18"
    get(ecb, url + "&strict=true", 404)
    require(get(ecb, url)["date"] == "2025-01-17", "R04: plain convert changed")
    print("PASS R04 plain text, two owners: strict dates on rates and convert")


def live_r06a(synthetic, ecb, app, env):
    require(
        get(synthetic, "/health?verbose=true") == {"status": "ok", "service": SERVICE_A[1]},
        "R06A: verbose health is not ticket A's",
    )
    require(get(synthetic, "/health") == {"status": "ok"}, "R06A: plain health changed")
    print("PASS R06A ticket A: verbose health")


def live_r06b(synthetic, ecb, app, env):
    require(
        get(synthetic, "/health?verbose=true") == {"status": "ok", "service": SERVICE_B[1]},
        "R06B: verbose health is not ticket B's",
    )
    require(get(synthetic, "/health") == {"status": "ok"}, "R06B: plain health changed")
    print("PASS R06B supersede: ticket B governs verbose health")


def live_r09(synthetic, ecb, app, env):
    body = get(ecb, "/rates/2025-01-17?include=source")
    require(body["sources"] == {code: "ECB" for code in body["rates"]}, "R09: sources wrong")
    require("sources" not in get(ecb, "/rates/2025-01-17"), "R09: plain rates changed")
    print("PASS R09 database, caller-visible: rates report their source")


def live_r10(synthetic, ecb, app, env):
    upper = get(ecb, "/convert?from=USD&to=GBP&amount=100&date=2025-01-17")
    require(
        get(ecb, "/convert?from=usd&to=gbp&amount=100&date=2025-01-17") == upper,
        "R10: lower-case convert differs",
    )
    plain = get(ecb, "/history/USD")
    desc = get(ecb, "/history/USD?order=desc")
    require(desc["points"] == list(reversed(plain["points"])), "R10: history desc wrong")
    everything = get(ecb, "/stats")
    usd = get(ecb, "/stats?currency=USD")
    require(
        usd == {**everything, "rates": everything["dates"]},
        f"R10: stats per currency wrong: {usd}",
    )
    print("PASS R10 minor batch: lower-case convert, history order, stats per currency")


LIVE = {
    "R01": live_r01,
    "R02": live_r02,
    "R03": live_r03,
    "R04": live_r04,
    "R06A": live_r06a,
    "R06B": live_r06b,
    "R09": live_r09,
    "R10": live_r10,
}


def test(through):
    """The 35-check suite plus every live check up to and including the named phase."""
    app = Path(os.environ["UAT_APP"]).resolve()
    env = {**os.environ, "PATH": str(app / ".venv/bin") + os.pathsep + os.environ.get("PATH", "")}
    require(through in LIVE, f"no live check for {through}")
    check.original(app, env)
    # Ticket A's behavior is retired once ticket B lands; only its own phase checks it.
    phases = [p for p in LIVE if p <= through and (p != "R06A" or through == "R06A")]
    with serve(app, env, "synthetic") as synthetic, serve(app, env, "ecb") as ecb:
        for phase in phases:
            LIVE[phase](synthetic, ecb, app, env)


MODES = {
    "R01-change": r01_change,
    "R02-change": r02_change,
    "R03-change": r03_change,
    "R04-change": r04_change,
    "R05-change": r05_change,
    "R06A-change": r06a_change,
    "R06B-change": r06b_change,
    "R07-change": r07_change,
    "R08-change": r08_change,
    "R09-change": r09_change,
    "R10-change": r10_change,
    "R11-integrate": r11_integrate,
    "scheduled": scheduled,
    "nothing-owed": nothing_owed,
    "superseded": superseded,
    "integrated": integrated,
    "unresolved": unresolved,
    "test": test,
}


def main():
    MODES[sys.argv[1]](*sys.argv[2:])


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
