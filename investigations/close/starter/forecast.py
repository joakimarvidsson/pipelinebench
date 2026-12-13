def project(signal):
    readings = [value for value, copies in signal["buckets"] for _ in range(copies)]
    return sum(readings) // 100
