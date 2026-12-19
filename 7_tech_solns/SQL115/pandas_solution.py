import pandas as pd


def solve(sales):
    # Each customer and product pair gets a separate subtotal.
    answer = sales.groupby(["customer", "product"], as_index=False).agg(
        total=("amount", "sum")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "product", "total"]]
