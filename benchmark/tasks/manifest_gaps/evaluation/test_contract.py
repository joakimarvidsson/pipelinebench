from starter.pipeline import transform


def test_contract():
    data = {"expected": ["x", "z", "x"], "received": [["z", 3], ["z", 0]]}
    expected = ["x"]
    assert transform(data) == expected
