from starter.pipeline import transform


def test_contract():
    data = [{"id": 9, "items": [{"sku": "X", "qty": 0}, {"sku": "X"}]}, {"id": 4, "items": None}]
    expected = [[9, 0, "X", 0], [9, 1, "X", 1], [4, None, None, 0]]
    assert transform(data) == expected
