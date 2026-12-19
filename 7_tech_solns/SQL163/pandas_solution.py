import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Restart the calculation at each customer boundary.
    amounts = orders.groupby("customer").amount
    # Average this order and up to two earlier orders. Use available rows at the beginning.
    answer = orders.assign(
        moving_avg=amounts.transform(
            lambda values: values.rolling(3, min_periods=1).mean()
        ).round(2)
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "amount", "moving_avg"]]
