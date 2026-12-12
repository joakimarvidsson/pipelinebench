from starter.pipeline import transform


def test_contract():
    data = {"k": 3, "scores": [4, 4, 4, 3]}
    expected = [4, 4, 4]
    assert transform(data) == expected


def test_allocations():
    import tracemalloc

    start = 735
    tracemalloc.start()
    try:
        answer = transform({"scores": (x for x in range(start, start + 100000)), "k": 5})
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert answer == list(range(start + 99999, start + 99994, -1))
    assert peak < 1024**2
