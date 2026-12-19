import pandas as pd


def solve(sales):
    # Produce one revenue total per customer.
    totals = sales.groupby("customer", as_index=False).agg(total=("amount", "sum"))
    # Sum orders by customer first. Compare the combined spend with 150.
    answer = totals.query("total>150").sort_values("customer")
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "total"]]
