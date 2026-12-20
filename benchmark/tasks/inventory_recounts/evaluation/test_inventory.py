from starter.pipeline import transform


def test_each_side_has_its_own_inclusive_count():
    counts = {"A": [11, 8], "B": [9, 3], "C": [10, 0]}
    batches = [
        [["in", 1, 10, "A", "B", 4]],
        [["out", 1, 10, "B", "C", 7]],
        [["early", 1, 9, "A", "B", 20], ["late", 1, 12, "C", "A", 2]],
        [],
    ]
    assert transform({"counts": counts, "batches": batches}) == [
        {"A": 8, "B": 7, "C": 0},
        {"A": 8, "B": 0, "C": 0},
        {"A": 10, "B": 0, "C": -2},
        {"A": 10, "B": 0, "C": -2},
    ]
    assert transform({"counts": counts, "batches": []}) == []


def test_replacement_changes_route_and_time_before_cancellation():
    counts = {"A": [3, 9], "B": [5, 1], "C": [7, 4]}
    old = ["01", 9, 8, "A", "B", 3]
    rerouted = ["01", 10, 6, "B", "C", 2]
    other = ["1", 1, 9, "C", "A", 1]
    cancelled = ["01", 11, 6, "B", "C", 0]
    batches = [
        [],
        [old, other],
        [rerouted, old, other],
        [cancelled, rerouted],
        [old, cancelled],
        [["01", 12, 5, "B", "A", 2]],
    ]
    assert transform({"counts": counts, "batches": batches}) == [
        {"A": 9, "B": 1, "C": 4},
        {"A": 7, "B": 4, "C": 3},
        {"A": 10, "B": -1, "C": 3},
        {"A": 10, "B": 1, "C": 3},
        {"A": 10, "B": 1, "C": 3},
        {"A": 12, "B": 1, "C": 3},
    ]
