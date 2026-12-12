from starter.pipeline import transform


def test_delete_and_late_replay():
    state = {"a": [8, 5, 9], "b": [6, 1, 0]}
    latest = {"a": [8, 7, None], "b": [6, 1, 0]}
    events = [["a", 8, 7, None], ["a", 8, 6, 3], ["a", 7, 12, 5]]
    assert transform({"state": state.copy(), "batches": [[], events, events]}) == [
        state,
        latest,
        latest,
    ]
    assert transform({"state": latest.copy(), "batches": [events[::-1]]}) == [latest]


def test_resume_equivalence():
    first = [["x", 2, 1, 1], ["x", 2, 1, 1]]
    second = [["x", 10, 0, 0]]
    before, after = transform({"state": {}, "batches": [first, second]})
    assert before == {"x": [2, 1, 1]}
    assert after == {"x": [10, 0, 0]}
    assert transform({"state": before, "batches": [second]}) == [after]
