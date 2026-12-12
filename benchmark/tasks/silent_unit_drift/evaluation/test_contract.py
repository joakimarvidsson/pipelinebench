from starter.pipeline import transform


def test_conflicts_missing_values_and_precision():
    rows = [
        {"id": 1, "amount": "-0.03", "amount_cents": -3},
        {"id": 2, "amount": "1", "amount_cents": 1},
        {"id": 3, "amount": "90071992547409.93"},
        {"id": 4, "amount_cents": False},
        {"id": 5, "amount": None, "amount_cents": 0},
        {"id": 6},
        {"id": 7, "amount": "4.2", "extra": 2},
    ]
    assert transform(rows) == {
        "accepted": [[1, -3], [3, 9007199254740993], [7, 420]],
        "rejected": [2, 4, 5, 6],
    }


def test_invalid_encodings():
    values = ["1.005", "1e2", " 1", "1.", "NaN", "1_2", "１２", 0.0]
    rows = [{"id": i, "amount": v} for i, v in enumerate(values)]
    rows.extend([{"id": 8, "amount_cents": 1.0}, {"id": 9, "amount_cents": "1"}])
    assert transform(rows) == {"accepted": [], "rejected": list(range(10))}
