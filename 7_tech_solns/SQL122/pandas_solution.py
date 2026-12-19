import pandas as pd


def solve(sales, customers):
    # Test whether at least one sale exists. Multiple orders still produce one customer.
    answer = customers[customers.customer.isin(sales.customer)].sort_values(
        "customer"
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer"]]
