from starter.pipeline import transform


def test_contract():
    data = ["2024-03-01T04:00:00-05:00", "2024-03-01T00:01:00+01:00"]
    expected = ["2024-03-01", "2024-02-29"]
    assert transform(data) == expected
