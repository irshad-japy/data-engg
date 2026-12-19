import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Convert date text to dates for calendar arithmetic.
    dates = pd.to_datetime(orders.day)
    # Average orders from the current calendar date and six prior days. B’s February order excludes January.
    answer = orders.assign(
        avg7=[
            orders.loc[
                (orders.customer == customer)
                & dates.between(day - pd.Timedelta(days=6), day),
                "amount",
            ].mean()
            for customer, day in zip(orders.customer, dates)
        ]
    ).round(2)
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "day", "avg7"]]
