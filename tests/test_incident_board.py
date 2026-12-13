"""Only fabricated outcomes. Never read private cases or measured submissions."""

import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "leaderboard"))
try:
    from incidents import MODES, TASKS, build_incidents, paired, validate
finally:
    sys.path.pop(0)


@pytest.fixture
def panel_rows():
    return [
        dict(
            task=task,
            mode=mode,
            attempts=1,
            visible=True,
            first_pass=True,
            eventual_pass=True,
            extended=True,
            independent=True,
            generation_seconds=31.0,
            validation_seconds=4.0,
            peak_kib=None,
            tokens=0,
        )
        for task in sorted(TASKS)
        for mode in MODES
    ]


def test_tied_interval_includes_uncertainty(panel_rows):
    panel = validate(panel_rows)
    wins, losses, diff, lo, hi = paired(panel, "retry", "direct", "first_pass")
    assert (wins, losses, diff) == (0, 0, 0.0)
    assert hi == pytest.approx(1 - 0.0125 ** (1 / 12))
    assert lo == pytest.approx(-hi)


def test_paired_extremes_and_reversal(panel_rows):
    for r in panel_rows:
        if r["mode"] == "direct":
            r.update(independent=False, first_pass=False, eventual_pass=False)
    panel = validate(panel_rows)
    wins, losses, delta, lo, hi = paired(panel, "retry", "direct", "eventual_pass")
    assert (wins, losses, delta, hi) == (12, 0, 1, 1)
    assert lo == pytest.approx(2 * 0.0125 ** (1 / 12) - 1)
    rev = paired(panel, "direct", "retry", "eventual_pass")
    assert rev == pytest.approx((0, 12, -1, -1, -lo))


def test_count_discordant_only(panel_rows):
    panel_rows[0].update(visible=False, first_pass=False, eventual_pass=False)
    panel_rows[5].update(visible=False, first_pass=False, attempts=2)
    panel = validate(panel_rows)
    assert paired(panel, "retry", "direct", "first_pass")[:3] == (1, 1, 0)
    assert paired(panel, "retry", "direct", "eventual_pass")[:3] == (1, 0, 1 / 12)


@pytest.mark.parametrize(
    "changes",
    [
        {"mode": "unknown"},
        {"task": "unknown"},
        {"task": "</script>"},
        {"prompt": "not allowed"},
        {"generation_seconds": 601},
        {"validation_seconds": float("inf")},
        {"tokens": True},
        {"peak_kib": -1},
        {"first_pass": 1},
        {"visible": False},
        {"eventual_pass": False},
        {"attempts": 2},
        {"attempts": True},
        {"independent": False},
        {"extended": False},
    ],
)
def test_refuses_bad_or_unreviewed_fields(panel_rows, changes):
    panel_rows[0].update(changes)
    with pytest.raises(ValueError):
        validate(panel_rows)


def test_no_missing_duplicate_or_invalid_retry(panel_rows):
    with pytest.raises(ValueError):
        validate(panel_rows[:-1])
    with pytest.raises(ValueError):
        validate(panel_rows[:-1] + panel_rows[:1])
    panel_rows[2]["attempts"] = 2
    with pytest.raises(ValueError):
        validate(panel_rows)


def test_static_page_and_downloads(tmp_path: Path, panel_rows):
    panel_rows[2].update(visible=False, first_pass=False, attempts=2)
    panel_rows[4].update(independent=False, first_pass=False, eventual_pass=False)
    source = tmp_path / "synthetic.json"
    source.write_text(json.dumps(panel_rows))
    out = tmp_path / "site" / "incidents"
    build_incidents(source, out)
    html = (out / "index.html").read_text()
    assert "{{" not in html
    assert html.count("<tr data-task=") == 36
    assert html.count('data-result="recovered"') == 1
    assert html.count('data-result="failed"') == 1
    assert "11/12" in html and "12/12" in html
    assert "11 passed on first proposal" in html
    assert "<b>1</b> of 36" in html
    assert json.loads((out / "results.json").read_text()) == panel_rows
    with (out / "results.csv").open() as stream:
        download = list(csv.DictReader(stream))
    assert len(download) == 36
    assert download[0]["peak_kib"] == ""
    assert download[0]["tokens"] == "0"
    assert download[2]["attempts"] == "2"


def test_build_preserves_original_downloads(tmp_path: Path, panel_rows):
    site = tmp_path / "leaderboard"
    site.mkdir()
    for f in ("build.py", "incidents.py", "incidents.html", "template.html"):
        shutil.copy(ROOT / "leaderboard" / f, site)
    for task in TASKS:
        path = tmp_path / "incidents" / task
        path.mkdir(parents=True)
        (path / "manifest.json").write_text("{}")
    # Stand-ins for the separate, historical single-file panel.
    baseline = [
        dict(
            agent=name,
            task=task,
            retries=0,
            mode="test",
            category="sql",
            difficulty="easy",
            passed=False,
            visible=False,
            elapsed_seconds=12,
            prompt=task,
            commit="test",
            pack_digest="fake",
            version="0.3",
            task_version="1",
        )
        for task in sorted(TASKS)
        for name in ("Claude", "Codex")
    ]
    (site / "pilot.json").write_text(json.dumps(baseline))
    cmd = [sys.executable, str(site / "build.py")]
    subprocess.run(cmd, check=True)
    out = site / "_site"
    assert "Incident study" not in (out / "index.html").read_text()
    originals = {k: (out / k).read_bytes() for k in ("results.json", "results.csv", "summary.md")}
    (site / "incident-pilot.json").write_text(json.dumps(panel_rows))
    subprocess.run(cmd, check=True)
    assert "Incident study" in (out / "index.html").read_text()
    assert "No incident triggered a retry" in (out / "incidents/index.html").read_text()
    for name, content in originals.items():
        assert content == (out / name).read_bytes()
