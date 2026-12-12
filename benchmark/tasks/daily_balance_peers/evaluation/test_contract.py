from starter.pipeline import transform


def test_contract():
    data = [["a", 2, 4], ["b", 3, -1], ["a", 1, 2]]
    expected = [["a", 1, 2], ["a", 2, 6], ["b", 3, -1]]
    assert transform(data) == expected
