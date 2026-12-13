def conflicts(rows):
    seen = {}
    bad = set()
    for k, v, n in rows:
        if (k, v) in seen and seen[k, v] != n:
            bad.add(k)
        seen[k, v] = n
    return bad
