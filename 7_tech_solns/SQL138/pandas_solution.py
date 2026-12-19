import pandas as pd


def solve(sales):
    # Subtract January 1 from each sale date. The starting day has offset zero.
    answer = sales.assign(
        days=(pd.to_datetime(sales.day) - pd.Timestamp("2026-01-01")).dt.days
    ).sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "days"]]
