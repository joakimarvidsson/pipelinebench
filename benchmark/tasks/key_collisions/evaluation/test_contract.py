from starter.pipeline import transform


def test_contract():
    data = [["q", "r"], ["Q", "r"], ["", "a"], [" ", "b"]]
    expected = []
    assert transform(data) == expected
