def choose(rows):
    generation = max(r[1] for r in rows)
    newest = [r for r in rows if r[1] == generation]
    if len({(r[2], r[3]) for r in newest}) != 1 or newest[0][3] < 0:
        return None
    return newest[0]
