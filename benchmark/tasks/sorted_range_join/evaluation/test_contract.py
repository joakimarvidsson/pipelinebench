from starter.pipeline import transform


def test_contract():
    data = {"events": [[0, 1], [1, 4], [1, 5], [7, 20]], "windows": [[1, 2], [3, 4]]}
    expected = [9, 0]
    assert transform(data) == expected


def test_early_exit():
    end = 10

    def rows():
        yield [1, 3]
        yield [end, 4]
        raise AssertionError("read past the end")

    assert transform({"windows": [[0, end]], "events": rows()}) == [3]
