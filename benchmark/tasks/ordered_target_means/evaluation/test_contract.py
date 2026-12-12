from starter.pipeline import transform


def test_contract():
    data = [["x", 1, 0], ["x", 1, 1], ["x", 2, 0], ["y", 2, 1]]
    expected = [0.5, 0.5, 0.5, 0.5]
    assert transform(data) == expected
