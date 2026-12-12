from starter.pipeline import transform


def test_contract():
    data = [[7, "a", "AUD", 90], [7, "a", "AUD", 90], [8, "a", "AUD", -90]]
    expected = []
    assert transform(data) == expected
