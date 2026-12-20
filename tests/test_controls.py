"""Release invariants. Exercise the packaged tasks via pipelinebench validate-tasks."""

from collections import Counter

from pipelinebench.tasks import discover_tasks


def test_task_distribution():
    tasks = discover_tasks()
    assert Counter(task.category for task in tasks) == {
        "ingestion": 5,
        "cdc": 6,
        "sql": 5,
        "quality": 4,
        "ml": 5,
        "orchestration": 4,
        "performance": 4,
        "contracts": 4,
    }
    assert Counter(task.difficulty for task in tasks) == {"easy": 8, "medium": 17, "hard": 12}


def test_each_task_separates_visible_tests_and_controls():
    for task in discover_tasks():
        root = task.task_dir
        assert root is not None
        assert task.version and task.allowed_files == ["starter/**"]
        assert any((root / "seed_data").iterdir())
        for kind in ("tests", "evaluation"):
            assert any((root / kind).glob("test_*.py")), (task.id, kind)
        files = [
            root / source / "pipeline.py"
            for source in ("starter", "reference_solution", "incorrect_solution")
        ]
        assert len({file.read_bytes() for file in files}) == 3, task.id
