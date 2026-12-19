import pandas as pd


def solve(employees):
    # Average known pay separately for each named department.
    answer = employees.groupby("dept", as_index=False).agg(
        avg_salary=("salary", "mean")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["dept", "avg_salary"]]
