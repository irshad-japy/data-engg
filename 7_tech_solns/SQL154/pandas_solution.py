import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Count distinct pay levels. After two people at rank 2 the next level is 3.
    answer = paid.assign(
        rnk=paid.salary.rank(method="dense", ascending=False)
    ).sort_values(["rnk", "name"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "rnk"]]
