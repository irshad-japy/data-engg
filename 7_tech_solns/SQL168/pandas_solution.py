import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Subtract one from the first position of each tie and divide by the row count minus one. A singleton scores zero.
    answer = paid.assign(
        pr=((paid.salary.rank(method="min") - 1) / max(1, len(paid) - 1)).round(2)
    ).sort_values(["salary", "name"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "pr"]]
