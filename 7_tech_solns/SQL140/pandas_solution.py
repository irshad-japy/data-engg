import pandas as pd


def solve(sales):
    # Give each product its own amount column. Insert zero for other products before summing by customer.
    answer = (
        sales.assign(
            p1=sales.amount.where(sales["product"] == "P1", 0),
            p2=sales.amount.where(sales["product"] == "P2", 0),
        )
        .groupby("customer", as_index=False)[["p1", "p2"]]
        .sum()
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "p1", "p2"]]
