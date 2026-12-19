import pandas as pd


def solve(sales):
    # Process IDs above the last completed ID. This assumes append-only increasing keys.
    answer = sales.query("id>3").sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "customer", "product", "day", "amount"]]
