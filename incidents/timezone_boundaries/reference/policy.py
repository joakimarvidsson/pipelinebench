def day(utc, data):
    offset = data["initial_offset"]
    for start, value in sorted(data["changes"]):
        if start <= utc:
            offset = value
    return (utc + offset - data["cutoff"]) // 1440
