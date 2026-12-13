def eligible(row, day, gap):
    return row[2] + gap <= day and row[4] is not None
