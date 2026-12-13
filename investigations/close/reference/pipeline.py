import json
import sys

import accounts
import forecast
import posting


def close(data):
    result = posting.resume(data["snapshot"], data["events"])
    if result is None:
        return {"state": "hold"}
    totals, offset = result
    return {
        "state": "ready",
        "offset": offset,
        "balances": accounts.publish(totals, data["directory"]),
        "exposure": forecast.project(data["signal"]),
    }


if __name__ == "__main__":
    json.dump(close(json.load(sys.stdin)), sys.stdout)
