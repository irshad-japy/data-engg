import pandas as pd


def solve(sales, customers):
    # Build a distinct product list before pairing every customer with every product.
    answer = customers.merge(
        sales[["product"]].drop_duplicates(), how="cross"
    ).sort_values(["customer", "product"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "product"]]
