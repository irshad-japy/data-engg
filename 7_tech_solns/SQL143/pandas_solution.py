import pandas as pd


def solve(sales, customers):
    # Keep all customers and count only populated order IDs. Customer C must have zero orders.
    answer = (
        customers.merge(sales, on="customer", how="left")
        .groupby("customer", as_index=False)
        .agg(orders=("id", "count"))
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "orders"]]
