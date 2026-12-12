from starter.pipeline import transform


def test_revisions_and_boundaries():
    rows = [["a", 1, 3, 5], ["a", 1, 1, 2], ["a", 2, 2, 7], ["a", 2, 28, 100], ["b", 2, 2, 9]]
    queries = [["a", 25], ["a", 2], ["a", 26], ["b", 3], ["c", 4], ["a", 3]]
    for observations in [rows, rows[::-1]]:
        assert transform({"observations": observations, "queries": queries}) == [12, 2, 7, 9, 0, 12]


def test_future_revision_does_not_change_history():
    rows = [["x", 10, 10, 4], ["x", 10, 20, -3]]
    assert transform({"observations": rows, "queries": [["x", 19], ["x", 20]]}) == [4, -3]
