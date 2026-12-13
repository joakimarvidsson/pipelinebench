def wins(old, candidate):
    return old is None or candidate[1] > old[1] or (candidate[1] == old[1] and candidate[2] is None)
