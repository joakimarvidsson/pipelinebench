from starter.pipeline import transform


def test_contract():
    data = [[3, 2, None], [1, 1, "p"], [3, 1, "q"], [4, 1, "p"]]
    expected = [[1, 3, "p"], [4, None, "p"]]
    assert transform(data) == expected
