"""Controlled examples only. Keep real trial records out of unit fixtures."""

import csv
import json
import shutil
import subprocess
import sys
from itertools import product
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "leaderboard"))
try:
    from cross_provider import COLUMNS, LABELS, TASKS, TRIALS, build_cross_provider, load, paired
finally:
    sys.path.pop(0)


@pytest.fixture
def rows():
    return [
        [provider, rep, task, *TASKS[task], 1, True, True, True, 0, False]
        for task, rep, provider in product(sorted(TASKS), TRIALS, LABELS)
    ]


def write(path, rows, columns=COLUMNS):
    with path.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        writer.writerows(rows)
    return path


@pytest.mark.parametrize(
    "field,bad",
    [
        ("provider", "other"),
        ("repetition", "1.0"),
        ("repetition", 4),
        ("task", "<script>"),
        ("category", "invalid"),
        ("difficulty", "invalid"),
        ("eligible_attempts", 2),
        ("eligible_attempts", 0),
        ("first_visible", False),
        ("first_combined", False),
        ("eventual_combined", False),
        ("excluded_after_runtime_failure", -1),
        ("excluded_after_runtime_failure", 3),
        ("timeout", True),
        ("first_visible", "TRUE"),
        ("eventual_combined", 1),
        ("timeout", ""),
    ],
)
def test_invalid_field(tmp_path, rows, field, bad):
    rows[0][COLUMNS.index(field)] = bad
    with pytest.raises(ValueError):
        load(write(tmp_path / "bad.csv", rows))


def test_exact_shape_only(tmp_path, rows):
    path = tmp_path / "bad.csv"
    for invalid in [
        rows[:-1],
        rows[1:] + [rows[1]],
        rows + [rows[0]],
        rows[:-1] + [rows[-1] + ["private"]],
    ]:
        with pytest.raises(ValueError):
            build_cross_provider(write(path, invalid), tmp_path / "site")
    with pytest.raises(ValueError):
        load(write(path, rows, (*COLUMNS, "log")))
    assert not (tmp_path / "site").exists()


def test_task_bootstrap_preserves_repetitions(tmp_path, rows):
    # The same tool loses one of three repetitions on every task. Treating each
    # trial as independent would incorrectly generate a non-degenerate interval.
    for r in rows:
        if r[0] == "codex" and r[1] == 1:
            r[7:9] = [False, False]
    panel = load(write(tmp_path / "rows.csv", rows))
    result = paired(panel, "codex", "claude", "first_combined")
    assert result == pytest.approx((0, 36, -1 / 3, -1 / 3, -1 / 3))
    assert paired(panel, "cursor", "claude", "eventual_combined") == (0, 0, 0, 0, 0)


def test_task_level_discordance_and_reversal(tmp_path, rows):
    rows[0][7:9] = [False, False]
    rows[4][7:9] = [False, False]  # same task, opposite direction, both tie
    rows[10][5:9] = [2, False, False, True]  # second task, recovery
    file = write(tmp_path / "test.csv", rows)
    panel = load(file)
    result = paired(panel, "claude", "codex", "first_combined")
    assert result[:3] == pytest.approx((1, 0, 1 / 108))
    assert result[3] == 0 and result[4] > result[2]
    assert paired(panel, "codex", "claude", "first_combined") == pytest.approx(
        (0, 1, -1 / 108, -result[4], 0)
    )
    assert paired(panel, "claude", "codex", "eventual_combined") == (0, 0, 0, 0, 0)
    assert paired(load(write(file, rows[::-1])), "claude", "codex", "first_combined") == result


def test_timeout_and_exclusion_roundtrip(tmp_path, rows):
    rows[0][5:] = [0, "", "", False, 0, True]
    rows[1][5:] = [1, False, False, False, 0, True]
    rows[2][5:] = [2, False, False, True, 0, False]
    rows[3][9] = 2
    rows[4][7:9] = [False, False]
    source = write(tmp_path / "input.csv", rows)
    out = tmp_path / "site"
    build_cross_provider(source, out)
    assert load(out / "results.csv") == load(source)
    html = (out / "index.html").read_text()
    assert "{{" not in html
    assert html.count("<tr data-task=") == 324
    assert html.count('data-result="recovered"') == 1
    assert html.count('data-gap="1"') == 1
    assert html.count('data-timeout="1"') == 2
    assert "affected 1 of 324 trials" in html
    assert "2 responses" in html
    assert "106/108" in html


def test_publication_gate(tmp_path, rows):
    site = tmp_path / "leaderboard"
    site.mkdir()
    for name in ("build.py", "template.html", "cross_provider.py", "cross-provider.html"):
        shutil.copy(ROOT / "leaderboard" / name, site)
    historical = [
        dict(
            agent=provider,
            task=task,
            retries=0,
            mode="test",
            category="sql",
            difficulty="easy",
            passed=True,
            visible=True,
            elapsed_seconds=1,
            prompt=task,
            commit="mock",
            pack_digest="fake",
            version="0.3.0",
            task_version="1.0",
        )
        for task in list(TASKS)[:12]
        for provider in ("Claude", "Codex")
    ]
    (site / "pilot.json").write_text(json.dumps(historical))
    cmd = [sys.executable, str(site / "build.py")]
    out = site / "_site"
    subprocess.run(cmd, check=True)
    assert "Cross-provider study" not in (out / "index.html").read_text()
    assert not (out / "cross-provider").exists()
    old = {
        name: (out / name).read_bytes() for name in ("results.csv", "results.json", "summary.md")
    }
    write(site / "cross-provider.csv", rows)
    subprocess.run(cmd, check=True)
    assert 'href="cross-provider/"' in (out / "index.html").read_text()
    assert "108/108" in (out / "cross-provider/index.html").read_text()
    assert all((out / name).read_bytes() == value for name, value in old.items())
