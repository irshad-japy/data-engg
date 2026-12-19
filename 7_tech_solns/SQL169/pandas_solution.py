import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Use the last position of a tie divided by the population. This counts everyone earning at most this salary.
    answer = paid.assign(
        cd=paid.salary.rank(method="max", pct=True).round(2)
    ).sort_values(["salary", "name"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "cd"]]
