import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Restart the calculation at each customer boundary.
    amounts = orders.groupby("customer").amount
    # Fetch the preceding order amount for the denominator.
    previous = amounts.shift()
    # Divide the change by the previous amount. Skip zero denominators and round the percentage.
    answer = orders.assign(
        pct=(
            (orders.amount - previous) * 100 / previous.replace(0, float("nan"))
        ).round(2)
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "pct"]]
