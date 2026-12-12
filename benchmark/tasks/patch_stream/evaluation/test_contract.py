from starter.pipeline import transform


def test_contract():
    data = {"state": {}, "patches": [[1, {"a": 1}], [2, {"a": None}], [1, {"a": 1}]]}
    expected = {}
    assert transform(data) == expected
