def destinations(aliases, source, day):
    return {
        b
        for a, b, start, end in aliases
        if a == source and start <= day and (end is None or day <= end)
    }
