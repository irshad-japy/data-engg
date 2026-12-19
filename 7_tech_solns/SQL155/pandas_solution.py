import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Use ID only for unique row numbers. Rank by salary alone so equal salaries remain peers.
    answer = paid.assign(
        rn=range(1, len(paid) + 1),
        rnk=paid.salary.rank(method="min", ascending=False),
        dr=paid.salary.rank(method="dense", ascending=False),
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "rn", "rnk", "dr"]]
