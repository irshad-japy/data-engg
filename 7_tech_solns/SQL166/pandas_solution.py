import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Restart the calculation at each customer boundary.
    amounts = orders.groupby("customer").amount
    # Extend the frame through the final purchase so earlier rows can also see the last amount.
    answer = orders.assign(last_amount=amounts.transform("last"))
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "amount", "last_amount"]]
