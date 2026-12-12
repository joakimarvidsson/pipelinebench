from starter.pipeline import transform


def test_contract():
    data = ["１２３４５", "00000"]
    expected = [None, "00000"]
    assert transform(data) == expected
