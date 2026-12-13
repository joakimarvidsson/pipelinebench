def amounts(rows):
    seen = set()
    totals = {}
    for order, event, cents in rows:
        key = (order, event)
        if key not in seen:
            totals[order] = totals.get(order, 0) + cents
            seen.add(key)
    return totals
