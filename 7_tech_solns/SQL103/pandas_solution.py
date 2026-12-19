import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Take two people. Break a salary tie by choosing the smaller employee ID first.
    answer = paid.head(2)
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary"]]
