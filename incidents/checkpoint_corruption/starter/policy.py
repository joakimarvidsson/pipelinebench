def valid(log, prefix):
    return set(prefix) == set(log[: len(prefix)])
