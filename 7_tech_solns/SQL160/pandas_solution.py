import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Restart the calculation at each customer boundary.
    amounts = orders.groupby("customer").amount
    # Subtract the previous amount from the current amount. A negative change indicates a drop.
    answer = orders.assign(delta=amounts.diff())
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "amount", "delta"]]
