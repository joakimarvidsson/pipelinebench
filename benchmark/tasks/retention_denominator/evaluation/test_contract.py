from starter.pipeline import transform


def test_contract():
    data = [["a", 4, None], ["b", 4, 5], ["c", 5, 7]]
    expected = [[4, 2, 1], [5, 1, 0]]
    assert transform(data) == expected
