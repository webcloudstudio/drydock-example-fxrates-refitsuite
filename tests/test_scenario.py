"""Deterministic scenario checks use private temporary data only."""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
spec = importlib.util.spec_from_file_location(
    "refit_scenario", Path(__file__).with_name("scenario.py")
)
scenario = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scenario)

KIT = Path(__file__).resolve().parents[1]

MANIFEST = """## story 1: rates
implements: FEATURE-Rates.md
provides: GET /rates/{date}, GET /rates/latest
state: closed/implemented
## story 2: convert
implements: FEATURE-Convert.md
provides: GET /convert
state: closed/implemented
## story 3: ticket
implements: changes/TICKET-001-Strict.md
state: pending
## story 4: refit ticket
implements: FEATURE-Convert_refit_001.md
state: pending
"""


def _target(tmp_path, monkeypatch, manifest):
    target = tmp_path / "target"
    (target / "blueprint/changes").mkdir(parents=True)
    (tmp_path / "evidence").mkdir()
    (target / "MANIFEST.md").write_text(manifest)
    monkeypatch.setenv("UAT_TARGET_DIR", str(target))
    monkeypatch.setenv("UAT_RUN", str(tmp_path))
    return target


def test_owner_uses_provider_not_consumer():
    text = """## story 1: history
implements: FEATURE-New.md
provides: GET /history/{code}
## story 2: suite
implements: FEATURE-Test.md
provides: pytest
consumes: GET /history/{code}
"""
    assert scenario.owner(text) == "FEATURE-New.md"
    with pytest.raises(RuntimeError, match="one Manifest owner"):
        scenario.owner(text + "## story 3\nimplements: B.md\nprovides: GET /history/{code}\n")


def test_blueprint_edit_appends_once(tmp_path, monkeypatch):
    target = _target(
        tmp_path,
        monkeypatch,
        "## story 1: history\nimplements: FEATURE-Renamed.md\nprovides: GET /history/{code}\n",
    )
    path = target / "blueprint/FEATURE-Renamed.md"
    original = "---\ndrydock_blueprint_id: unique\n---\n# Existing\n"
    path.write_text(original)
    scenario.r01_change()
    assert path.read_text().startswith(original.rstrip())
    assert scenario.OLD in path.read_text()
    with pytest.raises(RuntimeError, match="already applied"):
        scenario.r01_change()


def test_scheduled_resolves_tickets_to_the_blueprint_they_amend(tmp_path, monkeypatch):
    target = _target(tmp_path, monkeypatch, MANIFEST)
    (target / "blueprint/changes/TICKET-001-Strict.md").write_text(
        "---\ndrydock_amends: FEATURE-Rates.md\n---\n"
    )
    scenario.scheduled("GET /rates/{date}", "GET /convert")
    scenario.scheduled("GET /rates/{date}", "GET /convert", "DATABASE.md?")
    with pytest.raises(RuntimeError, match="unrelated"):
        scenario.scheduled("GET /convert")
    with pytest.raises(RuntimeError, match="did not schedule"):
        scenario.scheduled("GET /rates/{date}", "GET /convert", "DATABASE.md")
    with pytest.raises(RuntimeError, match="work is scheduled"):
        scenario.nothing_owed()


def test_nothing_owed_ignores_closed_stories(tmp_path, monkeypatch):
    _target(tmp_path, monkeypatch, MANIFEST.replace("state: pending", "state: closed/implemented"))
    scenario.nothing_owed()


def test_database_edit_adds_one_index(tmp_path, monkeypatch):
    target = _target(tmp_path, monkeypatch, "")
    path = target / "blueprint/DATABASE.md"
    path.write_text("| rate | TEXT NOT NULL |\n\n- UNIQUE (date, currency)\n")
    scenario.r08_change()
    assert path.read_text().count("- INDEX (currency, date)") == 1
    with pytest.raises(RuntimeError, match="already has"):
        scenario.r08_change()


def _source(text):
    return text.split("\n\n", 1)[1].rsplit("=== END AC", 1)[0]


def _all_criteria():
    return [
        scenario.history_criterion(),
        scenario.prefix_criterion(),
        *scenario.validator_criteria(),
        *scenario.strict_criteria(),
        scenario.health_criterion(*scenario.SERVICE_A[:2]),
        scenario.health_criterion(*scenario.SERVICE_B[:2]),
        scenario.color_criterion(*scenario.COLOR_A[:2]),
        scenario.color_criterion(*scenario.COLOR_B[:2]),
        scenario.source_criterion(),
        *scenario.batch_criteria().values(),
    ]


def test_criteria_compile_and_labels_are_distinct():
    texts = _all_criteria()
    labels = [t.split("=== AC ", 1)[1].split(" ===", 1)[0] for t in texts]
    assert len(set(labels)) == len(labels)
    assert set(scenario.VALIDATOR_ACS) <= set(labels)
    for name, text in zip(labels, texts):
        compile(_source(text), name, "exec")


def test_request_ids_are_distinct():
    ids = [scenario.VALIDATOR_REQUEST, scenario.STATS_REQUEST] + [
        item[2]
        for item in (scenario.SERVICE_A, scenario.SERVICE_B, scenario.COLOR_A, scenario.COLOR_B)
    ]
    assert len(set(ids)) == len(ids)


def test_plain_text_requests_name_no_blueprint():
    for prose in (
        scenario.PREFIX_PROSE,
        scenario.STRICT_PROSE,
        scenario.SLACK_PROSE,
        scenario.SOURCE_PROSE,
        scenario.ORDER_PROSE,
    ):
        assert ".md" not in prose and "FEATURE" not in prose


def test_every_kit_oracle_mode_exists():
    phases = json.loads((KIT / "uat.json").read_text())["refit_phases"]
    used = {step["oracle"][2] for phase in phases for step in phase["steps"] if "oracle" in step}
    assert used <= set(scenario.MODES)
    assert [p["id"] for p in phases if p.get("isolated")] == ["R05", "R07"]
