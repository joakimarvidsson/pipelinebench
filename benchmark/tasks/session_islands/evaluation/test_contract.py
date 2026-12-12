from starter.pipeline import transform


def test_contract():
    data = [["a", 1, 8], ["a", 2, 4], ["a", 6, 9], ["b", 4, 5]]
    expected = [["a", 1, 9], ["b", 4, 5]]
    assert transform(data) == expected
