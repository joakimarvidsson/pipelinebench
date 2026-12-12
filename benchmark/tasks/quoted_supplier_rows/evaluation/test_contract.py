from starter.pipeline import transform


def test_contract():
    data = ["x,", "b,c,d", 'y,"8"" pot"']
    expected = [["x", ""], ["y", '8" pot']]
    assert transform(data) == expected
