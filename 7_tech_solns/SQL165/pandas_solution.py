import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Restart the calculation at each customer boundary.
    amounts = orders.groupby("customer").amount
    # Repeat the first purchase amount beside every order for that customer.
    answer = orders.assign(first_amount=amounts.transform("first"))
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "amount", "first_amount"]]
