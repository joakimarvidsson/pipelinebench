def reconcile(a, b):
    return set(map(tuple, a)) == set(map(tuple, b))
