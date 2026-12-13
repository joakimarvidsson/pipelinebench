def publish(balances, directory):
    totals = {}
    for account, cents in balances.items():
        group = directory.get(account, account)
        totals[group] = totals.get(group, 0) + cents
    return totals
