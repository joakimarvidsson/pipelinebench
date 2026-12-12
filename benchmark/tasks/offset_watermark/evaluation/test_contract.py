from starter.pipeline import transform


def test_contract():
    data = {
        "committed": {"p": 3, "q": 0},
        "batches": [[["p", 5, True], ["q", 1, True]], [["p", 4, True], ["q", 2, False]]],
    }
    expected = [{"p": 3, "q": 1}, {"p": 5, "q": 1}]
    assert transform(data) == expected
