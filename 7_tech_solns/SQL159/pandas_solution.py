import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Restart the calculation at each customer boundary.
    amounts = orders.groupby("customer").amount
    # Look one order ahead. Leave the last order of each customer without a successor.
    answer = orders.assign(next_amount=amounts.shift(-1))
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "amount", "next_amount"]]
