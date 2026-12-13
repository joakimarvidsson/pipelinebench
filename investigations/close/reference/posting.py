from decimal import Decimal


def resume(snapshot, events):
    balances = dict(snapshot["balances"])
    offset = snapshot["offset"]
    pending = {}
    for seq, account, amount in events:
        if seq <= offset:
            continue
        value = (account, int(Decimal(amount) * 100))
        if pending.setdefault(seq, value) != value:
            return None
    for seq in sorted(pending):
        if seq != offset + 1:
            return None
        account, cents = pending[seq]
        balances[account] = balances.get(account, 0) + cents
        offset = seq
    return balances, offset
