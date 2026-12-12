from starter.pipeline import transform


def test_contract():
    data = {"prices": [["a", 9], ["b", 2]], "queries": ["a", "x", "b", "a"]}
    expected = [9, None, 2, 9]
    assert transform(data) == expected


def test_stream():
    prices = iter([["a", 1], ["a", 2], ["b", 3]])
    assert transform({"prices": prices, "queries": ["a", "b", "a"]}) == [2, 3, 2]
