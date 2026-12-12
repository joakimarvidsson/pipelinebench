from starter.pipeline import transform


def test_contract():
    data = [
        [0, "claim", 3, 1],
        [0, "write", 3, "k"],
        [1, "claim", 4, 3],
        [1, "write", 4, "k"],
        [2, "write", 3, "n"],
        [2, "write", 4, "n"],
    ]
    expected = [True, True, True, False, False, True]
    assert transform(data) == expected
