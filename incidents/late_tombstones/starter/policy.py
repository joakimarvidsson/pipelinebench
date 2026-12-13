def wins(old, candidate):
    return old is None or candidate[1] >= old[1]
