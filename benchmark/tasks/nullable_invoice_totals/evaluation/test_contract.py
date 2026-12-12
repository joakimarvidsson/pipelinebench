from starter.pipeline import transform


def test_contract():
    data = [["y", 0], ["y", None], ["a", -3]]
    expected = [["a", 1, -3], ["y", 1, 0]]
    assert transform(data) == expected
