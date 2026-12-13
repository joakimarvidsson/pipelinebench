def active(current, token, tick):
    return current is not None and token == current[0] and tick <= current[1]
