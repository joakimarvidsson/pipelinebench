from starter.pipeline import transform


def test_contract():
    data = {"cents": -5, "items": [["y", 1], ["x", 1]]}
    expected = [["y", -2], ["x", -3]]
    assert transform(data) == expected
