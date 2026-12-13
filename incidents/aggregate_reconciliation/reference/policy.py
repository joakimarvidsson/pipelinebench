from collections import Counter


def reconcile(a, b):
    return Counter(map(tuple, a)) == Counter(map(tuple, b))
