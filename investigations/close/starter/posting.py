def resume(snapshot, events):
    balances = dict(snapshot["balances"])
    offset = snapshot["offset"]
    pending = {}
    for seq, account, amount in events:
        if seq < offset:
            continue
        value = (account, int(float(amount) * 100))
        pending[seq] = value
    for seq in sorted(pending):
        if seq < offset:
            return None
        account, cents = pending[seq]
        balances[account] = balances.get(account, 0) + cents
        offset = seq
    return balances, offset
