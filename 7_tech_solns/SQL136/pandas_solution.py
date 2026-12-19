import pandas as pd


def solve(sales):
    # Use the year and month together so January in different years stays separate.
    answer = (
        sales.assign(month=sales.day.str[:7])
        .groupby("month", as_index=False)
        .agg(total=("amount", "sum"))
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["month", "total"]]
