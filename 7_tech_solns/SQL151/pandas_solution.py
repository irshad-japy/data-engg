import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Number people from one. Use ID to put Ben before Cara when salaries tie.
    answer = paid.assign(rn=range(1, len(paid) + 1))
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "rn"]]
