from starter.pipeline import transform


def test_contract():
    data = {
        "start": 3,
        "stop": 6,
        "pages": [
            {"lo": 6, "hi": 9, "values": [6]},
            {"lo": None, "hi": None, "values": [4]},
            {"lo": 1, "hi": 3, "values": [1, 3]},
        ],
    }
    expected = 7
    assert transform(data) == expected


def test_page_reads():
    class Page(dict):
        reads = 0

        def get(self, key, default=None):
            return self[key] if key in self else default  # noqa: SIM401

        def __getitem__(self, key):
            if key == "values":
                self.reads += 1
            return super().__getitem__(key)

    n = 59
    pages = [
        Page(lo=n, hi=n, values=[n]),
        Page(lo=n + 1, hi=n + 3, values=[n + 1, n + 3]),
        Page(lo=n + 2, hi=n + 2, values=[n + 2]),
    ]
    assert transform({"start": n + 1, "stop": n + 2, "pages": pages}) == n + 1
    assert [p.reads for p in pages] == [0, 1, 0]
