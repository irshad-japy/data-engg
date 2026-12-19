import pandas as pd


def solve(sales):
    # Divide each product subtotal by total revenue across all products. Convert to percentages before rounding.
    answer = (
        sales.groupby("product")
        .amount.sum()
        .mul(100)
        .div(sales.amount.sum())
        .round(2)
        .reset_index(name="pct")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["product", "pct"]]
