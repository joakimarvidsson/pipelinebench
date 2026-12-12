from starter.pipeline import transform


def test_contract():
    data = {"a": ["z"], "b": ["b"], "c": []}
    expected = {"waves": [["c"]], "blocked": ["a", "b"]}
    assert transform(data) == expected
