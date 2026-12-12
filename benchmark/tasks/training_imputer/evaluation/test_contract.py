from starter.pipeline import transform


def test_contract():
    data = {"train": [[None, 1], [None, 3]], "validation": [[None, 0], [2, None]]}
    expected = [[0, 0], [2, 2]]
    assert transform(data) == expected
