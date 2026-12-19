import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Select every person at the second distinct pay level. Both Ben and Cara qualify.
    answer = (
        paid.assign(dr=paid.salary.rank(method="dense", ascending=False))
        .query("dr==2")
        .sort_values("name")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "dr"]]
