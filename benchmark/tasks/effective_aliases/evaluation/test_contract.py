from starter.pipeline import transform


def test_contract():
    data = {
        "mappings": [["p", 0, 4, "A"], ["p", 2, 9, "A"], ["p", 3, 5, "C"]],
        "queries": [["p", 2], ["p", 3], ["p", 9]],
    }
    expected = ["A", "AMBIGUOUS", None]
    assert transform(data) == expected
