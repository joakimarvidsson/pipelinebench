def issue(row):
    if type(row.get("v")) is not int or row["v"] not in (1, 2):
        return "version"
    fields = ("id", "millis") if row["v"] == 1 else ("key", "micros")
    if not all(k in row for k in fields):
        return "shape"
    for k in ("id", "key"):
        if k in row and (not isinstance(row[k], str) or not row[k]):
            return "shape"
    for k in ("millis", "micros"):
        if k in row and (not isinstance(row[k], int) or row[k] < 0):
            return "shape"
    return None
