from starter.pipeline import transform


def test_contract():
    data = {"max_attempts": 3, "log": ["fatal", "ok"]}
    expected = [1, "fatal"]
    assert transform(data) == expected
