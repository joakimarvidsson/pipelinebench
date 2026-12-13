def conflicts(rows):
    seen = {}
    bad = set()
    for k, v, n in rows:
        if seen.get((k, v)) and seen[k, v] != n:
            bad.add(k)
        seen[k, v] = n
    return bad
