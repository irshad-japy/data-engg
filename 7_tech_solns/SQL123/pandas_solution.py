import pandas as pd


def solve(sales, customers):
    # Keep only customers with no sales match.
    answer = customers[~customers.customer.isin(sales.customer)]
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer"]]
