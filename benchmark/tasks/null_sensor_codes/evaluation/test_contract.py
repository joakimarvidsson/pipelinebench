from starter.pipeline import transform


def test_contract():
    data = [" NA ", " ", "-1", "+0"]
    expected = [None, None, -1, 0]
    assert transform(data) == expected
