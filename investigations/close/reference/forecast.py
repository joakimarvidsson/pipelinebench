def project(signal):
    scale = {"bps": 10000, "percent": 100}[signal["unit"]]
    total = sum(value * copies for value, copies in signal["buckets"])
    return total // scale
