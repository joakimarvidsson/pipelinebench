from starter.pipeline import transform


def test_contract():
    data = {
        "current": 4,
        "required": ["x", "y"],
        "events": [[7, "x"], [7, None], [7, "y"], [7, None], [6, "x"], [6, "y"], [6, None]],
    }
    expected = [4, 4, 6]
    assert transform(data) == expected
