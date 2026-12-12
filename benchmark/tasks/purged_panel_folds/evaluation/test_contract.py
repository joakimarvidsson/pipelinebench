from starter.pipeline import transform


def test_contract():
    data = {
        "starts": [7, 9],
        "w": 5,
        "embargo": 0,
        "rows": [["c", 2, 3, 8], ["d", 4, 5, 9], ["e", 3, 4, 7]],
    }
    expected = [["e"], ["d"]]
    assert transform(data) == expected
