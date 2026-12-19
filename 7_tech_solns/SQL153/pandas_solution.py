import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Give tied people the same first position. Two people at rank 2 push Dev to rank 4.
    answer = paid.assign(
        rnk=paid.salary.rank(method="min", ascending=False)
    ).sort_values(["rnk", "name"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "rnk"]]
