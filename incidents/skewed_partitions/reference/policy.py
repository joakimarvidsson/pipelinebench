def ranked(parts):
    sizes = {}
    for key, size in parts:
        sizes[key] = sizes.get(key, 0) + size
    return sorted(sizes.items(), key=lambda item: (-item[1], item[0]))
